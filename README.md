## Task 15 - K-Means Clustering

# Project Overview

This project applies the K-Means Clustering algorithm to the Wholesale Customers dataset to discover natural customer groups based on their purchasing behavior. The clusters are evaluated, profiled, interpreted, and visualized to support business decision-making.

---

# Objectives

- Load and preprocess the dataset.
- Determine the optimal number of clusters.
- Train a K-Means clustering model.
- Evaluate clustering quality using Inertia and Silhouette Score.
- Profile and interpret customer segments.
- Check cluster stability across different random states.
- Visualize the resulting clusters.
- Recommend business actions for each customer segment.

---

# Project Structure

Task15_KMeans_Clustering/
│
├── data/
│   └── Wholesale_Customers.csv
│
├── models/
│   ├── scaler.pkl
│   └── kmeans_model.pkl
│
├── notebook/
│   └── EDA.ipynb
│
├── output/
│   ├── elbow_plot.png
│   ├── silhouette_scores.csv
│   ├── clustered_data.csv
│   ├── cluster_profile.csv
│   ├── cluster_actions.csv
│   ├── stability_results.txt
│   ├── selected_k.csv
│   ├── silhouette_plot.png
│   └── cluster_visualization.png
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_loader.py
│   ├── preprocess.py
│   ├── find_k.py
│   ├── train_kmeans.py
│   ├── evaluate.py
│   ├── profile_clusters.py
│   ├── stability_check.py
│   ├── recommend_actions.py
│   └── visualize.py
│
├── .gitignore
├── main.py
├── requirements.txt
├── report.md
└── README.md

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Jupyter Notebook
- VS Code

---

# Algorithm Explanation

This project uses the K-Means Clustering algorithm, an unsupervised machine learning technique that groups customers with similar purchasing behavior.

The optimal number of clusters is determined using:

- Elbow Method to compare Inertia values.
- Silhouette Score to evaluate clustering quality.

The final model is evaluated using Inertia and Silhouette Score. Each cluster is then profiled, assigned a business-friendly name, and mapped to an appropriate business recommendation.

---

# Workflow

1. Load the dataset.
2. Preprocess and standardize the data.
3. Find the optimal number of clusters using the Elbow Method and Silhouette Score.
4. Train the K-Means model.
5. Evaluate clustering performance.
6. Generate cluster profiles.
7. Check clustering stability across different random states.
8. Recommend business actions.
9. Visualize the clusters using PCA.

---

# Outputs

The project generates the following outputs:

- Trained K-Means model
- Saved StandardScaler
- Elbow plot
- Silhouette scores
- Clustered dataset
- Cluster profile
- Cluster action recommendations
- Stability report
- Cluster visualization

---

# Business Interpretation

Each cluster is mapped to meaningful customer segments:

- Low Spend Customers → Discount targeting
- Regular Grocery Buyers → Loyalty rewards
- High Grocery Spend Customers → Premium offers
- Retail Channel Customers → Wholesale pricing
- Bulk Industrial Buyers → Bulk purchase discounts
- Frozen Goods Buyers → Frozen product promotions
- Premium Delicassen Buyers → Premium loyalty benefits
- High Fresh Produce Buyers → Fresh produce promotions

---

# Error Handling

The project includes validation and error handling to ensure reliable execution.

- Checks whether the dataset exists before loading.
- Handles missing dataset errors.
- Checks for missing values.
- Detects duplicate records.
- Uses try-except blocks for runtime exception handling.
- Validates preprocessing before model training.
- Performs stability testing using multiple random seeds.

---

# Live Verification

The complete K-Means clustering pipeline was successfully executed on the Wholesale Customers dataset.

Verification includes:

- Successful terminal execution.
- Data preprocessing.
- Optimal K selection.
- Model training.
- Evaluation using Inertia and Silhouette Score.
- Cluster profiling.
- Stability testing across different random states.
- Business action recommendations.
- Cluster visualization.
- Generated output files.

# Evidence included:

- Screen recording of pipeline execution

---

# How to Run

Install Dependencies

pip install -r requirements.txt

Run the Project

python main.py

---

# Dataset

Dataset: Wholesale Customers Dataset

Features include:

- Channel
- Region
- Fresh
- Milk
- Grocery
- Frozen
- Detergents_Paper
- Delicatessen

---

# Results

The project successfully grouped customers into meaningful business segments using the K-Means Clustering algorithm. Cluster quality was evaluated using Inertia and Silhouette Score. Each cluster was interpreted through profiling, assigned a business-friendly name, and linked with actionable business recommendations. Stability testing across multiple random states demonstrated consistent clustering performance.

---

# Conclusion

This project demonstrates how K-Means Clustering can be applied to perform customer segmentation using real-world purchasing data. The complete pipeline includes preprocessing, clustering, evaluation, interpretation, visualization, and business recommendations, making it suitable for data-driven customer analysis and business decision-making.