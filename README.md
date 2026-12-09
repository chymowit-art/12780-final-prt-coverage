# PRT Route Coverage Analysis

A dashboard for analyzing how successful Pittsburgh Regional Transit (PRT) bus routes are at monitoring roadway conditions and capturing 311 calls. Each bus route is measured against a model that accounts for the mileage of the route, the average roadway demand of the roads it covers, and how unique the route is compared to other bus routes to expand sensor monitoring services.

Theoretically, if the city of Pittsburgh is interested in equipping a selection of buses with passive mobile sensing units to track road defections before 311 calls, this database can assist in this task. Proactive sensing has a variety of societal and economic benefits including reducing damage, ware and tare of roads, and preventing roadway issues before they become major enough to justify a 311 call.

This dashboard allows users to see how buses compare in an organized table and geographic map format. There are additional functions to add and delete bus routes depending on the users interest.

## Getting Started

### 1. Download the Project
- Open the GitHub repository.
- Fork the GitHUb repository to your local account.
- Open GitHub desktop and clone the repository to your local computer.

- Alternatively, write the following code into your terminal.

```bash
git clone https://github.com/chymowit-art/12780-final-prt-coverage
```

### 2. Run with Docker
- Install and open [Docker Desktop](https://www.docker.com/products/docker-desktop/).
- Open the project folder.
- Open a terminal in the project directory.
- Build and run the Docker container:

```bash
docker build -t 12780-final-prt-coverage .
docker run -p 12780-final-prt-coverage
```

- Open your browser and navigate to:

```text
http://localhost:8000
```

## Project Data

The project includes two primary data files located in the `data` folder:

| File | Description |
|---|---|
| `prt_route_data.xlsx` | Route-level data, including 311 calls, route codes, bus direction, mileage, and route model scores. |
| `prt_routes.geojson` | Geographic route data used to display PRT routes on the interactive map based on ArcGIS export. |

### Entity Relationship Diagram (ERD)

The ERD diagram is also located in the `data` folder titled `final_project.drawio.png`.

## Project Features

- Interactive map displaying PRT routes.
- Excel data upload and export.
- Add and delete route records.
- Route-level 311 call coverage, mileage, and route-scoring mileage analysis.
- Large scale statistics of the PRT system including total routes, 311 calls, mileage, and average route score. 

## Technologies

- Python
- Django
- Pandas
- Excel / OpenPyXL
- MapLibre GL JS (Folium was not allowed at this scale)
- Chart.js
- Docker

## Notes

- The Excel and GeoJSON files are separate data sources.
- Changes to Excel route records do not automatically update geographic features in the GeoJSON file.
- `route_id` uniquely identifies each spreadsheet record.
- The use of LLMs were only utilized to assist in concepts not covered in class. Examples include exploring more complex html formatting, MapLibre GL JS integration, and readme formatting tips.
