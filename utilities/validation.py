"""
PhysCalc - Input Validation Engine

Centralized validation functions for all Physics calculators.
"""

import math


# ==================================================
# BASIC NUMERICAL VALIDATION
# ==================================================

def is_number(value):
    """Check whether a value can be converted into a finite number."""
    try:
        number = float(value)
        return math.isfinite(number)
    except (TypeError, ValueError, OverflowError):
        return False


def validate_number(value, name="Value"):
    """Convert input into a valid finite float."""
    if not is_number(value):
        raise ValueError(f"{name} must be a valid finite number.")

    return float(value)


def validate_integer(value, name="Value"):
    """Validate an integer input without silently truncating decimals."""
    number = validate_number(value, name)

    if not number.is_integer():
        raise ValueError(f"{name} must be an integer.")

    return int(number)


# ==================================================
# RANGE VALIDATION
# ==================================================

def validate_range(value, minimum=None, maximum=None, name="Value"):
    """Check whether a number lies within the specified range."""
    number = validate_number(value, name)

    if minimum is not None and number < minimum:
        raise ValueError(f"{name} must be at least {minimum}.")

    if maximum is not None and number > maximum:
        raise ValueError(f"{name} must not exceed {maximum}.")

    return number


def validate_positive(value, name="Value"):
    """Require a strictly positive number."""
    number = validate_number(value, name)

    if number <= 0:
        raise ValueError(f"{name} must be greater than zero.")

    return number


def validate_non_negative(value, name="Value"):
    """Require a non-negative number."""
    number = validate_number(value, name)

    if number < 0:
        raise ValueError(f"{name} cannot be negative.")

    return number


# ==================================================
# DIVISION VALIDATION
# ==================================================

def validate_nonzero(value, name="Denominator"):
    """Reject zero when a value is used as a denominator."""
    number = validate_number(value, name)

    if number == 0:
        raise ValueError(f"{name} cannot be zero.")

    return number


def safe_divide(numerator, denominator):
    """Perform division after validating both values."""
    numerator = validate_number(numerator, "Numerator")
    denominator = validate_nonzero(denominator)

    return numerator / denominator


# ==================================================
# ANGLE VALIDATION
# ==================================================

def validate_angle(angle, minimum=None, maximum=None):
    """Validate an angle expressed in degrees."""
    return validate_range(
        angle,
        minimum=minimum,
        maximum=maximum,
        name="Angle"
    )


def degrees_to_radians(angle):
    """Convert degrees into radians."""
    return math.radians(validate_number(angle, "Angle"))


def radians_to_degrees(angle):
    """Convert radians into degrees."""
    return math.degrees(validate_number(angle, "Angle"))


# ==================================================
# PHYSICS-SPECIFIC VALIDATION
# ==================================================

def validate_temperature_kelvin(temperature):
    """Absolute temperature cannot be negative."""
    return validate_non_negative(temperature, "Temperature in Kelvin")


def validate_distance(distance):
    """Distance must be strictly positive."""
    return validate_positive(distance, "Distance")


def validate_mass(mass):
    """Mass must be strictly positive."""
    return validate_positive(mass, "Mass")


def validate_time(time):
    """Time interval must be non-negative."""
    return validate_non_negative(time, "Time")


def validate_resistance(resistance):
    """Resistance must be non-negative."""
    return validate_non_negative(resistance, "Resistance")


def validate_frequency(frequency):
    """Frequency must be non-negative."""
    return validate_non_negative(frequency, "Frequency")


def validate_charge(charge):
    """Electric charge may be positive, negative or zero."""
    return validate_number(charge, "Electric charge")


def validate_current(current):
    """Electric current may be positive, negative or zero."""
    return validate_number(current, "Current")


def validate_voltage(voltage):
    """Voltage may be positive, negative or zero."""
    return validate_number(voltage, "Voltage")


# ==================================================
# ARRAY VALIDATION
# ==================================================

def validate_numeric_list(values, name="Values"):
    """Validate a list containing finite numerical values."""
    if not isinstance(values, (list, tuple)):
        raise ValueError(f"{name} must be a list or tuple.")

    if not values:
        raise ValueError(f"{name} cannot be empty.")

    return [
        validate_number(value, f"{name}[{index}]")
        for index, value in enumerate(values)
    ]


# ==================================================
# GENERAL VALIDATION
# ==================================================

def validate_probability(value, name="Probability"):
    """Validate a probability between zero and one."""
    return validate_range(
        value, 0, 1, name
    )


def validate_efficiency(value, name="Efficiency"):
    """Validate efficiency expressed as a percentage."""
    return validate_range(
        value, 0, 100, name
    )


def validate_choice(value, choices, name="Selection"):
    """Validate that a selection belongs to allowed choices."""
    if value not in choices:
        raise ValueError(
            f"Invalid {name}. Choose one of: {', '.join(map(str, choices))}"
        )

    return value


def validate_required(value, name="Input"):
    """Reject missing or empty inputs."""
    if value is None or (
        isinstance(value, str) and not value.strip()
    ):
        raise ValueError(f"{name} is required.")

    return value


# ==================================================
# ERROR MESSAGE HELPER
# ==================================================

def get_validation_error(function, *args, **kwargs):
    """
    Execute a validation function and return an error message
    instead of raising an exception.
    """
    try:
        return {
            "valid": True,
            "value": function(*args, **kwargs),
            "error": None
        }

    except (ValueError, TypeError, OverflowError) as error:
        return {
            "valid": False,
            "value": None,
            "error": str(error)
        }