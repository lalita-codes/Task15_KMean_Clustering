from src.find_k import find_optimal_k
from src.train_kmeans import train_kmeans
from src.evaluate import evaluate_model
from src.profile_clusters import profile_clusters
from src.stability_check import check_stability
from src.recommend_actions import recommend_actions
from src.visualize import visualize_clusters


def main():

    try:
        print("=" * 60)
        print("TASK 15 - K-MEANS CLUSTERING")
        print("=" * 60)

        # Step 1
        print("\nStep 1: Finding Optimal K...")
        best_k = find_optimal_k()

        if best_k is None:
            raise ValueError("Unable to determine optimal K.")

        print(f"\nUsing Optimal K = {best_k}")

        # Step 2 (TRAIN ONCE ONLY)
        print("\nStep 2: Training Model...")
        model, labels, scaled_data = train_kmeans(best_k)

        # Step 3
        print("\nStep 3: Evaluating Model...")
        evaluate_model(model, labels, scaled_data, best_k)

        # Step 4
        print("\nStep 4: Profiling Clusters...")
        profile_clusters(scaled_data, labels, best_k)

        # Step 5
        print("\nStep 5: Checking Stability...")
        check_stability(scaled_data, best_k)

        # Step 6
        print("\nStep 6: Generating Business Actions...")
        action_df = recommend_actions(labels, best_k)

        # Step 7
        print("\nStep 7: Visualizing Clusters...")
        visualize_clusters(model, scaled_data, labels)

        print("\n" + "=" * 60)
        print("TASK 15 COMPLETED SUCCESSFULLY")
        print("=" * 60)

    except Exception as error:
        print(f"\nPipeline Error: {error}")


if __name__ == "__main__":
    main()