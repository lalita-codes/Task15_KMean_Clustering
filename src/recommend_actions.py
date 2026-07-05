def recommend_actions(labels, k):

    try:
        import pandas as pd
        from src.preprocess import preprocess_data

        df, _ = preprocess_data()
        df["Cluster"] = labels

        cluster_map = {
            0: ("Low Spend Customers", "Send discounts and re-engagement offers"),
            1: ("Regular Grocery Buyers", "Provide loyalty points"),
            2: ("High Grocery Spend Customers", "Premium offers and VIP treatment"),
            3: ("Retail Channel Customers", "Give wholesale pricing"),
            4: ("Bulk Industrial Buyers", "Offer bulk purchase discounts"),
            5: ("Frozen Goods Buyers", "Promote frozen product bundles"),
            6: ("Premium Delicassen Buyers", "Offer premium loyalty benefits"),
            7: ("High Fresh Produce Buyers", "Promote fresh produce deals")
        }

        df["Business Name"] = df["Cluster"].map(lambda x: cluster_map[x][0])
        df["Recommended Action"] = df["Cluster"].map(lambda x: cluster_map[x][1])

        result = (
    df[["Cluster", "Business Name", "Recommended Action"]]
    .drop_duplicates()
    .sort_values("Cluster")
    .reset_index(drop=True)
)
        
        print(result)

        return result

    except Exception as e:
        print("Action Error:", e)
        return None