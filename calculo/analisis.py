from calculo.Representaciones import Binomica, Exponencial, Polar


def desde_binomica(s: str) -> Binomica:
    pass

def desde_polar(s: str) -> Polar:
    pass

def desde_exponencial(s: str) -> Exponencial:
    pass

def a_complejo(s: str) -> Binomica | Polar | Exponencial:
    if 'cis' in s:
        return desde_polar(s)
    elif 'e^' in s:
        return desde_exponencial(s)
    else:
        return desde_binomica(s)