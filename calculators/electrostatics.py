"""PhysCalc - Electrostatics Calculators"""

import math
from utilities.constants import COULOMB_CONSTANT, VACUUM_PERMITTIVITY

def calculate_force(q1, q2, r):
    if r <= 0:
        raise ValueError("Distance must be positive.")
    return COULOMB_CONSTANT * abs(q1 * q2) / r**2

def calculate_field(q, r):
    if r <= 0:
        raise ValueError("Distance must be positive.")
    return COULOMB_CONSTANT * abs(q) / r**2

def calculate_flux(E, A, angle):
    return E * A * math.cos(math.radians(angle))

def calculate_dipole_moment(q, separation):
    return q * separation

def calculate_dipole_torque(p, E, angle):
    return p * E * math.sin(math.radians(angle))

def calculate_potential(q, r):
    if r <= 0:
        raise ValueError("Distance must be positive.")
    return COULOMB_CONSTANT * q / r

def calculate_potential_energy(q1, q2, r):
    if r <= 0:
        raise ValueError("Distance must be positive.")
    return COULOMB_CONSTANT * q1 * q2 / r

def calculate_capacitance(q, v):
    if v == 0:
        raise ValueError("Voltage cannot be zero.")
    return q / v

def calculate_parallel_capacitance(*capacitors):
    return sum(capacitors)

def calculate_series_capacitance(*capacitors):
    if not capacitors or any(c <= 0 for c in capacitors):
        raise ValueError("All capacitances must be positive.")
    return 1 / sum(1 / c for c in capacitors)

def calculate_plate_capacitance(A, d, dielectric=1):
    if A <= 0 or d <= 0 or dielectric <= 0:
        raise ValueError("Area, separation and dielectric constant must be positive.")
    return dielectric * VACUUM_PERMITTIVITY * A / d

def calculate_energy(capacitance, voltage):
    return 0.5 * capacitance * voltage**2

def calculate_electric_field_potential(v, d):
    if d == 0:
        raise ValueError("Distance cannot be zero.")
    return v / d

def calculate_gauss_field(q, area):
    if area <= 0:
        raise ValueError("Area must be positive.")
    return q / (VACUUM_PERMITTIVITY * area)


def get_calculators():
    return [
        {"name":"Coulomb's Law","description":"Force between two point charges","formula":"F = k|q₁q₂|/r²","fields":[("q1","Charge 1 (C)",1e-6),("q2","Charge 2 (C)",2e-6),("r","Distance (m)",0.1)],"calculate":lambda q1,q2,r:calculate_force(q1,q2,r),"unit":"N"},
        {"name":"Electric Field","description":"Field due to a point charge","formula":"E = k|q|/r²","fields":[("q","Charge (C)",1e-6),("r","Distance (m)",0.1)],"calculate":calculate_field,"unit":"N/C"},
        {"name":"Electric Flux","description":"Flux through a flat surface","formula":"Φ = EA cos θ","fields":[("E","Electric field (N/C)",100),("A","Area (m²)",0.5),("angle","Angle (degrees)",30)],"calculate":calculate_flux,"unit":"N m²/C"},
        {"name":"Electric Dipole Moment","formula":"p = qd","fields":[("q","Charge (C)",1e-6),("separation","Separation (m)",0.02)],"calculate":calculate_dipole_moment,"unit":"C m"},
        {"name":"Dipole Torque","formula":"τ = pE sin θ","fields":[("p","Dipole moment (C m)",1e-6),("E","Field (N/C)",100),("angle","Angle (degrees)",30)],"calculate":calculate_dipole_torque,"unit":"N m"},
        {"name":"Electric Potential","formula":"V = kq/r","fields":[("q","Charge (C)",1e-6),("r","Distance (m)",0.1)],"calculate":calculate_potential,"unit":"V"},
        {"name":"Potential Energy","formula":"U = kq₁q₂/r","fields":[("q1","Charge 1 (C)",1e-6),("q2","Charge 2 (C)",2e-6),("r","Distance (m)",0.1)],"calculate":calculate_potential_energy,"unit":"J"},
        {"name":"Capacitance","formula":"C = Q/V","fields":[("q","Charge (C)",1e-6),("v","Voltage (V)",10)],"calculate":calculate_capacitance,"unit":"F"},
        {"name":"Parallel Capacitors","formula":"C = C₁ + C₂ + C₃","fields":[("c1","C1 (F)",1e-6),("c2","C2 (F)",2e-6),("c3","C3 (F)",3e-6)],"calculate":lambda c1,c2,c3:calculate_parallel_capacitance(c1,c2,c3),"unit":"F"},
        {"name":"Series Capacitors","formula":"1/C = 1/C₁ + 1/C₂ + 1/C₃","fields":[("c1","C1 (F)",1e-6),("c2","C2 (F)",2e-6),("c3","C3 (F)",3e-6)],"calculate":lambda c1,c2,c3:calculate_series_capacitance(c1,c2,c3),"unit":"F"},
        {"name":"Parallel Plate Capacitor","formula":"C = ε₀εᵣA/d","fields":[("A","Area (m²)",0.01),("d","Separation (m)",0.001),("dielectric","Relative permittivity",2)],"calculate":calculate_plate_capacitance,"unit":"F"},
        {"name":"Capacitor Energy","formula":"U = ½CV²","fields":[("capacitance","Capacitance (F)",1e-6),("voltage","Voltage (V)",10)],"calculate":calculate_energy,"unit":"J"},
        {"name":"Uniform Electric Field","formula":"E = V/d","fields":[("v","Potential difference (V)",100),("d","Distance (m)",0.1)],"calculate":calculate_electric_field_potential,"unit":"V/m"},
        {"name":"Gauss's Law (Symmetric Surface)","formula":"E = Q/(ε₀A)","fields":[("q","Enclosed charge (C)",1e-6),("area","Surface area (m²)",0.1)],"calculate":calculate_gauss_field,"unit":"N/C"},
    ]