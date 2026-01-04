import pandas as pd
import folium

# Load full dataset and recommended locations
df = pd.read_csv("ev_demand_prediction.csv")
top_df = pd.read_csv("recommended_ev_locations.csv")

# Create map centered around average coordinates
center_lat = df["latitude"].mean()
center_lon = df["longitude"].mean()
ev_map = folium.Map(location=[center_lat, center_lon], zoom_start=8)

# Plot all locations (green markers)
for _, row in df.iterrows():
    folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=4,
        popup=f"Area: {row['area_id']}\nDemand: {row['predicted_demand']:.2f}",
        color="green",
        fill=True
    ).add_to(ev_map)

# Plot top recommended stations (red markers)
for _, row in top_df.iterrows():
    folium.Marker(
        location=[row["latitude"], row["longitude"]],
        popup=f"Recommended Area: {row['area_id']}\nDemand: {row['predicted_demand']:.2f}",
        icon=folium.Icon(color="red", icon="bolt", prefix="fa")
    ).add_to(ev_map)

# Save map
ev_map.save("ev_station_map.html")
print("\nMap generated successfully! Open ev_station_map.html in browser.")
