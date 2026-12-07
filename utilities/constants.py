"""
PhysCalc - Fundamental Physical Constants

All constants are expressed in SI units unless otherwise specified.
"""

# --------------------------------------------------
# UNIVERSAL CONSTANTS
# --------------------------------------------------

SPEED_OF_LIGHT = 299792458                  # m/s
PLANCK_CONSTANT = 6.62607015e-34             # J s
REDUCED_PLANCK_CONSTANT = 1.054571817e-34    # J s
GRAVITATIONAL_CONSTANT = 6.67430e-11         # N m²/kg²
BOLTZMANN_CONSTANT = 1.380649e-23            # J/K
AVOGADRO_CONSTANT = 6.02214076e23            # mol⁻¹
GAS_CONSTANT = 8.314462618                   # J/(mol K)

# --------------------------------------------------
# ELECTROMAGNETIC CONSTANTS
# --------------------------------------------------

ELEMENTARY_CHARGE = 1.602176634e-19           # C
VACUUM_PERMITTIVITY = 8.8541878188e-12       # F/m
VACUUM_PERMEABILITY = 1.25663706127e-6       # H/m
COULOMB_CONSTANT = 8.9875517923e9            # N m²/C²

# --------------------------------------------------
# PARTICLE MASSES
# --------------------------------------------------

ELECTRON_MASS = 9.1093837139e-31              # kg
PROTON_MASS = 1.67262192595e-27               # kg
NEUTRON_MASS = 1.67492750056e-27              # kg
ATOMIC_MASS_UNIT = 1.66053906892e-27          # kg

# --------------------------------------------------
# ATOMIC AND NUCLEAR CONSTANTS
# --------------------------------------------------

ELECTRON_REST_ENERGY_EV = 510998.95           # eV
PROTON_REST_ENERGY_EV = 938272088.16          # eV
NEUTRON_REST_ENERGY_EV = 939565420.52         # eV

ELECTRON_VOLT = 1.602176634e-19               # J
MEV_TO_JOULE = 1.602176634e-13                # J
JOULE_TO_MEV = 1 / MEV_TO_JOULE

# --------------------------------------------------
# OPTICS AND WAVE CONSTANTS
# --------------------------------------------------

REFRACTIVE_INDEX_VACUUM = 1.0
REFRACTIVE_INDEX_AIR = 1.000293

# --------------------------------------------------
# MECHANICAL CONSTANTS
# --------------------------------------------------

STANDARD_GRAVITY = 9.80665                    # m/s²

# --------------------------------------------------
# MATHEMATICAL CONSTANTS
# --------------------------------------------------

PI = 3.141592653589793
TWO_PI = 2 * PI

# --------------------------------------------------
# TEMPERATURE
# --------------------------------------------------

ABSOLUTE_ZERO_CELSIUS = -273.15

# --------------------------------------------------
# CONVENIENT PREFIXES
# --------------------------------------------------

PREFIXES = {
    "pico": 1e-12,
    "nano": 1e-9,
    "micro": 1e-6,
    "milli": 1e-3,
    "centi": 1e-2,
    "kilo": 1e3,
    "mega": 1e6,
    "giga": 1e9,
    "tera": 1e12,
}

# --------------------------------------------------
# CONSTANTS DICTIONARY
# --------------------------------------------------

PHYSICAL_CONSTANTS = {
    "Speed of light": SPEED_OF_LIGHT,
    "Planck constant": PLANCK_CONSTANT,
    "Reduced Planck constant": REDUCED_PLANCK_CONSTANT,
    "Gravitational constant": GRAVITATIONAL_CONSTANT,
    "Boltzmann constant": BOLTZMANN_CONSTANT,
    "Avogadro constant": AVOGADRO_CONSTANT,
    "Gas constant": GAS_CONSTANT,
    "Elementary charge": ELEMENTARY_CHARGE,
    "Vacuum permittivity": VACUUM_PERMITTIVITY,
    "Vacuum permeability": VACUUM_PERMEABILITY,
    "Coulomb constant": COULOMB_CONSTANT,
    "Electron mass": ELECTRON_MASS,
    "Proton mass": PROTON_MASS,
    "Neutron mass": NEUTRON_MASS,
    "Atomic mass unit": ATOMIC_MASS_UNIT,
    "Standard gravity": STANDARD_GRAVITY,
    "Electron volt": ELECTRON_VOLT,
}