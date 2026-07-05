from sklearn.metrics import silhouette_score
from src.config import STABILITY_PATH


def evaluate_model(model, labels, scaled_data, k):

    try:
        if model is None:
            raise ValueError("Model is None")

        inertia = model.inertia_

        silhouette = silhouette_score(scaled_data, labels)

        print("=" * 50)
        print("Model Evaluation")
        print("=" * 50)

        print(f"Number of Clusters : {k}")
        print(f"Inertia            : {inertia:.2f}")
        print(f"Silhouette Score   : {silhouette:.4f}")

        with open(STABILITY_PATH, "w") as file:
            file.write("K-Means Evaluation\n")
            file.write("=====================\n")
            file.write(f"Clusters: {k}\n")
            file.write(f"Inertia: {inertia:.2f}\n")
            file.write(f"Silhouette Score: {silhouette:.4f}\n")

        return inertia, silhouette

    except Exception as e:
        print(f"Error: {e}")
        return None, None