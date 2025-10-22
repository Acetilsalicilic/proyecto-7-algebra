from ..calculo.Representaciones import Binomica, Polar, Exponencial
from ..calculo.multiplos import obtener_angulo

import math


def binomica_a_polar(z: Binomica) -> Polar:
    radio = math.sqrt(z.real**2 + z.imag**2)
    angulo = obtener_angulo(z.real, z.imag)

    return Polar(radio, angulo)

def binomica_a_exponencial(z: Binomica) -> Exponencial:
    radio = math.sqrt(z.real**2 + z.imag**2)
    angulo = obtener_angulo(z.real, z.imag)

    return Exponencial(radio, angulo)

def polar_a_binomica(z: Polar) -> Binomica:
    x = z.radio * math.cos(z.angulo)
    y = z.radio * math.sin(z.angulo)

    return Binomica(x, y)

def polar_a_exponencial(z: Polar) -> Exponencial:
    return Exponencial(z.radio, z.angulo)

def exponencial_a_binomica(z: Exponencial) -> Binomica:
    real = z.radio * math.cos(z.angulo)
    imag = z.radio * math.sin(z.angulo)

    return Binomica(real, imag)

def exponencial_a_polar(z: Exponencial) -> Polar:
    return Polar(z.radio, z.angulo)


dic_conversion = {
    (Binomica, Polar): binomica_a_polar,
    (Binomica, Exponencial): binomica_a_exponencial,
    (Polar, Binomica): polar_a_binomica,
    (Polar, Exponencial): polar_a_exponencial,
    (Exponencial, Binomica): exponencial_a_binomica,
    (Exponencial, Polar): exponencial_a_polar,
}

def convertir_a(z: Binomica | Polar | Exponencial, clase_objetivo):
    if isinstance(z, clase_objetivo):
        return z
    
    return dic_conversion[(type(z), clase_objetivo)](z)
    
