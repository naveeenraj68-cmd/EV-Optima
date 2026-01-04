import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import numpy as np

df = pd.read_csv("ev_station_data.csv")   # raw data

# features and target
X = df[["ev_cars","ev_bikes","population","existing_stations","distance_to_nearest_station","ev_growth_rate"]]
y = df["population"]*0.2 + df["ev_cars"]*0.4 + df["ev_bikes"]*0.3 + df["ev_growth_rate"]*0.1  # same logic as demand

# split data
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = RandomForestRegressor(n_estimators=200)
model.fit(X_train,y_train)

y_pred = model.predict(X_test)

print("------ MODEL ACCURACY CHECK ------")
print("R2 Score        :", r2_score(y_test,y_pred))
print("MAE             :", mean_absolute_error(y_test,y_pred))
print("RMSE            :", np.sqrt(mean_squared_error(y_test,y_pred)))

print("\nSample comparison (Actual vs Predicted):")
for i in range(5):
    print(f"Actual: {y_test.iloc[i]:.2f}  |  Predicted: {y_pred[i]:.2f}")
