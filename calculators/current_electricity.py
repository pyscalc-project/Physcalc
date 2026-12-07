"""PhysCalc - Current Electricity Calculators"""

def current(v, r):
    if r == 0: raise ValueError("Resistance cannot be zero.")
    return v/r

def voltage(i, r):
    return i*r

def resistance(v, i):
    if i == 0: raise ValueError("Current cannot be zero.")
    return v/i

def resistivity(r, area, length):
    if area <= 0 or length <= 0: raise ValueError("Area and length must be positive.")
    return r*area/length

def resistance_wire(rho, length, area):
    if area <= 0: raise ValueError("Area must be positive.")
    return rho*length/area

def series_resistance(*values):
    if not values or any(x < 0 for x in values): raise ValueError("Invalid resistance.")
    return sum(values)

def parallel_resistance(*values):
    if not values or any(x <= 0 for x in values): raise ValueError("Resistances must be positive.")
    return 1/sum(1/x for x in values)

def electrical_power(v, i):
    return v*i

def power_resistive(i, r):
    return i*i*r

def electrical_energy(p, t):
    return p*t

def terminal_voltage(emf, current, internal_resistance):
    return emf-current*internal_resistance

def emf_from_terminal_voltage(v, i, r):
    return v+i*r

def drift_velocity(i, n, area, charge=1.602176634e-19):
    if n <= 0 or area <= 0 or charge == 0:
        raise ValueError("Invalid carrier density, area or charge.")
    return i/(n*area*charge)

def current_density(i, area):
    if area <= 0: raise ValueError("Area must be positive.")
    return i/area

def mobility(drift_velocity, electric_field):
    if electric_field == 0: raise ValueError("Electric field cannot be zero.")
    return drift_velocity/electric_field

def wheatstone_balance(r1, r2, r3):
    if r1 == 0: raise ValueError("R1 cannot be zero.")
    return r2*r3/r1

def kirchhoff_unknown_voltage(emfs, drops):
    return sum(emfs)-sum(drops)

def get_calculators():
    return [
        {"name":"Ohm's Law: Current","formula":"I = V/R","fields":[("v","Voltage (V)",12),("r","Resistance (Ω)",4)],"calculate":current,"unit":"A"},
        {"name":"Ohm's Law: Voltage","formula":"V = IR","fields":[("i","Current (A)",2),("r","Resistance (Ω)",4)],"calculate":voltage,"unit":"V"},
        {"name":"Ohm's Law: Resistance","formula":"R = V/I","fields":[("v","Voltage (V)",12),("i","Current (A)",2)],"calculate":resistance,"unit":"Ω"},
        {"name":"Resistance of Wire","formula":"R = ρL/A","fields":[("rho","Resistivity (Ω m)",1.7e-8),("length","Length (m)",2),("area","Area (m²)",1e-6)],"calculate":resistance_wire,"unit":"Ω"},
        {"name":"Resistivity","formula":"ρ = RA/L","fields":[("r","Resistance (Ω)",2),("area","Area (m²)",1e-6),("length","Length (m)",2)],"calculate":resistivity,"unit":"Ω m"},
        {"name":"Series Resistance","formula":"R = R₁ + R₂ + R₃","fields":[("r1","R1 (Ω)",2),("r2","R2 (Ω)",4),("r3","R3 (Ω)",6)],"calculate":lambda r1,r2,r3:series_resistance(r1,r2,r3),"unit":"Ω"},
        {"name":"Parallel Resistance","formula":"1/R = 1/R₁ + 1/R₂ + 1/R₃","fields":[("r1","R1 (Ω)",2),("r2","R2 (Ω)",4),("r3","R3 (Ω)",6)],"calculate":lambda r1,r2,r3:parallel_resistance(r1,r2,r3),"unit":"Ω"},
        {"name":"Electrical Power","formula":"P = VI","fields":[("v","Voltage (V)",12),("i","Current (A)",2)],"calculate":electrical_power,"unit":"W"},
        {"name":"Power in Resistor","formula":"P = I²R","fields":[("i","Current (A)",2),("r","Resistance (Ω)",4)],"calculate":power_resistive,"unit":"W"},
        {"name":"Electrical Energy","formula":"E = Pt","fields":[("p","Power (W)",100),("t","Time (s)",60)],"calculate":electrical_energy,"unit":"J"},
        {"name":"Terminal Voltage","formula":"V = ε - Ir","fields":[("emf","EMF (V)",12),("current","Current (A)",1),("internal_resistance","Internal resistance (Ω)",0.5)],"calculate":terminal_voltage,"unit":"V"},
        {"name":"EMF of Cell","formula":"ε = V + Ir","fields":[("v","Terminal voltage (V)",12),("i","Current (A)",1),("r","Internal resistance (Ω)",0.5)],"calculate":emf_from_terminal_voltage,"unit":"V"},
        {"name":"Drift Velocity","formula":"vᵈ = I/(nAe)","fields":[("i","Current (A)",1),("n","Carrier density (m⁻³)",8.5e28),("area","Area (m²)",1e-6)],"calculate":drift_velocity,"unit":"m/s"},
        {"name":"Current Density","formula":"J = I/A","fields":[("i","Current (A)",2),("area","Area (m²)",1e-6)],"calculate":current_density,"unit":"A/m²"},
        {"name":"Carrier Mobility","formula":"μ = vᵈ/E","fields":[("drift_velocity","Drift velocity (m/s)",0.001),("electric_field","Electric field (V/m)",100)],"calculate":mobility,"unit":"m²/(V s)"},
        {"name":"Wheatstone Bridge Balance","formula":"R₄ = R₂R₃/R₁","fields":[("r1","R1 (Ω)",2),("r2","R2 (Ω)",4),("r3","R3 (Ω)",6)],"calculate":wheatstone_balance,"unit":"Ω"},
        {"name":"Kirchhoff Voltage Sum","formula":"Σ ε - Σ IR","fields":[("emfs","Total EMFs (V)",12),("drops","Total voltage drops (V)",8)],"calculate":kirchhoff_unknown_voltage,"unit":"V"},
    ]