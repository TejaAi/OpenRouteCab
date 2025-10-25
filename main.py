import pandas as pd
import folium
import openrouteservice
from openrouteservice import convert
from time import sleep
import os
import sys
from dotenv import load_dotenv
load_dotenv()
import json

config_path = "config/config.json"
with open(config_path, 'r') as f:
    config = json.load(f)


# === CONFIGURATION ===
API_KEY = os.getenv("OPEN_ROUTE_API_KEY")


def get_route(coords:list,MAP_HTML:str):
    client = openrouteservice.Client(key=API_KEY)
    route = client.directions(
    coordinates=coords + [coords[0]],  # return to start
    profile='driving-car',
    format='geojson'
    )
    # Extract distance in km
    total_distance = route['features'][0]['properties']['summary']['distance'] / 1000
    # === STEP 3: Plot Route on Map ===
    m = folium.Map(location=coords[0][::-1], zoom_start=13)
    folium.Marker(coords[0][::-1], tooltip="Start").add_to(m)

    for coord in coords[1:]:
        folium.Marker(coord[::-1], icon=folium.Icon(color='green')).add_to(m)

    folium.GeoJson(route, name="Route").add_to(m)
    map_path = os.path.dirname(f"Data/Maps/{MAP_HTML}")
    os.makedirs(map_path, exist_ok=True)
    m.save(f"{map_path}/{MAP_HTML}")
    return total_distance

def main():
    df_output = pd.DataFrame()
    input_path = config.get("input_file", "Data/input/sample_route.csv")
    df = pd.read_csv(input_path)
    directions = df.iloc[:,3:]
    directions_list = directions.values.tolist()

    for index, row in enumerate(directions_list):
        coords = [eval(point) for point in row if pd.notna(point)]
        coords = [(coord[1], coord[0]) for coord in coords]  # ORS expects [lon, lat]
        MAP_HTML = f"route_map_{index+1}.html"
        total_distance = get_route(coords, MAP_HTML)
        df_output = pd.concat([df_output, pd.DataFrame({
            'Route_Number': [df.iloc[index,0]],
            'Total_Distance_km': [total_distance],
            'Map_HTML': [MAP_HTML]
        })], ignore_index=True)
    output_path = config.get("output_file", "Data/output/route_output.csv")
    df_output.to_csv(output_path, index=False)
    print(f"Route processing complete. Output saved to '{output_path}'.")

if __name__ == "__main__":
    main()