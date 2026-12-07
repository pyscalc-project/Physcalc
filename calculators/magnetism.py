"""PhysCalc - Magnetism Calculators"""

import math
MU0 = 4 * math.pi * 1e-7

def lorentz_force(q, v, b, angle):
    return abs(q*v*b*math.sin(math.radians(angle)))

def magnetic_radius(m, v, q, b):
    if q == 0 or b == 0: raise ValueError("Charge and field cannot be zero.")
    return m*v/(abs(q)*b)

def cyclotron_frequency(q, b, m):
    if m <= 0: raise ValueError("Mass must be positive.")
    return abs(q)*b/(2*math.pi*m)

def wire_force(i, length, b, angle):
    return i*length*b*math.sin(math.radians(angle))

def field_long_wire(i, r):
    if r <= 0: raise ValueError("Distance must be positive.")
    return MU0*i/(2*math.pi*r)

def field_circular_loop(i, radius, turns=1):
    if radius <= 0: raise ValueError("Radius must be positive.")
    return MU0*turns*i/(2*radius)

def field_solenoid(n, i):
    return MU0*n*i

def field_toroid(turns, i, r):
    if r <= 0: raise ValueError("Radius must be positive.")
    return MU0*turns*i/(2*math.pi*r)

def magnetic_moment(i, area, turns=1):
    return turns*i*area

def magnetic_torque(moment, b, angle):
    return moment*b*math.sin(math.radians(angle))

def magnetic_flux(b, area, angle):
    return b*area*math.cos(math.radians(angle))

def magnetic_dipole_energy(moment, b, angle):
    return -moment*b*math.cos(math.radians(angle))

def force_between_wires(i1, i2, length, distance):
    if distance <= 0: raise ValueError("Distance must be positive.")
    return MU0*i1*i2*length/(2*math.pi*distance)

def susceptibility(magnetization, field):
    if field == 0: raise ValueError("Field cannot be zero.")
    return magnetization/field

def get_calculators():
    return [
        {"name":"Lorentz Force","formula":"F = |q|vB sin θ","fields":[("q","Charge (C)",1.6e-19),("v","Velocity (m/s)",1e6),("b","Magnetic field (T)",0.5),("angle","Angle (degrees)",90)],"calculate":lorentz_force,"unit":"N"},
        {"name":"Radius of Charged Particle","formula":"r = mv/|q|B","fields":[("m","Mass (kg)",9.11e-31),("v","Velocity (m/s)",1e6),("q","Charge (C)",1.6e-19),("b","Field (T)",0.5)],"calculate":magnetic_radius,"unit":"m"},
        {"name":"Cyclotron Frequency","formula":"f = |q|B/(2πm)","fields":[("q","Charge (C)",1.6e-19),("b","Field (T)",0.5),("m","Mass (kg)",9.11e-31)],"calculate":cyclotron_frequency,"unit":"Hz"},
        {"name":"Force on Current-Carrying Wire","formula":"F = BIL sin θ","fields":[("i","Current (A)",2),("length","Length (m)",0.5),("b","Field (T)",0.2),("angle","Angle (degrees)",90)],"calculate":wire_force,"unit":"N"},
        {"name":"Field of Long Straight Wire","formula":"B = μ₀I/(2πr)","fields":[("i","Current (A)",5),("r","Distance (m)",0.1)],"calculate":field_long_wire,"unit":"T"},
        {"name":"Field at Centre of Circular Coil","formula":"B = μ₀NI/(2R)","fields":[("i","Current (A)",2),("radius","Radius (m)",0.1),("turns","Turns",10)],"calculate":field_circular_loop,"unit":"T"},
        {"name":"Solenoid Field","formula":"B = μ₀nI","fields":[("n","Turns per metre",1000),("i","Current (A)",2)],"calculate":field_solenoid,"unit":"T"},
        {"name":"Toroid Field","formula":"B = μ₀NI/(2πr)","fields":[("turns","Turns",100),("i","Current (A)",2),("r","Mean radius (m)",0.1)],"calculate":field_toroid,"unit":"T"},
        {"name":"Magnetic Dipole Moment","formula":"m = NIA","fields":[("i","Current (A)",2),("area","Area (m²)",0.01),("turns","Turns",10)],"calculate":magnetic_moment,"unit":"A m²"},
        {"name":"Torque on Magnetic Dipole","formula":"τ = mB sin θ","fields":[("moment","Dipole moment (A m²)",0.2),("b","Field (T)",0.5),("angle","Angle (degrees)",90)],"calculate":magnetic_torque,"unit":"N m"},
        {"name":"Magnetic Flux","formula":"Φ = BA cos θ","fields":[("b","Field (T)",0.5),("area","Area (m²)",0.2),("angle","Angle (degrees)",0)],"calculate":magnetic_flux,"unit":"Wb"},
        {"name":"Dipole Potential Energy","formula":"U = -mB cos θ","fields":[("moment","Moment (A m²)",0.2),("b","Field (T)",0.5),("angle","Angle (degrees)",60)],"calculate":magnetic_dipole_energy,"unit":"J"},
        {"name":"Force Between Parallel Wires","formula":"F = μ₀I₁I₂L/(2πd)","fields":[("i1","Current 1 (A)",2),("i2","Current 2 (A)",3),("length","Length (m)",1),("distance","Separation (m)",0.1)],"calculate":force_between_wires,"unit":"N"},
        {"name":"Magnetic Susceptibility","formula":"χ = M/H","fields":[("magnetization","Magnetization (A/m)",100),("field","Magnetic field intensity (A/m)",500)],"calculate":susceptibility,"unit":"Dimensionless"},
    ]