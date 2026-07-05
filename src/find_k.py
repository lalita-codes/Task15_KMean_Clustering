"""
This module finds the optimal number of clusters
using the Elbow Method and Silhouette Score.
"""

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

from src.preprocess import preprocess_data
from src.config import (
    ELBOW_PLOT_PATH,
    SILHOUETTE_PATH,
    SELECTED_K_PATH,
    RANDOM_STATE
)


def find_optimal_k(max_k=10):
    """
    Finds the optimal number of clusters.

    Args:
        max_k (int): Maximum number of clusters.

    Returns:
        int: Best K based on Silhouette Score.
    """

    try:

        _, scaled_data = preprocess_data()

        if scaled_data is None:
            raise ValueError("Preprocessed data not available.")

        inertia_values = []
        silhouette_scores = []

        k_values = range(2, max_k + 1)

        print("=" * 50)
        print("Finding Optimal Number of Clusters")
        print("=" * 50)

        for k in k_values:

            model = KMeans(
                n_clusters=k,
                random_state=RANDOM_STATE,
                n_init=10
            )

            labels = model.fit_predict(scaled_data)

            inertia = model.inertia_

            score = silhouette_score(
                scaled_data,
                labels
            )

            inertia_values.append(inertia)
            silhouette_scores.append(score)

            print(
                f"K={k} | "
                f"Inertia={inertia:.2f} | "
                f"Silhouette={score:.4f}"
            )

        results = pd.DataFrame({
            "K": list(k_values),
            "Inertia": inertia_values,
            "Silhouette Score": silhouette_scores
        })

        results.to_csv(
            SILHOUETTE_PATH,
            index=False
        )

        # -------------------------
        # Elbow Plot
        # -------------------------

        plt.figure(figsize=(8, 5))

        plt.plot(
            k_values,
            inertia_values,
            marker="o"
        )

        plt.title("Elbow Method")
        plt.xlabel("Number of Clusters (K)")
        plt.ylabel("Inertia")
        plt.grid(True)

        plt.savefig(ELBOW_PLOT_PATH)
        plt.close()

        # -------------------------
        # Silhouette Plot
        # -------------------------

        plt.figure(figsize=(8, 5))

        plt.plot(
            k_values,
            silhouette_scores,
            marker="o"
        )

        plt.title("Silhouette Score")
        plt.xlabel("Number of Clusters (K)")
        plt.ylabel("Silhouette Score")
        plt.grid(True)

        plt.savefig("output/silhouette_plot.png")
        plt.close()

        best_row = results.loc[
            results["Silhouette Score"].idxmax()
        ]

        best_k = int(best_row["K"])

        pd.DataFrame({
            "Best_K": [best_k]
        }).to_csv(
            SELECTED_K_PATH,
            index=False
        )

        print("\n" + "=" * 50)
        print(f"Best K based on Silhouette Score: {best_k}")
        print(f"Best Silhouette Score: {best_row['Silhouette Score']:.4f}")
        print("=" * 50)

        return best_k

    except Exception as error:

        print(f"\nError: {error}")

        return None


if __name__ == "__main__":

    optimal_k = find_optimal_k()

    print(f"\nOptimal K = {optimal_k}")