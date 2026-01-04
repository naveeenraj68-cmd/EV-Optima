import pandas as pd

# Load both raw & predicted data
raw = pd.read_csv("ev_station_data.csv")                  # ORIGINAL VALUES
pred = pd.read_csv("ev_demand_prediction.csv")            # CONTAINS predicted_demand (scaled)

print("\n--- EV Station Location Checker ---\n")

loc = input("Enter location (Adyar, Pallavakkam, Velachery, etc): ").strip().lower()

# Match area ignoring spaces/case
raw_match = raw[raw['area_id'].str.lower() == loc]
pred_match = pred[pred['area_id'].str.lower() == loc]

if raw_match.empty or pred_match.empty:
    print("\n❗ Location not found! Try:")
    print("Adyar, Pallavakkam, Velachery, OMR, Tambaram, T_Nagar, Guindy, Avadi, ECR, Anna_Nagar\n")
else:
    r = raw_match.iloc[0]     # real numbers
    p = pred_match.iloc[0]    # predicted demand

    # Calculate metrics
    demand = p['predicted_demand'] * 10000        # convert scaled demand to actual approx
    daily_users = int(demand / 40)                # approx usage model
    revenue = daily_users * 30                    # ₹30/charge assumption

    print(f"\n📍 Location: {r['area_id']}")
    print("--------------------------------")
    print(f"Population: {int(r['population'])}")
    print(f"EV Cars: {int(r['ev_cars'])}")
    print(f"EV Bikes: {int(r['ev_bikes'])}")
    print(f"Existing Stations: {int(r['existing_stations'])}")
    print(f"Nearest Station Distance: {r['distance_to_nearest_station']:.2f} km")
    print(f"Growth Rate: {r['ev_growth_rate']:.2f}%")

    print(f"\n🔥 Predicted Demand Score: {demand:.0f}")
    print(f"👥 Estimated Daily Users: {daily_users}")
    print(f"💰 Estimated Daily Revenue: ₹{revenue}/day")
    print("--------------------------------")

    avg = pred['predicted_demand'].mean() * 10000

    if demand > avg * 1.3:
        print("Recommendation: 🚀 High demand zone — Best to set up a station here!\n")
    elif demand > avg:
        print("Recommendation: 🟡 Good potential — Can consider building.\n")
    else:
        print("Recommendation: 🔴 Low demand — Not ideal right now.\n")
