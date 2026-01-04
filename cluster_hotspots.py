import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Step 1: Load preprocessed dataset
df = pd.read_csv("ev_station_preprocessed.csv")

# Step 2: Select features for clustering
X = df[["ev_cars", "ev_bikes", "population", "demand_score"]]

# Step 3: Apply KMeans (we try 3 clusters: High, Medium, Low)
kmeans = KMeans(n_clusters=3, random_state=42)
df["cluster"] = kmeans.fit_predict(X)

# Step 4: Save results
df.to_csv("ev_clustered_data.csv", index=False)
print("Clustering Completed Successfully!")
print(df.head())

# Step 5: Visualize clusters (Scatter plot based on ev_cars & population)
plt.figure(figsize=(8,6))
plt.scatter(df["ev_cars"], df["population"], c=df["cluster"], s=60)
plt.title("EV Charging Demand Clusters")
plt.xlabel("EV Cars Count")
plt.ylabel("Population")
plt.colorbar(label="Cluster Group")
plt.show()

print("\nCluster Meaning (usually):")
print("Cluster 0/1/2 → Compare means later to identify high demand")
