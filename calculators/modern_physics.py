"""PhysCalc - Modern Physics Calculators"""

import math
from utilities.constants import (
    PLANCK_CONSTANT, SPEED_OF_LIGHT,ELEMENTARY_CHARGE as ELECTRON_CHARGE,
    ELECTRON_MASS, ELECTRON_VOLT, ATOMIC_MASS_UNIT
)

def photon_energy(f):
    return PLANCK_CONSTANT*f

def frequency_from_energy(energy):
    return energy/PLANCK_CONSTANT

def de_broglie(momentum):
    if momentum == 0: raise ValueError("Momentum cannot be zero.")
    return PLANCK_CONSTANT/abs(momentum)

def de_broglie_velocity(mass, velocity):
    if mass <= 0: raise ValueError("Mass must be positive.")
    if velocity == 0: raise ValueError("Velocity cannot be zero.")
    return PLANCK_CONSTANT/(mass*abs(velocity))

def photoelectric_max_energy(f, threshold_frequency):
    return max(0,PLANCK_CONSTANT*(f-threshold_frequency))

def stopping_potential(kinetic_energy):
    return kinetic_energy/ELECTRON_CHARGE

def work_function(threshold_frequency):
    return PLANCK_CONSTANT*threshold_frequency

def bohr_radius(n, radius=5.29177210903e-11):
    if n < 1: raise ValueError("Principal quantum number must be at least 1.")
    return radius*n**2

def bohr_energy(n):
    if n < 1: raise ValueError("Principal quantum number must be at least 1.")
    return -13.6/n**2

def spectral_frequency(energy_difference_ev):
    return abs(energy_difference_ev)*ELECTRON_VOLT/PLANCK_CONSTANT

def mass_defect(z, n, atomic_mass, hydrogen_mass=1.00782503223, neutron_mass=1.00866491595):
    return z*hydrogen_mass+n*neutron_mass-atomic_mass

def binding_energy(mass_defect_amu):
    return mass_defect_amu*931.49410242

def binding_energy_per_nucleon(binding_energy_mev, a):
    if a <= 0: raise ValueError("Mass number must be positive.")
    return binding_energy_mev/a

def decay_remaining(initial, half_life, time):
    if half_life <= 0: raise ValueError("Half-life must be positive.")
    return initial*0.5**(time/half_life)

def decay_constant(half_life):
    if half_life <= 0: raise ValueError("Half-life must be positive.")
    return math.log(2)/half_life

def mean_life(decay_constant_value):
    if decay_constant_value <= 0: raise ValueError("Decay constant must be positive.")
    return 1/decay_constant_value

def nuclear_radius(a, r0=1.2e-15):
    if a <= 0: raise ValueError("Mass number must be positive.")
    return r0*a**(1/3)

def get_calculators():
    return [
        {"name":"Photon Energy","formula":"E = hf","fields":[("f","Frequency (Hz)",5e14)],"calculate":photon_energy,"unit":"J"},
        {"name":"Frequency from Photon Energy","formula":"f = E/h","fields":[("energy","Energy (J)",3e-19)],"calculate":frequency_from_energy,"unit":"Hz"},
        {"name":"de Broglie Wavelength","formula":"λ = h/p","fields":[("momentum","Momentum (kg m/s)",1e-24)],"calculate":de_broglie,"unit":"m"},
        {"name":"de Broglie Wavelength from Velocity","formula":"λ = h/mv","fields":[("mass","Mass (kg)",9.11e-31),("velocity","Velocity (m/s)",1e6)],"calculate":de_broglie_velocity,"unit":"m"},
        {"name":"Photoelectric Maximum Kinetic Energy","formula":"Kmax = h(f-f₀)","fields":[("f","Incident frequency (Hz)",8e14),("threshold_frequency","Threshold frequency (Hz)",5e14)],"calculate":photoelectric_max_energy,"unit":"J"},
        {"name":"Stopping Potential","formula":"V₀ = Kmax/e","fields":[("kinetic_energy","Maximum kinetic energy (J)",3e-19)],"calculate":stopping_potential,"unit":"V"},
        {"name":"Work Function","formula":"φ = hf₀","fields":[("threshold_frequency","Threshold frequency (Hz)",5e14)],"calculate":work_function,"unit":"J"},
        {"name":"Bohr Orbit Radius","formula":"rₙ = n²a₀","fields":[("n","Principal quantum number",2)],"calculate":bohr_radius,"unit":"m"},
        {"name":"Bohr Energy Level","formula":"Eₙ = -13.6/n²","fields":[("n","Principal quantum number",2)],"calculate":bohr_energy,"unit":"eV"},
        {"name":"Spectral Frequency","formula":"f = |ΔE|/h","fields":[("energy_difference_ev","Energy difference (eV)",10.2)],"calculate":spectral_frequency,"unit":"Hz"},
        {"name":"Nuclear Mass Defect","formula":"Δm = ZmH + Nmn - Matom","fields":[("z","Proton number Z",2),("n","Neutron number N",2),("atomic_mass","Atomic mass (u)",4.002603)],"calculate":mass_defect,"unit":"u"},
        {"name":"Binding Energy","formula":"BE = Δm × 931.494","fields":[("mass_defect_amu","Mass defect (u)",0.03)],"calculate":binding_energy,"unit":"MeV"},
        {"name":"Binding Energy per Nucleon","formula":"BE/A","fields":[("binding_energy_mev","Binding energy (MeV)",28.3),("a","Mass number",4)],"calculate":binding_energy_per_nucleon,"unit":"MeV"},
        {"name":"Radioactive Decay","formula":"N = N₀(½)^(t/T½)","fields":[("initial","Initial quantity",1000),("half_life","Half-life (s)",10),("time","Elapsed time (s)",20)],"calculate":decay_remaining,"unit":"Same as initial quantity"},
        {"name":"Decay Constant","formula":"λ = ln 2/T½","fields":[("half_life","Half-life (s)",10)],"calculate":decay_constant,"unit":"s⁻¹"},
        {"name":"Mean Lifetime","formula":"τ = 1/λ","fields":[("decay_constant_value","Decay constant (s⁻¹)",0.0693)],"calculate":mean_life,"unit":"s"},
        {"name":"Nuclear Radius","formula":"R = R₀A^(1/3)","fields":[("a","Mass number",56)],"calculate":nuclear_radius,"unit":"m"},
    ]