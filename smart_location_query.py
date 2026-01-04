import pandas as pd
from fuzzywuzzy import process

# Load data
raw = pd.read_csv("ev_station_data.csv")
pred = pd.read_csv("ev_demand_prediction.csv")

locations = list(raw["area_id"].unique())

print("\n--- Smart EV Location Assistant (NLP + Fuzzy Matching) ---\n")

user_input = input("Tell me location (You can type naturally): ").lower().strip()

# Fuzzy match nearest location even with spelling mistakes
best_match, score = process.extractOne(user_input, locations)

if score < 60:
    print("\n❗ Couldn't identify location clearly. Try again.")
    print("Examples: Adyar, Pallavakkam, Velachery, OMR...\n")
    exit()

print(f"\nInterpreted Location → {best_match}  (Confidence: {score}%)\n")

# Fetch values
raw_row = raw[raw["area_id"] == best_match].iloc[0]
pred_row = pred[pred["area_id"] == best_match].iloc[0]

demand = pred_row["predicted_demand"] * 10000
daily_users = int(demand / 40)
revenue = daily_users * 30

print("📍 Location Analysis Report")
print("--------------------------------------")
print(f"Population: {int(raw_row['population'])}")
print(f"EV Cars: {int(raw_row['ev_cars'])}")
print(f"EV Bikes: {int(raw_row['ev_bikes'])}")
print(f"Existing Stations: {int(raw_row['existing_stations'])}")
print(f"Nearest Station Distance: {raw_row['distance_to_nearest_station']:.2f} km")
print(f"Growth Rate: {raw_row['ev_growth_rate']:.2f}%")
print(f"\n🔥 Predicted Demand Score: {demand:.0f}")
print(f"👥 Estimated Daily Users: {daily_users}")
print(f"💰 Approx Revenue/day: ₹{revenue}")
print("--------------------------------------")

# Recommendation logic
avg = pred["predicted_demand"].mean() * 10000

if demand > avg * 1.3:
    print("Recommendation: 🚀 High potential! Best to set up an EV station here.\n")
elif demand > avg:
    print("Recommendation: 🟡 Moderate potential. Worth considering.\n")
else:
    print("Recommendation: 🔴 Low demand currently.\n")
