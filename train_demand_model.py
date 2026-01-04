import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import numpy as np

# Step 1: Load clustered dataset
df = pd.read_csv("ev_clustered_data.csv")

# Step 2: Define features (X) and target (y)
X = df[["ev_cars", "ev_bikes", "population", "existing_stations", "distance_to_nearest_station", "ev_growth_rate"]]
y = df["demand_score"]

# Step 3: Split data for training/testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 4: Train Random Forest Model
model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Step 5: Predict & Evaluate
y_pred = model.predict(X_test)

print("\n----- Model Evaluation -----")
print("R2 Score:", r2_score(y_test, y_pred))
print("MAE:", mean_absolute_error(y_test, y_pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test, y_pred)))

# Step 6: Save prediction output
df["predicted_demand"] = model.predict(X)

df.to_csv("ev_demand_prediction.csv", index=False)
print("\nPrediction file saved as ev_demand_prediction.csv")
print(df.head())
