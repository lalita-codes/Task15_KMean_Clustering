import joblib
from sklearn.cluster import KMeans

from src.preprocess import preprocess_data
from src.config import (
    KMEANS_MODEL_PATH,
    RANDOM_STATE,
    DEFAULT_K,
    N_INIT,
    MAX_ITER
)


def train_kmeans(k=None):

    try:
        df, scaled_data = preprocess_data()

        if scaled_data is None:
            raise ValueError("Preprocessed data not available.")

        if k is None:
            k = DEFAULT_K

        model = KMeans(
            n_clusters=k,
            random_state=RANDOM_STATE,
            n_init=N_INIT,
            max_iter=MAX_ITER
        )

        labels = model.fit_predict(scaled_data)

        joblib.dump(model, KMEANS_MODEL_PATH)

        print("=" * 50)
        print("K-Means Model Trained Successfully")
        print("=" * 50)

        print(f"Number of Clusters: {k}")

        return model, labels, scaled_data

    except Exception as e:
        print(f"Error in train_kmeans: {e}")
        return None, None, None