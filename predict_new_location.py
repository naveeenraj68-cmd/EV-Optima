import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# Load data
df = pd.read_csv("ev_demand_prediction.csv")

# Train model quickly for prediction
X = df[["ev_cars", "ev_bikes", "population", "existing_stations", "distance_to_nearest_station", "ev_growth_rate"]]
y = df["demand_score"]

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X, y)

print("\nEnter details for new area to evaluate charging station feasibility:\n")

ev_cars = float(input("EV Cars in area: "))
ev_bikes = float(input("EV Bikes in area: "))
population = float(input("Population: "))
existing_stations = float(input("Existing Charging Stations nearby: "))
distance = float(input("Distance to nearest station (km): "))
growth = float(input("EV Growth Rate (% yearly): "))

# Predict demand
new_data = [[ev_cars, ev_bikes, population, existing_stations, distance, growth]]
pred = model.predict(new_data)[0]

# Future 3-year demand projection
future_demand = pred * (1 + (growth/100))**3

print("\n-----------------------------")
print(f"Current Demand Score: {pred:.2f}")
print(f"Expected Demand After 3 Years: {future_demand:.2f}")

if pred > df['demand_score'].mean()*1.3:
    print("Recommendation: 🚀 Highly Suitable – Strong Potential for New EV Station")
elif pred > df['demand_score'].mean():
    print("Recommendation: 🟡 Moderate Suitability – Can Consider Building")
else:
    print("Recommendation: 🔴 Low Demand – Not ideal currently")

print("-----------------------------")
