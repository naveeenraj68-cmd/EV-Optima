import pandas as pd

# Load prediction data
pred = pd.read_csv("ev_demand_prediction.csv")

# Convert predicted demand to real scale
pred["demand_score"] = pred["predicted_demand"] * 10000

# Group by location (important!)
location_df = pred.groupby("area_id").agg({
    "demand_score": "mean"
}).reset_index()

# Calculate percentile thresholds
low_threshold = location_df["demand_score"].quantile(0.30)
high_threshold = location_df["demand_score"].quantile(0.70)

# Categorize demand
def categorize(demand):
    if demand >= high_threshold:
        return "High"
    elif demand >= low_threshold:
        return "Medium"
    else:
        return "Low"

location_df["demand_category"] = location_df["demand_score"].apply(categorize)

# Sort for display
location_df = location_df.sort_values(by="demand_score", ascending=False)

print("\n📊 DEMAND CATEGORY BY LOCATION\n")
print("Location       | Avg Demand | Category")
print("----------------------------------------")

for row in location_df.itertuples():
    print(f"{row.area_id:13} | {int(row.demand_score):10} | {row.demand_category}")
