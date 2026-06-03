import geopandas as gpd
import requests


def download_and_load_geo_json_data(url, local_path):

    # Exposure of Local Identity Units (NILs) to urban heat - July 2024
    try:
        content = requests.get(url).content
        gdf_geo = gpd.read_file(content, encoding="utf-8")
        print("Geo data loaded successfully from URL.")
        return gdf_geo
    except Exception as e:
        print(f"Error fetching geo data from URL: {e}")
        if local_path.exists():
            try:
                gdf_geo = gpd.read_file(local_path, encoding="utf-8")
                print("Geo data loaded successfully from local file.")
                return gdf_geo
            except Exception as e:
                print(f"Error loading geo data from local file: {e}")
        return None
