import pandas as pd

def load_route_data(file_path):
    df = pd.read_excel(file_path)
    return df

def analyze_routes(df):
    df.sort_values(
        by="RouteScore",
        ascending=False
    )

    total_routes = df['route_code'].nunique()

    total_records = len(df)

    average_score = df['RouteScore'].mean()

    total_miles = df['Miles'].sum()

    num_of_calls = df['Join_Count'].mean()

    route_summary = df.groupby(
        "route_code"

    ).agg(
        route_name=('route_name','first'),
        route_score=('RouteScore','mean'),
        route_miles=('Miles','first'),
        num_of_calls=('Join_Count','mean')
    )