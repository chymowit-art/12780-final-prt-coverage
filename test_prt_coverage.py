import pandas as pd
import pytest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

STARTING_FILE = DATA_DIR / "prt_route_data.xlsx"

@pytest.fixture
def starting_data():
    return pd.read_excel(STARTING_FILE)


def test_highest_route_score(starting_data):
    expected_route = (
        starting_data.loc[
            starting_data["RouteScore"].idxmax(),
            "route_code"
        ])
    assert expected_route == '54'

def test_route_numbers_length(starting_data):
    expected_count = starting_data['route_code'].nunique()
    assert expected_count == 97

def test_total_system_mileage(starting_data):
    expected_mileage = starting_data["Miles"].sum()
    assert expected_mileage == pytest.approx(1120.4, rel=1e-2)