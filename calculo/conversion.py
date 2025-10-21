from calculo.Representaciones import Binomica, Polar, Exponencial

def binomica_a_polar(z: Binomica) -> Polar:
    pass

def binomica_a_exponencial(z: Binomica) -> Exponencial:
    pass

def polar_a_binomica(z: Polar) -> Binomica:
    pass

def polar_a_exponencial(z: Polar) -> Exponencial:
    pass

def exponencial_a_binomica(z: Exponencial) -> Binomica:
    pass

def exponencial_a_polar(z: Exponencial) -> Polar:
    pass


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
    
