"""PhysCalc - Alternating Current Calculators"""

import math

def rms(peak):
    return peak/math.sqrt(2)

def peak(rms_value):
    return rms_value*math.sqrt(2)

def inductive_reactance(f, l):
    return 2*math.pi*f*l

def capacitive_reactance(f, c):
    if f <= 0 or c <= 0: raise ValueError("Frequency and capacitance must be positive.")
    return 1/(2*math.pi*f*c)

def impedance(r, xl, xc):
    return math.sqrt(r*2+(xl-xc)*2)

def circuit_current(v, z):
    if z == 0: raise ValueError("Impedance cannot be zero.")
    return v/z

def power_factor(r, z):
    if z == 0: raise ValueError("Impedance cannot be zero.")
    return r/z

def average_power(v, i, factor):
    return v*i*factor

def resonance_frequency(l, c):
    if l <= 0 or c <= 0: raise ValueError("L and C must be positive.")
    return 1/(2*math.pi*math.sqrt(l*c))

def get_calculators():
    return [
        {"name":"RMS Voltage","formula":"Vᵣₘₛ = V₀/√2","fields":[("peak","Peak voltage (V)",311)],"calculate":rms,"unit":"V"},
        {"name":"Peak Voltage","formula":"V₀ = √2 Vᵣₘₛ","fields":[("rms_value","RMS voltage (V)",220)],"calculate":peak,"unit":"V"},
        {"name":"Inductive Reactance","formula":"Xᴸ = 2πfL","fields":[("f","Frequency (Hz)",50),("l","Inductance (H)",0.2)],"calculate":inductive_reactance,"unit":"Ω"},
        {"name":"Capacitive Reactance","formula":"Xᶜ = 1/(2πfC)","fields":[("f","Frequency (Hz)",50),("c","Capacitance (F)",100e-6)],"calculate":capacitive_reactance,"unit":"Ω"},
        {"name":"LCR Impedance","formula":"Z = √[R²+(Xᴸ-Xᶜ)²]","fields":[("r","Resistance (Ω)",20),("xl","Inductive reactance (Ω)",40),("xc","Capacitive reactance (Ω)",20)],"calculate":impedance,"unit":"Ω"},
        {"name":"AC Current","formula":"I = V/Z","fields":[("v","RMS voltage (V)",220),("z","Impedance (Ω)",40)],"calculate":circuit_current,"unit":"A"},
        {"name":"Power Factor","formula":"cos φ = R/Z","fields":[("r","Resistance (Ω)",20),("z","Impedance (Ω)",40)],"calculate":power_factor,"unit":"Dimensionless"},
        {"name":"Average AC Power","formula":"P = VI cos φ","fields":[("v","RMS voltage (V)",220),("i","RMS current (A)",2),("factor","Power factor",0.8)],"calculate":average_power,"unit":"W"},
        {"name":"Resonance Frequency","formula":"f₀ = 1/(2π√LC)","fields":[("l","Inductance (H)",0.2),("c","Capacitance (F)",100e-6)],"calculate":resonance_frequency,"unit":"Hz"},
    ]