"""
PhysCalc - Unit Conversion Engine

Provides reusable SI unit conversions for Physics calculators.
"""

from utilities.constants import PREFIXES


# ==================================================
# GENERAL CONVERSION ENGINE
# ==================================================

def convert(value, factor):
    """Convert a value using a multiplication factor."""
    return float(value) * float(factor)


def convert_between(value, from_factor, to_factor):
    """Convert between units sharing the same SI base unit."""
    return float(value) * float(from_factor) / float(to_factor)


# ==================================================
# LENGTH CONVERSIONS
# ==================================================

LENGTH_UNITS = {
    "m": 1,
    "km": 1e3,
    "cm": 1e-2,
    "mm": 1e-3,
    "micrometre": 1e-6,
    "nm": 1e-9,
    "angstrom": 1e-10,
}


def convert_length(value, from_unit, to_unit):
    return convert_between(
        value, LENGTH_UNITS[from_unit], LENGTH_UNITS[to_unit]
    )


# ==================================================
# AREA CONVERSIONS
# ==================================================

AREA_UNITS = {
    "m²": 1,
    "cm²": 1e-4,
    "mm²": 1e-6,
    "km²": 1e6,
}


def convert_area(value, from_unit, to_unit):
    return convert_between(
        value, AREA_UNITS[from_unit], AREA_UNITS[to_unit]
    )


# ==================================================
# VOLUME CONVERSIONS
# ==================================================

VOLUME_UNITS = {
    "m³": 1,
    "cm³": 1e-6,
    "mm³": 1e-9,
    "litre": 1e-3,
    "millilitre": 1e-6,
}


def convert_volume(value, from_unit, to_unit):
    return convert_between(
        value, VOLUME_UNITS[from_unit], VOLUME_UNITS[to_unit]
    )


# ==================================================
# MASS CONVERSIONS
# ==================================================

MASS_UNITS = {
    "kg": 1,
    "g": 1e-3,
    "mg": 1e-6,
    "tonne": 1e3,
    "atomic_mass_unit": 1.66053906892e-27,
}


def convert_mass(value, from_unit, to_unit):
    return convert_between(
        value, MASS_UNITS[from_unit], MASS_UNITS[to_unit]
    )


# ==================================================
# TIME CONVERSIONS
# ==================================================

TIME_UNITS = {
    "s": 1,
    "ms": 1e-3,
    "microsecond": 1e-6,
    "ns": 1e-9,
    "minute": 60,
    "hour": 3600,
}


def convert_time(value, from_unit, to_unit):
    return convert_between(
        value, TIME_UNITS[from_unit], TIME_UNITS[to_unit]
    )


# ==================================================
# CHARGE CONVERSIONS
# ==================================================

CHARGE_UNITS = {
    "C": 1,
    "mC": 1e-3,
    "microC": 1e-6,
    "nC": 1e-9,
    "pC": 1e-12,
}


def convert_charge(value, from_unit, to_unit):
    return convert_between(
        value, CHARGE_UNITS[from_unit], CHARGE_UNITS[to_unit]
    )


# ==================================================
# CURRENT CONVERSIONS
# ==================================================

CURRENT_UNITS = {
    "A": 1,
    "mA": 1e-3,
    "microA": 1e-6,
    "nA": 1e-9,
}


def convert_current(value, from_unit, to_unit):
    return convert_between(
        value, CURRENT_UNITS[from_unit], CURRENT_UNITS[to_unit]
    )


# ==================================================
# VOLTAGE CONVERSIONS
# ==================================================

VOLTAGE_UNITS = {
    "V": 1,
    "mV": 1e-3,
    "microV": 1e-6,
    "kV": 1e3,
    "MV": 1e6,
}


def convert_voltage(value, from_unit, to_unit):
    return convert_between(
        value, VOLTAGE_UNITS[from_unit], VOLTAGE_UNITS[to_unit]
    )


# ==================================================
# RESISTANCE CONVERSIONS
# ==================================================

RESISTANCE_UNITS = {
    "ohm": 1,
    "kohm": 1e3,
    "Mohm": 1e6,
    "mohm": 1e-3,
}


def convert_resistance(value, from_unit, to_unit):
    return convert_between(
        value, RESISTANCE_UNITS[from_unit], RESISTANCE_UNITS[to_unit]
    )


# ==================================================
# CAPACITANCE CONVERSIONS
# ==================================================

CAPACITANCE_UNITS = {
    "F": 1,
    "mF": 1e-3,
    "microF": 1e-6,
    "nF": 1e-9,
    "pF": 1e-12,
}


def convert_capacitance(value, from_unit, to_unit):
    return convert_between(
        value, CAPACITANCE_UNITS[from_unit], CAPACITANCE_UNITS[to_unit]
    )


# ==================================================
# FREQUENCY CONVERSIONS
# ==================================================

FREQUENCY_UNITS = {
    "Hz": 1,
    "kHz": 1e3,
    "MHz": 1e6,
    "GHz": 1e9,
}


def convert_frequency(value, from_unit, to_unit):
    return convert_between(
        value, FREQUENCY_UNITS[from_unit], FREQUENCY_UNITS[to_unit]
    )


# ==================================================
# ENERGY CONVERSIONS
# ==================================================

ENERGY_UNITS = {
    "J": 1,
    "mJ": 1e-3,
    "kJ": 1e3,
    "eV": 1.602176634e-19,
    "keV": 1.602176634e-16,
    "MeV": 1.602176634e-13,
    "GeV": 1.602176634e-10,
}


def convert_energy(value, from_unit, to_unit):
    return convert_between(
        value, ENERGY_UNITS[from_unit], ENERGY_UNITS[to_unit]
    )


# ==================================================
# POWER CONVERSIONS
# ==================================================

POWER_UNITS = {
    "W": 1,
    "mW": 1e-3,
    "kW": 1e3,
    "MW": 1e6,
}


def convert_power(value, from_unit, to_unit):
    return convert_between(
        value, POWER_UNITS[from_unit], POWER_UNITS[to_unit]
    )


# ==================================================
# MAGNETIC FIELD CONVERSIONS
# ==================================================

MAGNETIC_FIELD_UNITS = {
    "T": 1,
    "mT": 1e-3,
    "microT": 1e-6,
    "G": 1e-4,
}


def convert_magnetic_field(value, from_unit, to_unit):
    return convert_between(
        value,
        MAGNETIC_FIELD_UNITS[from_unit],
        MAGNETIC_FIELD_UNITS[to_unit],
    )


# ==================================================
# TEMPERATURE CONVERSIONS
# ==================================================

def celsius_to_kelvin(celsius):
    return float(celsius) + 273.15


def kelvin_to_celsius(kelvin):
    return float(kelvin) - 273.15


def celsius_to_fahrenheit(celsius):
    return (float(celsius) * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (float(fahrenheit) - 32) * 5 / 9


# ==================================================
# PREFIX CONVERSION
# ==================================================

def apply_prefix(value, prefix):
    """Apply a standard SI prefix to a numerical value."""
    if prefix not in PREFIXES:
        raise ValueError(f"Unknown SI prefix: {prefix}")

    return float(value) * PREFIXES[prefix]


# ==================================================
# UNIVERSAL UNIT CONVERSION
# ==================================================

UNIT_GROUPS = {
    "Length": LENGTH_UNITS,
    "Area": AREA_UNITS,
    "Volume": VOLUME_UNITS,
    "Mass": MASS_UNITS,
    "Time": TIME_UNITS,
    "Charge": CHARGE_UNITS,
    "Current": CURRENT_UNITS,
    "Voltage": VOLTAGE_UNITS,
    "Resistance": RESISTANCE_UNITS,
    "Capacitance": CAPACITANCE_UNITS,
    "Frequency": FREQUENCY_UNITS,
    "Energy": ENERGY_UNITS,
    "Power": POWER_UNITS,
    "Magnetic Field": MAGNETIC_FIELD_UNITS,
}


def universal_convert(value, category, from_unit, to_unit):
    """
    Convert a value between units in the same category.

    Example:
        universal_convert(5, "Length", "km", "m")
    """
    if category not in UNIT_GROUPS:
        raise ValueError(f"Unknown category: {category}")

    units = UNIT_GROUPS[category]

    if from_unit not in units or to_unit not in units:
        raise ValueError("Invalid unit selected.")

    return convert_between(
        value, units[from_unit], units[to_unit]
    )