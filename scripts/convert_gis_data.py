import geopandas as gpd

gdf = gpd.read_file(
    "data/chymowit-buses-export.gpkg",
    layer='python_bus_data'
)

excel_df = gdf.drop(columns='geometry')

excel_df.to_excel(
    "data/prt_route_data.xlsx",
    index=False
)

geojson_gdf = gdf.to_crs(epsg=4326)

geojson_gdf.to_file(
    "data/prt_route_geometry.geojson",
    driver="GeoJSON"
)

print("GIS conversion complete")
print(f'Exported {len(gdf)} records')