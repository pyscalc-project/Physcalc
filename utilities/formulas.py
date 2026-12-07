"""
PhysCalc - Formula Library and Calculation Helpers

Provides a centralized registry of Physics formulas,
formula metadata, and reusable mathematical operations.

No arbitrary expression evaluation is used.
"""

import math
from copy import deepcopy


# ==================================================
# FORMULA REGISTRY
# ==================================================

FORMULA_REGISTRY = {}


def register_formula(
    formula_id,
    name,
    expression,
    quantity,
    unit,
    chapter,
    description="",
    category="General"
):
    """Register a formula in the central formula library."""

    if not formula_id or not isinstance(formula_id, str):
        raise ValueError("Formula ID must be a non-empty string.")

    FORMULA_REGISTRY[formula_id] = {
        "id": formula_id,
        "name": name,
        "expression": expression,
        "quantity": quantity,
        "unit": unit,
        "chapter": chapter,
        "description": description,
        "category": category,
    }

    return FORMULA_REGISTRY[formula_id]


def get_formula(formula_id):
    """Retrieve a formula by its unique ID."""
    formula = FORMULA_REGISTRY.get(formula_id)

    if formula is None:
        raise KeyError(f"Formula not found: {formula_id}")

    return deepcopy(formula)


def list_formulas(chapter=None, category=None):
    """List formulas, optionally filtered by chapter or category."""

    results = []

    for formula in FORMULA_REGISTRY.values():

        if chapter and formula["chapter"] != chapter:
            continue

        if category and formula["category"] != category:
            continue

        results.append(deepcopy(formula))

    return results


def search_formulas(query):
    """Search formulas by name, expression, chapter or description."""

    query = str(query).strip().lower()

    if not query:
        return []

    results = []

    for formula in FORMULA_REGISTRY.values():

        searchable_text = " ".join([
            formula["id"],
            formula["name"],
            formula["expression"],
            formula["quantity"],
            formula["chapter"],
            formula["description"],
            formula["category"],
        ]).lower()

        if query in searchable_text:
            results.append(deepcopy(formula))

    return results


# ==================================================
# GENERAL MATHEMATICAL HELPERS
# ==================================================

def power(base, exponent):
    """Calculate a mathematical power."""
    result = float(base) ** float(exponent)

    if isinstance(result, complex):
        raise ValueError("Result is complex; real-valued result expected.")

    if not math.isfinite(result):
        raise ValueError("Power calculation produced a non-finite result.")

    return result


def square_root(value):
    """Calculate the square root of a non-negative value."""
    value = float(value)

    if not math.isfinite(value) or value < 0:
        raise ValueError("Square root requires a finite non-negative value.")

    return math.sqrt(value)


def reciprocal(value):
    """Calculate the reciprocal of a non-zero value."""
    value = float(value)

    if not math.isfinite(value) or value == 0:
        raise ValueError("Reciprocal requires a finite non-zero value.")

    return 1 / value


def percentage(part, whole):
    """Calculate percentage."""
    whole = float(whole)

    if not math.isfinite(whole) or whole == 0:
        raise ValueError("Whole must be finite and non-zero.")

    return (float(part) / whole) * 100


def scientific_notation(value, significant_digits=6):
    """Format a number in scientific notation."""

    if significant_digits < 1:
        raise ValueError("Significant digits must be at least 1.")

    value = float(value)

    if not math.isfinite(value):
        raise ValueError("Value must be finite.")

    return f"{value:.{significant_digits - 1}e}"


# ==================================================
# COMMON PHYSICS CALCULATIONS
# ==================================================

def calculate_kinetic_energy(mass, velocity):
    """Kinetic energy = 1/2 mv²."""
    return 0.5 * float(mass) * float(velocity) ** 2


def calculate_potential_energy(mass, gravity, height):
    """Gravitational potential energy = mgh."""
    return float(mass) * float(gravity) * float(height)


def calculate_work(force, displacement, angle_degrees=0):
    """Work = F s cos(theta)."""
    angle = math.radians(float(angle_degrees))

    return (
        float(force)
        * float(displacement)
        * math.cos(angle)
    )


def calculate_power(work, time):
    """Average power = work/time."""
    time = float(time)

    if time == 0:
        raise ValueError("Time cannot be zero.")

    return float(work) / time


def calculate_momentum(mass, velocity):
    """Linear momentum = mv."""
    return float(mass) * float(velocity)


def calculate_density(mass, volume):
    """Density = mass/volume."""
    volume = float(volume)

    if volume <= 0:
        raise ValueError("Volume must be positive.")

    return float(mass) / volume


def calculate_wave_speed(frequency, wavelength):
    """Wave speed = frequency × wavelength."""
    return float(frequency) * float(wavelength)


def calculate_angular_frequency(frequency):
    """Angular frequency = 2πf."""
    return 2 * math.pi * float(frequency)


def calculate_rms(peak_value):
    """RMS value for a sinusoidal alternating quantity."""
    return float(peak_value) / math.sqrt(2)


def calculate_peak_from_rms(rms_value):
    """Peak value for a sinusoidal alternating quantity."""
    return float(rms_value) * math.sqrt(2)


# ==================================================
# ELECTROSTATICS FORMULA HELPERS
# ==================================================

def coulomb_force(k, q1, q2, distance):
    """Magnitude of Coulomb force."""
    distance = float(distance)

    if distance <= 0:
        raise ValueError("Distance must be positive.")

    return abs(
        float(k) * float(q1) * float(q2) / distance**2
    )


def electric_field(force, charge):
    """Electric field = force/charge."""
    charge = float(charge)

    if charge == 0:
        raise ValueError("Charge cannot be zero.")

    return float(force) / charge


def electric_potential(energy, charge):
    """Electric potential = potential energy/charge."""
    charge = float(charge)

    if charge == 0:
        raise ValueError("Charge cannot be zero.")

    return float(energy) / charge


def capacitance(charge, voltage):
    """Capacitance = charge/voltage."""
    voltage = float(voltage)

    if voltage == 0:
        raise ValueError("Voltage cannot be zero.")

    return float(charge) / voltage


# ==================================================
# CURRENT ELECTRICITY FORMULA HELPERS
# ==================================================

def ohms_law_voltage(current, resistance):
    """Voltage = current × resistance."""
    return float(current) * float(resistance)


def ohms_law_current(voltage, resistance):
    """Current = voltage/resistance."""
    resistance = float(resistance)

    if resistance == 0:
        raise ValueError("Resistance cannot be zero.")

    return float(voltage) / resistance


def ohms_law_resistance(voltage, current):
    """Resistance = voltage/current."""
    current = float(current)

    if current == 0:
        raise ValueError("Current cannot be zero.")

    return float(voltage) / current


def electrical_power(voltage, current):
    """Electrical power = VI."""
    return float(voltage) * float(current)


def electrical_energy(power_value, time):
    """Electrical energy = power × time."""
    return float(power_value) * float(time)


# ==================================================
# OPTICS FORMULA HELPERS
# ==================================================

def lens_power(focal_length):
    """Lens power = 1/f (f in metres)."""
    focal_length = float(focal_length)

    if focal_length == 0:
        raise ValueError("Focal length cannot be zero.")

    return 1 / focal_length


def magnification(image_height, object_height):
    """Linear magnification = image height/object height."""
    object_height = float(object_height)

    if object_height == 0:
        raise ValueError("Object height cannot be zero.")

    return float(image_height) / object_height


def refractive_index(speed_in_vacuum, speed_in_medium):
    """Absolute refractive index = c/v."""
    speed_in_medium = float(speed_in_medium)

    if speed_in_medium <= 0:
        raise ValueError("Speed in medium must be positive.")

    return float(speed_in_vacuum) / speed_in_medium


# ==================================================
# MODERN PHYSICS FORMULA HELPERS
# ==================================================

def photon_energy(planck_constant, frequency):
    """Photon energy = hf."""
    return float(planck_constant) * float(frequency)


def de_broglie_wavelength(planck_constant, momentum):
    """de Broglie wavelength = h/p."""
    momentum = float(momentum)

    if momentum == 0:
        raise ValueError("Momentum cannot be zero.")

    return float(planck_constant) / momentum


def mass_energy(mass, speed_of_light):
    """Mass-energy equivalence = mc²."""
    return float(mass) * float(speed_of_light) ** 2


# ==================================================
# DEFAULT FORMULA METADATA
# ==================================================

DEFAULT_FORMULAS = [
    (
        "electrostatics.coulomb_law",
        "Coulomb's Law",
        "F = k|q₁q₂|/r²",
        "Electrostatic force",
        "N",
        "Electric Charges and Fields",
        "Magnitude of force between two point charges.",
        "Electrostatics",
    ),
    (
        "electrostatics.electric_field",
        "Electric Field",
        "E = F/q",
        "Electric field",
        "N/C",
        "Electric Charges and Fields",
        "Force per unit test charge.",
        "Electrostatics",
    ),
    (
        "electrostatics.electric_potential",
        "Electric Potential",
        "V = U/q",
        "Electric potential",
        "V",
        "Electrostatic Potential and Capacitance",
        "Potential energy per unit charge.",
        "Electrostatics",
    ),
    (
        "electrostatics.capacitance",
        "Capacitance",
        "C = Q/V",
        "Capacitance",
        "F",
        "Electrostatic Potential and Capacitance",
        "Charge stored per unit potential difference.",
        "Electrostatics",
    ),
    (
        "current_electricity.ohms_law",
        "Ohm's Law",
        "V = IR",
        "Voltage",
        "V",
        "Current Electricity",
        "Relationship between voltage, current and resistance.",
        "Current Electricity",
    ),
    (
        "current_electricity.power",
        "Electrical Power",
        "P = VI",
        "Electrical power",
        "W",
        "Current Electricity",
        "Rate of electrical energy transfer.",
        "Current Electricity",
    ),
    (
        "magnetism.lorentz_force",
        "Magnetic Lorentz Force",
        "F = |q|vB sinθ",
        "Magnetic force",
        "N",
        "Moving Charges and Magnetism",
        "Magnetic force on a moving charge.",
        "Magnetism",
    ),
    (
        "induction.faraday_law",
        "Faraday's Law",
        "ε = -N(dΦ/dt)",
        "Induced EMF",
        "V",
        "Electromagnetic Induction",
        "Induced EMF due to changing magnetic flux.",
        "Electromagnetic Induction",
    ),
    (
        "ac.impedance",
        "Series LCR Impedance",
        "Z = √(R² + (XL - XC)²)",
        "Impedance",
        "Ω",
        "Alternating Current",
        "Impedance of a series LCR circuit.",
        "Alternating Current",
    ),
    (
        "waves.wave_speed",
        "Wave Speed",
        "v = fλ",
        "Wave speed",
        "m/s",
        "Electromagnetic Waves",
        "Relationship between frequency and wavelength.",
        "Electromagnetic Waves",
    ),
    (
        "optics.lens_power",
        "Power of Lens",
        "P = 1/f",
        "Lens power",
        "D",
        "Ray Optics",
        "Reciprocal of focal length in metres.",
        "Optics",
    ),
    (
        "modern.photon_energy",
        "Photon Energy",
        "E = hf",
        "Photon energy",
        "J",
        "Dual Nature of Radiation and Matter",
        "Energy of a photon.",
        "Modern Physics",
    ),
    (
        "modern.de_broglie",
        "de Broglie Wavelength",
        "λ = h/p",
        "Matter wavelength",
        "m",
        "Dual Nature of Radiation and Matter",
        "Wavelength associated with a moving particle.",
        "Modern Physics",
    ),
    (
        "semiconductor.diode",
        "Diode Current",
        "I = I₀(e^(V/ηVT) - 1)",
        "Diode current",
        "A",
        "Semiconductor Electronics",
        "Idealized Shockley diode equation.",
        "Semiconductors",
    ),
]


def load_default_formulas():
    """Load default formula metadata without duplicating entries."""

    for formula_data in DEFAULT_FORMULAS:
        register_formula(*formula_data)

    return len(DEFAULT_FORMULAS)


# Load the formula metadata when the module is imported.
load_default_formulas()