import pytest
from converter import c_to_f, f_to_c, km_to_miles

# Basic tests
def test_c_to_f():
    assert c_to_f(0) == 32
    assert c_to_f(100) == 212
    assert c_to_f(-40) == -40


def test_f_to_c():
    assert f_to_c(32) == 0
    assert f_to_c(212) == 100
    assert f_to_c(-40) == -40


def test_km_to_miles():
    assert km_to_miles(1) == 0.621371
    assert km_to_miles(10) == 6.21371
    assert km_to_miles(0) == 0


def test_km_to_miles_negative():
    with pytest.raises(ValueError, match="Distance cannot be negative"):
        km_to_miles(-5)


# Parametrized tests
@pytest.mark.parametrize(
    "celsius, expected",
    [
        (0, 32),
        (100, 212),
        (-40, -40),
        (37, 98.6),
    ]
)
def test_c_to_f_param(celsius, expected):
    assert c_to_f(celsius) == pytest.approx(expected, 0.1)


@pytest.mark.parametrize(
    "fahrenheit, expected",
    [
        (32, 0),
        (212, 100),
        (-40, -40),
        (98.6, 37),
    ]
)
def test_f_to_c_param(fahrenheit, expected):
    assert f_to_c(fahrenheit) == pytest.approx(expected, 0.1)


# Fixture
@pytest.fixture
def sample_distances():
    return {
        "km": [0, 1, 5, 10, 100],
        "miles": [0, 0.621371, 3.106855, 6.21371, 62.1371]
    }


def test_km_to_miles_with_fixture(sample_distances):
    for km, expected in zip(sample_distances["km"], sample_distances["miles"]):
        assert km_to_miles(km) == pytest.approx(expected, 0.0001)


# Additional test using fixture
def test_total_distance_in_miles(sample_distances):
    total_km = sum(sample_distances["km"])
    total_miles = sum(sample_distances["miles"])
    assert km_to_miles(total_km) == pytest.approx(total_miles, 0.0001)
