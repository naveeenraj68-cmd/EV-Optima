import pandas as pd

# Step 1: Load prediction dataset
df = pd.read_csv("ev_demand_prediction.csv")

# Step 2: Sort by predicted demand (highest first)
df_sorted = df.sort_values(by="predicted_demand", ascending=False)

# Step 3: Select Top 10 recommended locations
top_locations = df_sorted.head(10)

print("\n----- Top 10 Recommended Locations -----\n")
print(top_locations[["area_id", "population", "ev_cars", "ev_bikes", "existing_stations", 
                     "distance_to_nearest_station", "ev_growth_rate", "predicted_demand"]])

# Step 4: Save results
top_locations.to_csv("recommended_ev_locations.csv", index=False)
print("\nRecommended locations saved as recommended_ev_locations.csv")
