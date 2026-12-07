"""PhysCalc - Electromagnetic Waves Calculators"""

from utilities.constants import SPEED_OF_LIGHT
import math

def wave_speed(frequency, wavelength):
    return frequency*wavelength

def wavelength(frequency):
    if frequency <= 0: raise ValueError("Frequency must be positive.")
    return SPEED_OF_LIGHT/frequency

def frequency(wavelength_value):
    if wavelength_value <= 0: raise ValueError("Wavelength must be positive.")
    return SPEED_OF_LIGHT/wavelength_value

def photon_energy(frequency_value):
    from utilities.constants import PLANCK_CONSTANT
    return PLANCK_CONSTANT*frequency_value

def electric_field_from_magnetic(b):
    return SPEED_OF_LIGHT*b

def magnetic_field_from_electric(e):
    return e/SPEED_OF_LIGHT

def intensity(e):
    from utilities.constants import VACUUM_PERMITTIVITY
    return 0.5*VACUUM_PERMITTIVITY*SPEED_OF_LIGHT*e**2

def get_calculators():
    return [
        {"name":"Wave Speed","formula":"c = fλ","fields":[("frequency","Frequency (Hz)",5e14),("wavelength","Wavelength (m)",6e-7)],"calculate":wave_speed,"unit":"m/s"},
        {"name":"Wavelength","formula":"λ = c/f","fields":[("frequency","Frequency (Hz)",5e14)],"calculate":wavelength,"unit":"m"},
        {"name":"Frequency","formula":"f = c/λ","fields":[("wavelength_value","Wavelength (m)",6e-7)],"calculate":frequency,"unit":"Hz"},
        {"name":"Photon Energy","formula":"E = hf","fields":[("frequency_value","Frequency (Hz)",5e14)],"calculate":photon_energy,"unit":"J"},
        {"name":"Electric Field from Magnetic Field","formula":"E = cB","fields":[("b","Magnetic field (T)",1e-6)],"calculate":electric_field_from_magnetic,"unit":"V/m"},
        {"name":"Magnetic Field from Electric Field","formula":"B = E/c","fields":[("e","Electric field (V/m)",300)],"calculate":magnetic_field_from_electric,"unit":"T"},
        {"name":"Intensity of EM Wave","formula":"I = ½ε₀cE₀²","fields":[("e","Electric field amplitude (V/m)",100)],"calculate":intensity,"unit":"W/m²"},
    ]