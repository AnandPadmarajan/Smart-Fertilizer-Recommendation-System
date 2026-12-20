import pytest
import pandas as pd

from engine.optimizer import optimize_fertilizers


# Create fertilizer data for testing
@pytest.fixture
def fertilizer_data():

    return pd.DataFrame([
        {
            "fertilizer_name": "urea",
            "N_percent": 46,
            "P_percent": 0,
            "K_percent": 0
        },
        {
            "fertilizer_name": "dap",
            "N_percent": 18,
            "P_percent": 46,
            "K_percent": 0
        },
        {
            "fertilizer_name": "mop",
            "N_percent": 0,
            "P_percent": 0,
            "K_percent": 60
        }
    ])


# TEST 1: DAP calculation
def test_dap_calculation(fertilizer_data):

    result = optimize_fertilizers(
        180, 58, 75, fertilizer_data
    )

    assert result["DAP_kg"] == pytest.approx(
        126.09, abs=0.01
    )


# TEST 2: Urea calculation
def test_urea_calculation(fertilizer_data):

    result = optimize_fertilizers(
        180, 58, 75, fertilizer_data
    )

    assert result["Urea_kg"] == pytest.approx(
        341.96, abs=0.02
    )


# TEST 3: MOP calculation
def test_mop_calculation(fertilizer_data):

    result = optimize_fertilizers(
        180, 58, 75, fertilizer_data
    )

    assert result["MOP_kg"] == pytest.approx(125.0)


# TEST 4: No nutrient deficits
def test_zero_deficits(fertilizer_data):

    result = optimize_fertilizers(
        0, 0, 0, fertilizer_data
    )

    assert result["DAP_kg"] == 0
    assert result["Urea_kg"] == 0
    assert result["MOP_kg"] == 0


# TEST 5: Nitrogen only
def test_nitrogen_only(fertilizer_data):

    result = optimize_fertilizers(
        46, 0, 0, fertilizer_data
    )

    assert result["Urea_kg"] == pytest.approx(100.0)
    assert result["DAP_kg"] == 0
    assert result["MOP_kg"] == 0


# TEST 6: Potassium only
def test_potassium_only(fertilizer_data):

    result = optimize_fertilizers(
        0, 0, 60, fertilizer_data
    )

    assert result["MOP_kg"] == pytest.approx(100.0)
    assert result["DAP_kg"] == 0
    assert result["Urea_kg"] == 0
