from engine.calculator import calculate_deficit


# Test 1: Nitrogen deficit
def test_nitrogen_deficit():
    result = calculate_deficit(230, 50)
    assert result == 180


# Test 2: Phosphorus deficit
def test_phosphorus_deficit():
    result = calculate_deficit(60, 20)
    assert result == 40


# Test 3: Potassium deficit
def test_potassium_deficit():
    result = calculate_deficit(80, 30)
    assert result == 50


# Test 4: Nutrient availability exceeds requirement
def test_no_deficit():
    result = calculate_deficit(100, 120)
    assert result == 0


# Test 5: Equal nutrient requirement and availability
def test_equal_values():
    result = calculate_deficit(100, 100)
    assert result == 0


# Test 6: Zero availability
def test_zero_availability():
    result = calculate_deficit(100, 0)
    assert result == 100