import pandas as pd

raw = pd.read_csv("ev_station_data.csv")
pred = pd.read_csv("ev_demand_prediction.csv")

# Merge datasets
df = pd.merge(raw, pred, on="area_id")

# Convert predicted demand to real scale
df["demand_score"] = df["predicted_demand"] * 10000

# 🔑 GROUP BY LOCATION (one row per location)
location_df = df.groupby("area_id").agg({
    "demand_score": "mean"
}).reset_index()

# Revenue & ROI logic
price_per_charge = 30

location_df["daily_users"] = (location_df["demand_score"] / 40).astype(int)
location_df["monthly_revenue"] = location_df["daily_users"] * price_per_charge * 30

location_df["chargers"] = (location_df["demand_score"] / 10000).astype(int).clip(lower=1)
location_df["setup_cost"] = location_df["chargers"] * 70000 + 200000

location_df["roi_months"] = (location_df["setup_cost"] / location_df["monthly_revenue"]).round(1)

# Sort best locations
top_n = location_df.sort_values(
    by=["roi_months", "demand_score"],
    ascending=[True, False]
).head(5)

print("\n🏆 TOP 5 BEST LOCATIONS TO BUILD EV CHARGING STATION\n")
print("Rank | Location | Avg Demand | ROI(months) | Chargers")

for i, row in enumerate(top_n.itertuples(), start=1):
    print(f"{i}. {row.area_id:12} | {int(row.demand_score):10} | {row.roi_months:10} | {row.chargers}")
