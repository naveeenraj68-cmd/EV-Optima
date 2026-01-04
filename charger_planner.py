import pandas as pd
raw = pd.read_csv("ev_station_data.csv")
pred = pd.read_csv("ev_demand_prediction.csv")

print("\n--- EV Charging Station Planner ---\n")

location = input("Enter location: ").strip().lower()

raw_row = raw[raw["area_id"].str.lower() == location]
pred_row = pred[pred["area_id"].str.lower() == location]

if raw_row.empty or pred_row.empty:
    print("\n Location not found.\n")
    exit()

r = raw_row.iloc[0]
p = pred_row.iloc[0]

demand_score = p["predicted_demand"] * 10000
daily_users = int(demand_score / 40)
fast_chargers = max(1, daily_users // 200)
slow_chargers = max(1, (daily_users - fast_chargers*200) // 80)

# Space calculation
fast_space = fast_chargers * 300
slow_space = slow_chargers * 150
extra_space = 500

total_space = fast_space + slow_space + extra_space

print("\n📍 LOCATION:", r["area_id"])
print("-----------------------------------")
print(f"Estimated Daily EV Users: {daily_users}")

print("\n🔌 CHARGER PLAN")
print(f"Fast Chargers Needed: {fast_chargers}")
print(f"Slow Chargers Needed: {slow_chargers}")

print("\n📐 SPACE REQUIREMENT")
print(f"Fast Chargers Space: {fast_space} sq.ft")
print(f"Slow Chargers Space: {slow_space} sq.ft")
print(f"Extra Infra Space: {extra_space} sq.ft")
print("-----------------------------------")
print(f"TOTAL REQUIRED LAND: {total_space} sq.ft")

# Final recommendation
if total_space <= 2000:
    print("\n✅ Small station possible (≤ 2000 sq.ft)")
elif total_space <= 4000:
    print("\n🟡 Medium station required (2000–4000 sq.ft)")
else:
    print("\n🚀 Large commercial station required (> 4000 sq.ft)")
