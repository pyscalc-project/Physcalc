"""PhysCalc - Semiconductor Electronics Calculators"""

import math

def diode_current(saturation_current, voltage, ideality, thermal_voltage):
    if ideality <= 0 or thermal_voltage <= 0:
        raise ValueError("Ideality factor and thermal voltage must be positive.")
    exponent = voltage/(ideality*thermal_voltage)
    if exponent > 700:
        raise ValueError("Voltage is too high for numerical exponential calculation.")
    return saturation_current*(math.exp(exponent)-1)

def thermal_voltage(temperature):
    if temperature < 0: raise ValueError("Temperature cannot be negative.")
    return 1.380649e-23*temperature/1.602176634e-19

def conductivity(n, p, mobility_n, mobility_p, charge=1.602176634e-19):
    if min(n,p,mobility_n,mobility_p) < 0:
        raise ValueError("Carrier densities and mobilities cannot be negative.")
    return charge*(n*mobility_n+p*mobility_p)

def resistivity(conductivity_value):
    if conductivity_value <= 0: raise ValueError("Conductivity must be positive.")
    return 1/conductivity_value

def dynamic_resistance(delta_v, delta_i):
    if delta_i == 0: raise ValueError("Change in current cannot be zero.")
    return delta_v/delta_i

def zener_current(supply, zener_voltage, resistance):
    if resistance <= 0: raise ValueError("Resistance must be positive.")
    return (supply-zener_voltage)/resistance

def rectifier_dc_half_peak(peak_voltage):
    return peak_voltage/math.pi

def rectifier_dc_full_peak(peak_voltage):
    return 2*peak_voltage/math.pi

def logic_gate(gate, a, b=None):
    a = int(bool(a))
    if b is not None: b = int(bool(b))
    if gate == "NOT": return 1-a
    if b is None: raise ValueError("This gate requires two inputs.")
    if gate == "AND": return a & b
    if gate == "OR": return a | b
    if gate == "NAND": return 1-(a & b)
    if gate == "NOR": return 1-(a | b)
    if gate == "XOR": return a ^ b
    if gate == "XNOR": return 1-(a ^ b)
    raise ValueError("Unknown logic gate.")

def get_calculators():
    return [
        {"name":"Diode Current (Shockley Equation)","formula":"I = Iₛ(e^(V/ηVₜ)-1)","fields":[("saturation_current","Saturation current (A)",1e-12),("voltage","Diode voltage (V)",0.6),("ideality","Ideality factor",1),("thermal_voltage","Thermal voltage (V)",0.02585)],"calculate":diode_current,"unit":"A"},
        {"name":"Thermal Voltage","formula":"Vₜ = kT/e","fields":[("temperature","Temperature (K)",300)],"calculate":thermal_voltage,"unit":"V"},
        {"name":"Semiconductor Conductivity","formula":"σ = e(nμₙ+pμₚ)","fields":[("n","Electron density (m⁻³)",1e16),("p","Hole density (m⁻³)",1e16),("mobility_n","Electron mobility (m²/Vs)",0.14),("mobility_p","Hole mobility (m²/Vs)",0.05)],"calculate":conductivity,"unit":"S/m"},
        {"name":"Semiconductor Resistivity","formula":"ρ = 1/σ","fields":[("conductivity_value","Conductivity (S/m)",0.3)],"calculate":resistivity,"unit":"Ω m"},
        {"name":"Dynamic Resistance","formula":"r = ΔV/ΔI","fields":[("delta_v","Voltage change (V)",0.02),("delta_i","Current change (A)",0.01)],"calculate":dynamic_resistance,"unit":"Ω"},
        {"name":"Zener Current (Simple Series Circuit)","formula":"I = (Vₛ - VZ)/R","fields":[("supply","Supply voltage (V)",12),("zener_voltage","Zener voltage (V)",5.1),("resistance","Series resistance (Ω)",330)],"calculate":zener_current,"unit":"A"},
        {"name":"Half-Wave Rectifier Average Output","formula":"VDC = Vm/π","fields":[("peak_voltage","Peak input voltage (V)",12)],"calculate":rectifier_dc_half_peak,"unit":"V"},
        {"name":"Full-Wave Rectifier Average Output","formula":"VDC = 2Vm/π","fields":[("peak_voltage","Peak input voltage (V)",12)],"calculate":rectifier_dc_full_peak,"unit":"V"},
    ]


def get_logic_gates():
    return ["AND", "OR", "NOT", "NAND", "NOR", "XOR", "XNOR"]


def get_truth_table(gate):
    """Generate the truth table for a supported logic gate."""
    inputs = [(0,), (1,)] if gate == "NOT" else [
        (0,0), (0,1), (1,0), (1,1)
    ]

    return [
        {"A": values[0],
         "B": values[1] if len(values) > 1 else None,
         "Output": logic_gate(gate, *values)}
        for values in inputs
    ]