from calculo.Representaciones import Binomica, Exponencial, Polar
import re

from calculo.excepciones import ErrorAnalisis


def desde_binomica(s: str) -> Binomica:
    if not s:
        raise ErrorAnalisis()
    
    secciones = re.split(r'(?<=\d)(?=[+-])', s)
    real = 0.0
    imag = 0.0

    for seccion in secciones:
        signo = -1 if '-' in seccion else 1
        seccion = seccion.replace('+', '')
        seccion = seccion.replace('-', '')

        if 'i' in seccion:
            seccion = seccion.replace('i', '')
            if not seccion:
                imag = signo
            else:
                imag = float(seccion) * signo
        else:
            real = float(seccion) * signo if seccion else 0.0
    
    return Binomica(real, imag)


def desde_polar(s: str) -> Polar:
    pass

def desde_exponencial(s: str) -> Exponencial:
    pass

def a_complejo(s: str) -> Binomica | Polar | Exponencial:
    s = s.lower()
    s = s.replace(' ', '')
    if 'cis' in s:
        return desde_polar(s)
    elif 'e^' in s:
        return desde_exponencial(s)
    else:
        return desde_binomica(s)