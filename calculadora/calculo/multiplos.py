from math import atan, pi
from ..calculo.excepciones import ErrorOperacion


def obtener_angulo(real: float, imag: float) -> float:
    signo_sen = 1 if imag >= 0 else -1
    signo_cos = 1 if real >= 0 else -1

    if real == 0:
        if signo_sen == 1:
            return pi/2
        elif signo_sen == -1:
            return (3/2)*pi
    
    if imag == 0:
        if signo_cos == 1:
            return 0
        elif signo_cos == -1:
            return pi


    tan_primer_cuadrante = abs(imag) / abs(real)
    arctan_primer_cuadrate = atan(tan_primer_cuadrante)

    if signo_sen == 1 and signo_cos == 1:
        return arctan_primer_cuadrate
    elif signo_sen == 1 and signo_cos == -1:
        return pi - arctan_primer_cuadrate
    elif signo_sen == -1 and signo_cos == -1:
        return pi + arctan_primer_cuadrate
    elif signo_sen == -1 and signo_cos == 1:
        return 2*pi - arctan_primer_cuadrate
    else:
        raise ErrorOperacion('No se pudo calcular el arcotangente')