def check_stability(scaled_data, k):

    try:
        from sklearn.cluster import KMeans
        from sklearn.metrics import silhouette_score
        from src.config import N_INIT, MAX_ITER, STABILITY_PATH

        random_states = [42, 50, 100]

        results = []

        print("=" * 50)
        print("Cluster Stability Check")
        print("=" * 50)

        for seed in random_states:

            model = KMeans(
                n_clusters=k,
                random_state=seed,
                n_init=N_INIT,
                max_iter=MAX_ITER
            )

            labels = model.fit_predict(scaled_data)

            silhouette = silhouette_score(scaled_data, labels)

            results.append([seed, model.inertia_, silhouette])

            print(f"Seed {seed} | Inertia {model.inertia_:.2f} | Silhouette {silhouette:.4f}")

        with open(STABILITY_PATH, "w") as file:
            for r in results:
                file.write(f"{r}\n")

        return results

    except Exception as e:
        print(f"Error: {e}")
        return None