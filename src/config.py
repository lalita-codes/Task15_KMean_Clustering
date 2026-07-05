"""
Central configuration file for the K-Means Clustering project.
Stores dataset paths, model paths, output paths, and constants.
"""

import os

try:
    # =========================
    # Project Directories
    # =========================
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    DATA_DIR = os.path.join(BASE_DIR, "data")
    MODELS_DIR = os.path.join(BASE_DIR, "models")
    OUTPUT_DIR = os.path.join(BASE_DIR, "output")

    # =========================
    # Dataset Path
    # =========================
    DATA_PATH = os.path.join(DATA_DIR, "Wholesale_Customers.csv")

    # =========================
    # Model Paths
    # =========================
    SCALER_PATH = os.path.join(MODELS_DIR, "scaler.pkl")
    KMEANS_MODEL_PATH = os.path.join(MODELS_DIR, "kmeans_model.pkl")

    # =========================
    # Output Paths
    # =========================
    ELBOW_PLOT_PATH = os.path.join(OUTPUT_DIR, "elbow_plot.png")
    SILHOUETTE_PATH = os.path.join(OUTPUT_DIR, "silhouette_scores.csv")
    SELECTED_K_PATH = os.path.join(OUTPUT_DIR, "selected_k.csv")
    CLUSTER_DATA_PATH = os.path.join(OUTPUT_DIR, "clustered_data.csv")
    PROFILE_PATH = os.path.join(OUTPUT_DIR, "cluster_profile.csv")
    ACTION_PATH = os.path.join(OUTPUT_DIR, "cluster_actions.csv")
    STABILITY_PATH = os.path.join(OUTPUT_DIR, "stability_results.txt")
    VISUALIZATION_PATH = os.path.join(OUTPUT_DIR, "cluster_visualization.png")

    # =========================
    # K-Means Parameters
    # =========================
    RANDOM_STATE = 42
    MAX_K = 10
    DEFAULT_K = 4
    N_INIT = 10
    MAX_ITER = 300

    # =========================
    # Create Required Folders
    # =========================
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(MODELS_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

except Exception as error:
    print(f"Configuration Error: {error}")