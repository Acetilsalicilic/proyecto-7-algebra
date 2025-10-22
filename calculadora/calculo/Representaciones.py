from dataclasses import dataclass
import math
from fractions import Fraction
from ..calculo.excepciones import ErrorRepresentacion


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
    
    def __str__(self) -> str:
        real = Fraction(self.real).limit_denominator(8)
        imag = Fraction(self.imag).limit_denominator(8)

        return f'{real:.2f}{"+" if imag >= 0 else ""}{imag}i'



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
    
    def __str__(self) -> str:
        radio = Fraction(self.radio).limit_denominator(8)
        angulo = Fraction(self.angulo / math.pi).limit_denominator(8)
        return f'{radio}e^({angulo}π)'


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

    def __str__(self) -> str:
        radio = Fraction(self.radio).limit_denominator(8)
        angulo = Fraction(self.angulo / math.pi).limit_denominator(8)
        return f'{radio}cis({angulo}π)'