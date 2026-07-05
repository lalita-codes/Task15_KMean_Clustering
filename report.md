## Task 15 - K-Means Clustering Report

# Project Title

Customer Segmentation using K-Means Clustering

---

# Objective

The objective of this project is to apply the K-Means Clustering algorithm to discover natural customer groups based on their purchasing behavior. The identified clusters are evaluated, interpreted, and used to generate meaningful business recommendations that support data-driven decision-making.

---

# Dataset

Dataset Name: Wholesale Customers Dataset

The dataset contains annual spending information of wholesale customers across different product categories.

Features

- Channel
- Region
- Fresh
- Milk
- Grocery
- Frozen
- Detergents_Paper
- Delicatessen

---

# Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Jupyter Notebook
- Visual Studio Code (VS Code)

---

# Algorithm Explanation

This project uses the K-Means Clustering algorithm, an unsupervised machine learning technique that groups customers with similar purchasing behavior into clusters.

The algorithm works by:

- Selecting the number of clusters (K).
- Assigning each customer to the nearest cluster centroid.
- Updating the centroid positions.
- Repeating the process until the clusters stabilize.

The optimal number of clusters was selected using:

- Elbow Method (Inertia)
- Silhouette Score

The final clustering quality was evaluated using both metrics before interpreting the business meaning of each cluster.

---

# Methodology

The project was completed using the following steps:

1. Loaded the Wholesale Customers dataset.
2. Performed Exploratory Data Analysis (EDA).
3. Checked for missing values and duplicate records.
4. Standardized the dataset using StandardScaler.
5. Determined the optimal number of clusters using the Elbow Method and Silhouette Score.
6. Trained the K-Means clustering model.
7. Evaluated the model using Inertia and Silhouette Score.
8. Profiled each cluster based on average feature values.
9. Assigned business-friendly names to each customer segment.
10. Generated business recommendations for every cluster.
11. Verified cluster stability using multiple random states.
12. Visualized the clusters using Principal Component Analysis (PCA).

---

# Error Handling and Validation

The project includes validation and exception handling to ensure reliable execution.

- Verified dataset availability before loading.
- Checked for missing values.
- Checked for duplicate records.
- Used try-except blocks to handle runtime exceptions.
- Saved preprocessing artifacts for reproducibility.
- Verified clustering stability across different random seeds.

---

# Results

The project successfully completed the complete K-Means clustering pipeline.

Results include:

- Dataset successfully preprocessed and standardized.
- Optimal number of clusters identified.
- K-Means model trained successfully.
- Cluster quality evaluated using Inertia and Silhouette Score.
- Customer segments profiled using average feature values.
- Business-friendly names assigned to every cluster.
- Business recommendations generated for all customer segments.
- Cluster stability verified using multiple random seeds.
- Cluster visualization created using PCA.

---

# Business Interpretation

The generated customer segments were interpreted as:

- Low Spend Customers – Target with discounts and re-engagement campaigns.
- Regular Grocery Buyers – Reward with loyalty programs.
- High Grocery Spend Customers – Offer premium services and exclusive promotions.
- Retail Channel Customers – Provide wholesale pricing strategies.
- Bulk Industrial Buyers – Offer bulk purchase discounts.
- Frozen Goods Buyers – Promote frozen product bundles.
- Premium Delicassen Buyers – Retain using premium loyalty benefits.
- High Fresh Produce Buyers – Promote fresh produce offers.

---

# Project Outputs

The project generates the following outputs:

- scaler.pkl
- kmeans_model.pkl
- elbow_plot.png
- silhouette_scores.csv
- clustered_data.csv
- cluster_profile.csv
- cluster_actions.csv
- stability_results.txt
- cluster_visualization.png

---

# Live Verification

The complete pipeline was executed successfully on the Wholesale Customers dataset.

Execution included:

- Data loading and preprocessing.
- Missing value and duplicate checking.
- Optimal K selection.
- K-Means model training.
- Model evaluation.
- Cluster profiling.
- Business interpretation.
- Stability testing.
- Business action recommendations.
- Cluster visualization.

# Evidence of execution:

- Screen recording of the complete pipeline.
- Generated output files and visualizations.

---

# Conclusion

This project successfully applied the K-Means Clustering algorithm to identify meaningful customer segments from the Wholesale Customers dataset. The clustering quality was validated using Inertia and Silhouette Score, interpreted through business-friendly cluster profiles, and supported with actionable recommendations. The stability analysis demonstrated consistent clustering across multiple random states, making the solution suitable for customer segmentation and business decision-making.

The project demonstrates a complete end-to-end unsupervised machine learning workflow, including preprocessing, clustering, evaluation, interpretation, visualization, validation, and business recommendation generation.