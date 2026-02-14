def c_to_f(celsius):
    """Convert temperature from Celsius to Fahrenheit."""
    return celsius * 9/5 + 32


def f_to_c(fahrenheit):
    """Convert temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5/9


def km_to_miles(km):
    """Convert kilometers to miles."""
    if km < 0:
        raise ValueError("Distance cannot be negative")
    return km * 0.621371
