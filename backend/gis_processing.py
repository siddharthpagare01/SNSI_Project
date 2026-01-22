"""
gis_processing.py
Handles GIS operations:
- Load district shapefile
- Join SNSI values
- Generate color-coded GeoJSON
"""

import geopandas as gpd
from database import get_latest_snsi_for_district, get_all_latest_snsi

# -------------------------------
# FILE PATHS
# -------------------------------
SHAPEFILE_PATH = "../data/districts.shp"

# -------------------------------
# COLOR SCALE (1–100)
# -------------------------------
def get_color(snsi):
    if snsi <= 20:
        return "#8B0000"  # Dark Red
    elif snsi <= 40:
        return "#FF8C00"  # Orange
    elif snsi <= 60:
        return "#FFD700"  # Yellow
    elif snsi <= 80:
        return "#7CFC00"  # Light Green
    else:
        return "#006400"  # Dark Green


# -------------------------------
# USER MAP (SINGLE DISTRICT)
# -------------------------------
def generate_geojson_for_user(district_id):
    """
    Returns GeoJSON for one district only
    """

    # Load shapefile
    gdf = gpd.read_file(SHAPEFILE_PATH)

    # Filter district
    gdf = gdf[gdf["district_id"] == district_id]

    # Get latest SNSI
    snsi_value = get_latest_snsi_for_district(district_id)

    # Add SNSI + color
    gdf["SNSI"] = snsi_value
    gdf["color"] = get_color(snsi_value)

    # Convert to GeoJSON
    return gdf.to_json()


# -------------------------------
# ADMIN MAP (ALL DISTRICTS)
# -------------------------------
def generate_geojson_for_admin():
    """
    Returns GeoJSON for all districts
    """

    # Load shapefile
    gdf = gpd.read_file(SHAPEFILE_PATH)

    # Get SNSI data
    snsi_data = get_all_latest_snsi()
    snsi_map = {row["district_id"]: row["snsi"] for row in snsi_data}

    # Assign SNSI + color
    gdf["SNSI"] = gdf["district_id"].apply(
        lambda d: snsi_map.get(d, 0)
    )
    gdf["color"] = gdf["SNSI"].apply(get_color)

    return gdf.to_json()
