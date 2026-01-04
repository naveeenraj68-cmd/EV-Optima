import pandas as pd

print("\n⚡ EV CHARGING STATION DECISION SYSTEM ⚡")
print("="*55)
raw = pd.read_csv("ev_station_data.csv")
pred = pd.read_csv("ev_demand_prediction.csv")
df = pd.merge(raw, pred, on="area_id")
df["demand_score"] = df["predicted_demand"] * 10000
df["ev_growth_rate"] = df["ev_growth_rate_x"]
loc_df = df.groupby("area_id").agg({
    "demand_score": "mean",
    "ev_growth_rate": "mean"
}).reset_index()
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
price_per_charge = 30
loc_df["daily_users"] = (loc_df["demand_score"] / 40).astype(int)
loc_df["monthly_revenue"] = loc_df["daily_users"] * price_per_charge * 30
loc_df["chargers"] = (loc_df["demand_score"] / 10000).astype(int).clip(lower=1)
loc_df["setup_cost"] = loc_df["chargers"] * 70000 + 200000
loc_df["roi_months"] = (loc_df["setup_cost"] / loc_df["monthly_revenue"]).round(1)
print("\n TOP 5 BEST LOCATIONS\n")
top5 = loc_df.sort_values(by=["roi_months", "demand_score"], ascending=[True, False]).head(5)

for i, r in enumerate(top5.itertuples(), start=1):
    print(f"{i}. {r.area_id}")
    print(f"   Demand Score : {int(r.demand_score)}")
    print(f"   Category     : {r.Category}")
    print(f"   ROI (months) : {r.roi_months}")
    print(f"   Chargers     : {r.chargers}")
    print("-"*40)
print("\n LOCATION COMPARISON TABLE\n")
print("Location       Demand   Category   ROI(months)  Chargers")
print("-"*55)

for r in loc_df.sort_values(by="roi_months").itertuples():
    print(f"{r.area_id:13} {int(r.demand_score):7}   {r.Category:8}   {r.roi_months:10}   {r.chargers}")
print("\n FUTURE DEMAND FORECAST (1, 3, 5 years)\n")

years = [1, 3, 5]
for r in loc_df.itertuples():
    print(f" {r.area_id}")
    for y in years:
        future = r.demand_score * ((1 + r.ev_growth_rate/100) ** y)
        print(f"   After {y} year(s): {int(future)}")
    print("-"*40)

print("\n✅ ALL ANALYSIS COMPLETED SUCCESSFULLY")
