import pandas as pd

# Load data
raw = pd.read_csv("ev_station_data.csv")
pred = pd.read_csv("ev_demand_prediction.csv")

# Merge datasets
df = pd.merge(raw, pred, on="area_id")

# Convert demand to real scale
df["current_demand"] = df["predicted_demand"] * 10000

# 🔑 Select correct growth rate column from RAW data
# After merge it becomes ev_growth_rate_x
df["ev_growth_rate"] = df["ev_growth_rate_x"]

# Group per location
loc_df = df.groupby("area_id").agg({
    "current_demand": "mean",
    "ev_growth_rate": "mean"
}).reset_index()

# Forecast years
years = [1, 2, 3, 5]

print("\n📈 FUTURE EV DEMAND FORECAST (Growth-Based Model)\n")

for row in loc_df.itertuples():
    print(f"\n📍 Location: {row.area_id}")
    print(f"Current Demand: {int(row.current_demand)}")
    print(f"Growth Rate: {row.ev_growth_rate:.2f}%")

    for y in years:
        future_demand = row.current_demand * ((1 + row.ev_growth_rate / 100) ** y)
        print(f"  After {y} year(s): {int(future_demand)}")

print("\nForecasting completed successfully.")
