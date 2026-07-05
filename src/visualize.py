def visualize_clusters(model, scaled_data, labels):

    import matplotlib.pyplot as plt
    from sklearn.decomposition import PCA
    from src.config import VISUALIZATION_PATH

    try:
        pca = PCA(n_components=2)
        reduced = pca.fit_transform(scaled_data)

        plt.scatter(reduced[:, 0], reduced[:, 1], c=labels)
        plt.title("Clusters")
        plt.savefig(VISUALIZATION_PATH)
        plt.show()

        print("Saved visualization")

    except Exception as e:
        print(e)