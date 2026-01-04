import pandas as pd

# Load data
raw = pd.read_csv("ev_station_data.csv")
pred = pd.read_csv("ev_demand_prediction.csv")

# Merge
df = pd.merge(raw, pred, on="area_id")

# Convert demand to real scale
df["demand_score"] = df["predicted_demand"] * 10000

# Aggregate per location
loc_df = df.groupby("area_id").agg({
    "demand_score": "mean"
}).reset_index()

# Demand category using percentiles
low_t = loc_df["demand_score"].quantile(0.30)
high_t = loc_df["demand_score"].quantile(0.70)

def category(d):
    if d >= high_t:
        return "High"
    elif d >= low_t:
        return "Medium"
    else:
        return "Low"

loc_df["Category"] = loc_df["demand_score"].apply(category)

# ROI logic
price_per_charge = 30
loc_df["daily_users"] = (loc_df["demand_score"] / 40).astype(int)
loc_df["monthly_revenue"] = loc_df["daily_users"] * price_per_charge * 30
loc_df["chargers"] = (loc_df["demand_score"] / 10000).astype(int).clip(lower=1)
loc_df["setup_cost"] = loc_df["chargers"] * 70000 + 200000
loc_df["roi_months"] = (loc_df["setup_cost"] / loc_df["monthly_revenue"]).round(1)

# Recommendation logic
def recommend(row):
    if row["Category"] == "High" and row["roi_months"] <= 12:
        return "Best Choice"
    elif row["Category"] in ["High", "Medium"]:
        return "Good Option"
    else:
        return "Not Recommended"

loc_df["Recommendation"] = loc_df.apply(recommend, axis=1)

# Sort by best ROI
loc_df = loc_df.sort_values(by="roi_months")

print("\n📋 MULTI-LOCATION COMPARISON TABLE\n")
print("Location       | Demand | Category | ROI(months) | Chargers | Recommendation")
print("----------------------------------------------------------------------------")

for r in loc_df.itertuples():
    print(
        f"{r.area_id:13} | "
        f"{int(r.demand_score):6} | "
        f"{r.Category:8} | "
        f"{r.roi_months:10} | "
        f"{r.chargers:8} | "
        f"{r.Recommendation}"
    )
