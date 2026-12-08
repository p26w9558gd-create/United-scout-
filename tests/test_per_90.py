import pytest

from src.data_cleaning import calculate_per_90

# Test normal calculation
def test_normal_calculation():
    assert calculate_per_90(10,1800) == 0.5

# Test a player who played exactly 90 minutes
def test_ninety_minutes():
    assert calculate_per_90(3,90) == 3

# Testing calculations with decimal result
def test_decimal_result():
    assert calculate_per_90(8,1350) == pytest.approx(0.5333333333)

# Test a player with 0 goals
def test_zero_statistic():
    assert calculate_per_90(0,1800) == 0

# Test zero played minutes
def test_zero_minutes():
    assert calculate_per_90(10,0) is None

# Test Negative played minutes
def test_negative_minutes():
    assert calculate_per_90(10,-90) is None

# Test missing stats
def test_missing_statistic():
    assert calculate_per_90(None, 1800) is None


# Test missing minutes
def test_missing_minutes():
    assert calculate_per_90(10, None) is None

# Test a missing numeric value from the dataset
def test_nan_statistic():
    assert calculate_per_90(float("nan"), 1800) is None

