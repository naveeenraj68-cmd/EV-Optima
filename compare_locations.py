import pandas as pd

raw = pd.read_csv("ev_station_data.csv")
pred = pd.read_csv("ev_demand_prediction.csv")

print("\n--- EV Station Location Comparison Tool ---\n")

loc1 = input("Enter first location (ex: Adyar): ").strip().lower()
loc2 = input("Enter second location (ex: Pallavakkam): ").strip().lower()

def get_data(loc):
    r = raw[raw['area_id'].str.lower() == loc]
    p = pred[pred['area_id'].str.lower() == loc]
    if r.empty or p.empty:
        return None
    row = r.iloc[0]
    demand = p.iloc[0]['predicted_demand']*10000
    return row['area_id'], row['ev_cars'], row['ev_bikes'], row['existing_stations'], row['distance_to_nearest_station'], row['ev_growth_rate'], demand

d1 = get_data(loc1)
d2 = get_data(loc2)

if not d1 or not d2:
    print("\n❗ One or both locations not found. Try: Adyar, Pallavakkam, Velachery...")
else:
    print("\nComparison Result:\n")
    print(f"{d1[0].upper()} VS {d2[0].upper()}")
    print("------------------------------------------")
    print(f"EV Cars: {d1[1]} vs {d2[1]}")
    print(f"EV Bikes: {d1[2]} vs {d2[2]}")
    print(f"Existing Stations: {d1[3]} vs {d2[3]}")
    print(f"Nearest Station Distance: {d1[4]:.2f} km vs {d2[4]:.2f} km")
    print(f"Growth Rate: {d1[5]:.2f}% vs {d2[5]:.2f}%")
    print(f"Predicted Demand: {d1[6]:.0f} vs {d2[6]:.0f}")

    print("\nRecommendation:")
    if d1[6] > d2[6]:
        print(f"➡ {d1[0]} is better for EV Charging Station 🚀")
    elif d2[6] > d1[6]:
        print(f"➡ {d2[0]} is better for EV Charging Station 🚀")
    else:
        print("Both locations have similar potential.")
