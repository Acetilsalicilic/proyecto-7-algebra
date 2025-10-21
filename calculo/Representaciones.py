from dataclasses import dataclass
import math
from calculo.excepciones import ErrorRepresentacion


@dataclass(frozen=True)
class Binomica:
    real: float
    imag: float

    def __int__(self):
        if self.imag != 0:
            raise ValueError("El número tiene parte imaginaria")
        
        try:
            return int(self.real)
        except:
            raise ValueError("La parte real no es entera")



@dataclass(frozen=True)
class Exponencial:
    radio: float
    angulo: float

    def __post_init__(self):
        if self.radio < 0:
            raise ErrorRepresentacion(razon='El radio de la forma exponencial no puede ser negativo')
        
        angulo_normalizado = self.angulo % (math.pi * 2)
        object.__setattr__(self, 'angulo', angulo_normalizado)

    def __int__(self):
        raise TypeError("Representación exponencial no puede convertirse a entero")


@dataclass(frozen=True)
class Polar:
    radio: float
    angulo: float

    def __post_init__(self):
        if self.radio < 0:
            raise ErrorRepresentacion(razon='El radio de la forma polar no puede ser negativo')
        
        angulo_normalizado = self.angulo % (math.pi * 2)
        object.__setattr__(self, 'angulo', angulo_normalizado)

    def __int__(self):
        raise TypeError("Representación exponencial no puede convertirse a entero")