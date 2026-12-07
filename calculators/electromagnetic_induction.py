"""PhysCalc - Electromagnetic Induction Calculators"""

def flux(b, area, angle):
    import math
    return b*area*math.cos(math.radians(angle))

def induced_emf(turns, change_flux, time):
    if time <= 0: raise ValueError("Time must be positive.")
    return -turns*change_flux/time

def motional_emf(b, length, velocity):
    return b*length*velocity

def self_inductance(flux_linkage, current):
    if current == 0: raise ValueError("Current cannot be zero.")
    return flux_linkage/current

def inductor_energy(inductance, current):
    return 0.5*inductance*current**2

def induced_current(emf, resistance):
    if resistance == 0: raise ValueError("Resistance cannot be zero.")
    return emf/resistance

def mutual_inductance(flux_linkage, current):
    if current == 0: raise ValueError("Current cannot be zero.")
    return flux_linkage/current

def get_calculators():
    return [
        {"name":"Magnetic Flux","formula":"Φ = BA cos θ","fields":[("b","Field (T)",0.5),("area","Area (m²)",0.2),("angle","Angle (degrees)",0)],"calculate":flux,"unit":"Wb"},
        {"name":"Faraday's Induced EMF","formula":"ε = -N ΔΦ/Δt","fields":[("turns","Turns",100),("change_flux","Flux change (Wb)",0.01),("time","Time (s)",0.1)],"calculate":induced_emf,"unit":"V"},
        {"name":"Motional EMF","formula":"ε = Blv","fields":[("b","Field (T)",0.5),("length","Length (m)",0.2),("velocity","Velocity (m/s)",5)],"calculate":motional_emf,"unit":"V"},
        {"name":"Self Inductance","formula":"L = NΦ/I","fields":[("flux_linkage","Flux linkage (Wb turn)",0.01),("current","Current (A)",2)],"calculate":self_inductance,"unit":"H"},
        {"name":"Energy Stored in Inductor","formula":"U = ½LI²","fields":[("inductance","Inductance (H)",0.5),("current","Current (A)",2)],"calculate":inductor_energy,"unit":"J"},
        {"name":"Induced Current","formula":"I = ε/R","fields":[("emf","EMF (V)",2),("resistance","Resistance (Ω)",4)],"calculate":induced_current,"unit":"A"},
        {"name":"Mutual Inductance","formula":"M = NΦ/I","fields":[("flux_linkage","Flux linkage (Wb turn)",0.01),("current","Current (A)",2)],"calculate":mutual_inductance,"unit":"H"},
    ]