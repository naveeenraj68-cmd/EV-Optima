import pandas as pd
import numpy as np

# Number of sample areas
n = 200  # We start simple. Can increase later.
places = ["Adyar","Pallavakkam","Velachery","OMR","Tambaram","T_Nagar","Guindy","Avadi","ECR","Anna_Nagar"]

np.random.seed(42)

data = {
    "area_id": [places[i % len(places)] for i in range(n)],
    "latitude": np.random.uniform(10.0, 14.0, n),
    "longitude": np.random.uniform(76.0, 80.0, n),
    "population": np.random.randint(20000, 150000, n),
    "ev_cars": np.random.randint(200, 5000, n),
    "ev_bikes": np.random.randint(100, 8000, n),
    "existing_stations": np.random.randint(0, 5, n),
    "distance_to_nearest_station": np.random.uniform(1, 15, n),
    "ev_growth_rate": np.random.uniform(5, 30, n)
}

df = pd.DataFrame(data)
df.to_csv("ev_station_data.csv", index=False)

print("Dataset generated successfully! File saved as ev_station_data.csv")
print(df.head())
