"""PhysCalc - Ray Optics and Wave Optics Calculators"""

import math

def lens_formula(u, f):
    if u == -f:
        raise ValueError("Object distance and focal length give an infinite image distance.")
    return u*f/(u+f)

def mirror_formula(u, f):
    if u == f: raise ValueError("u and f cannot be equal.")
    return u*f/(u-f)

def lens_power(f):
    if f == 0: raise ValueError("Focal length cannot be zero.")
    return 1/f

def magnification(image_height, object_height):
    if object_height == 0: raise ValueError("Object height cannot be zero.")
    return image_height/object_height

def refractive_index(c, v):
    if v <= 0: raise ValueError("Speed must be positive.")
    return c/v

def snell_law(n1, angle1, n2):
    if n1 <= 0 or n2 <= 0:
        raise ValueError("Refractive indices must be positive.")

    ratio = n1*math.sin(math.radians(angle1))/n2

    if abs(ratio) > 1:
        raise ValueError("No real refracted angle: total internal reflection occurs.")

    return math.degrees(math.asin(ratio))

def critical_angle(n1, n2):
    if n1 <= n2 or n2 <= 0: raise ValueError("Require n1 > n2 > 0.")
    return math.degrees(math.asin(n2/n1))

def prism_deviation(i, e, a):
    return i+e-a

def ydse_fringe_width(wavelength, distance, slit_separation):
    if slit_separation <= 0: raise ValueError("Slit separation must be positive.")
    return wavelength*distance/slit_separation

def fringe_position(order, wavelength, distance, slit_separation):
    return order*ydse_fringe_width(wavelength,distance,slit_separation)

def diffraction_minimum(order, wavelength, slit_width):
    if slit_width <= 0: raise ValueError("Slit width must be positive.")
    return order*wavelength/slit_width

def get_calculators():
    return [
        {"name":"Thin Lens Formula","formula":"1/f = 1/v - 1/u","fields":[("u","Object distance u (m)",-0.3),("f","Focal length f (m)",0.15)],"calculate":lens_formula,"unit":"m"},
        {"name":"Spherical Mirror Formula","formula":"1/f = 1/v + 1/u","fields":[("u","Object distance u (m)",-0.3),("f","Focal length f (m)",-0.15)],"calculate":mirror_formula,"unit":"m"},
        {"name":"Power of Lens","formula":"P = 1/f","fields":[("f","Focal length (m)",0.5)],"calculate":lens_power,"unit":"D"},
        {"name":"Magnification","formula":"m = hᵢ/hₒ","fields":[("image_height","Image height (m)",0.02),("object_height","Object height (m)",0.01)],"calculate":magnification,"unit":"Dimensionless"},
        {"name":"Refractive Index","formula":"n = c/v","fields":[("c","Speed in vacuum (m/s)",299792458),("v","Speed in medium (m/s)",2e8)],"calculate":refractive_index,"unit":"Dimensionless"},
        {"name":"Snell's Law","formula":"n₁ sin i = n₂ sin r","fields":[("n1","First refractive index",1),("angle1","Incident angle (degrees)",45),("n2","Second refractive index",1.5)],"calculate":snell_law,"unit":"degrees"},
        {"name":"Critical Angle","formula":"sin C = n₂/n₁","fields":[("n1","Denser medium index",1.5),("n2","Rarer medium index",1)],"calculate":critical_angle,"unit":"degrees"},
        {"name":"Prism Deviation","formula":"δ = i + e - A","fields":[("i","Incidence angle (degrees)",45),("e","Emergence angle (degrees)",40),("a","Prism angle (degrees)",60)],"calculate":prism_deviation,"unit":"degrees"},
        {"name":"YDSE Fringe Width","formula":"β = λD/d","fields":[("wavelength","Wavelength (m)",600e-9),("distance","Screen distance (m)",2),("slit_separation","Slit separation (m)",0.5e-3)],"calculate":ydse_fringe_width,"unit":"m"},
        {"name":"YDSE Fringe Position","formula":"yₙ = nλD/d","fields":[("order","Fringe order",2),("wavelength","Wavelength (m)",600e-9),("distance","Screen distance (m)",2),("slit_separation","Slit separation (m)",0.5e-3)],"calculate":fringe_position,"unit":"m"},
        {"name":"Single-Slit Diffraction Minimum","formula":"a sin θ = mλ","fields":[("order","Order m",1),("wavelength","Wavelength (m)",600e-9),("slit_width","Slit width (m)",0.1e-3)],"calculate":diffraction_minimum,"unit":"sin θ (small-angle approximation)"},
    ]