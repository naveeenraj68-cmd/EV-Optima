import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Step 1: Load dataset
df = pd.read_csv("ev_station_data.csv")
print("\n----- Dataset Loaded -----")
print(df.head())

# Step 2: Check for missing values
print("\n----- Missing Values -----")
print(df.isnull().sum())

# Step 3: Create demand_score (key feature for ML)
# Higher EV vehicles + population + growth = more demand
df["demand_score"] = (df["ev_cars"]*0.4) + (df["ev_bikes"]*0.3) + (df["population"]*0.2) + (df["ev_growth_rate"]*0.1)

print("\n----- Demand Score Added -----")
print(df[["area_id", "demand_score"]].head())

# Step 4: Normalize selected features for clustering
features_to_scale = ["ev_cars", "ev_bikes", "population", "existing_stations", "distance_to_nearest_station", "ev_growth_rate", "demand_score"]

scaler = MinMaxScaler()
df_scaled = df.copy()
df_scaled[features_to_scale] = scaler.fit_transform(df_scaled[features_to_scale])

# Save scaled dataset
df_scaled.to_csv("ev_station_preprocessed.csv", index=False)

print("\nPreprocessing Completed Successfully!")
print("File saved as: ev_station_preprocessed.csv")
