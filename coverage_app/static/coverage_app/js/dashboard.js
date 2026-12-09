document.addEventListener("DOMContentLoaded", function () {

    const routeElement = document.getElementById("route-data");

    if (!routeElement) {
        console.error("Route GeoJSON data was not found.");
        return;
    }

    const routeData = JSON.parse(routeElement.textContent);

    const map = new maplibregl.Map({
        container: "map",
        style: "https://tiles.openfreemap.org/styles/liberty",
        center: [-80.0, 40.44],
        zoom: 11
    });

    map.addControl(new maplibregl.NavigationControl());

    map.on("load", function () {

        // Add route GeoJSON
        map.addSource("prt-routes", {
            type: "geojson",
            data: routeData
        });

        // Generate a different color for each unique route
        const colors = [
            "#2563EB", "#DC2626", "#16A34A",
            "#9333EA", "#EA580C", "#0891B2",
            "#DB2777", "#65A30D", "#4F46E5",
            "#CA8A04", "#0F766E", "#7C3AED",
            "#E11D48", "#0284C7", "#A16207"
        ];

        // Get unique route codes from the GeoJSON properties
        const routeCodes = [
            ...new Set(
                routeData.features.map(feature =>
                    String(
                        feature.properties.route_code ??
                        feature.properties.route_name ??
                        "Unknown"
                    )
                )
            )
        ];

        const colorExpression = ["match", ["to-string", ["get", "route_code"]]];

        routeCodes.forEach((routeCode, index) => {
            colorExpression.push(
                routeCode,
                colors[index % colors.length]
            );
        });

        colorExpression.push("#64748B");

        map.addLayer({
            id: "prt-route-lines",
            type: "line",
            source: "prt-routes",
            paint: {
                "line-color": colorExpression,
                "line-width": 4,
                "line-opacity": 0.9
            }
        });

    });

});

