import json
import geopandas as gpd

def load_route_geojson(geojson_path):

    gdf = gpd.read_file(geojson_path)

    gdf = gdf.to_crs(epsg=4326)

    return json.loads(gdf.to_json())

    bounds = gdf.total_bounds

    center_lat = (bounds[1] + bounds[3])/2
    center_long = (bounds[0] + bounds[2])/2

    m = folium.Map(
        location=[center_lat, center_long],
        zoom_start=12,
        titles='CartoDB positron'
    )

    folium.GeoJson(
        gdf.to_json(),
        name='PRT Route Coverage',
        tooltip=folium.GeoJsonTooltip(
            fields=[
                "route_code",
                "route_name",
                "direction",
                "RouteScore"
            ],
            aliases=[
                "Route:",
                "Name:",
                "Direction:",
                "Score:"
            ]
        ),
        style_function=lambda feature: {
            "fillColor": '#3388ff',
            "color": '#1d4ed8',
            "weight": 1,
            "fillOpacity": 0.35
        }
    ).add_to(m)

    folium.LayerControl().add_to(m)

    return m