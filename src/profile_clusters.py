def profile_clusters(scaled_data, labels, k):

    try:
        import pandas as pd
        from src.preprocess import preprocess_data
        from src.config import PROFILE_PATH, CLUSTER_DATA_PATH

        # STEP 1: load ORIGINAL data (not scaled)
        df, _ = preprocess_data()

        if df is None:
            raise ValueError("Original dataset not found")

        # STEP 2: add cluster labels
        df["Cluster"] = labels

        # cluster business names mapping
        cluster_names = {
            0: "Low Spend Customers",
            1: "Regular Grocery Buyers",
            2: "High Grocery Spend Customers",
            3: "Retail Channel Customers",
            4: "Bulk Industrial Buyers",
            5: "Frozen Goods Buyers",
            6: "Premium Delicassen Buyers",
            7: "High Fresh Produce Buyers"
        }

        df["Cluster_Name"] = df["Cluster"].map(cluster_names)

        # STEP 3: save full dataset with cluster
        df.to_csv(CLUSTER_DATA_PATH, index=False)

        # STEP 4: cluster summary using real values
        cluster_profile = df.groupby("Cluster_Name").mean()

        # save profile
        cluster_profile.to_csv(PROFILE_PATH)

        print("=" * 50)
        print("Cluster Profiling Completed")
        print("=" * 50)

        print(f"Clusters: {k}")
        print("\nCluster-wise Business Profiles:\n")
        print(cluster_profile)

        print("\n===== BUSINESS CLUSTER SUMMARY =====")
        print(df[["Cluster", "Cluster_Name"]].drop_duplicates().sort_values("Cluster"))

        return cluster_profile

    except Exception as e:
        print(f"Error: {e}")
        return None