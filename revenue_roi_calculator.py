import pandas as pd

# Load data
raw = pd.read_csv("ev_station_data.csv")
pred = pd.read_csv("ev_demand_prediction.csv")

print("\n--- EV Charging Station ROI Calculator ---\n")

# Ask location
location = input("Enter location (Adyar, Pallavakkam, Velachery etc): ").strip().lower()

raw_row = raw[raw["area_id"].str.lower() == location]
pred_row = pred[pred["area_id"].str.lower() == location]

if raw_row.empty or pred_row.empty:
    print("\n❌ Location not found. Try: Adyar, Pallavakkam, Velachery, OMR, Guindy\n")
    exit()

r = raw_row.iloc[0]
p = pred_row.iloc[0]

# Demand (convert scaled to approx real)
demand_score = p["predicted_demand"] * 10000

# Simple business assumptions
daily_users = int(demand_score / 40)          # approx users/day
price_per_charge = 30                         # ₹
daily_revenue = daily_users * price_per_charge
monthly_revenue = daily_revenue * 30

# Charger & cost assumptions
chargers_needed = max(1, int(demand_score / 10000))
charger_cost = chargers_needed * 70000        # ₹70k per charger
infra_cost = 200000                            # base infra
total_cost = charger_cost + infra_cost

roi_months = total_cost / monthly_revenue

print("\n📍 LOCATION REPORT")
print("----------------------------------")
print(f"Location: {r['area_id']}")
print(f"EV Cars: {int(r['ev_cars'])}")
print(f"EV Bikes: {int(r['ev_bikes'])}")
print(f"Growth Rate: {r['ev_growth_rate']:.2f}%")

print("\n📊 DEMAND & REVENUE")
print(f"Predicted Demand Score: {int(demand_score)}")
print(f"Estimated Daily Users: {daily_users}")
print(f"Daily Revenue: ₹{daily_revenue}")
print(f"Monthly Revenue: ₹{monthly_revenue}")

print("\n💰 INVESTMENT & ROI")
print(f"Suggested Chargers: {chargers_needed}")
print(f"Total Setup Cost: ₹{total_cost}")
print(f"Estimated ROI Time: {roi_months:.1f} months")

if roi_months < 12:
    print("\n✅ Recommendation: VERY GOOD location (ROI < 1 year)")
elif roi_months < 24:
    print("\n🟡 Recommendation: GOOD location (ROI < 2 years)")
else:
    print("\n❌ Recommendation: NOT IDEAL (ROI too slow)")
