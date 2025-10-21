from dataclasses import dataclass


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

    def __int__(self):
        raise TypeError("Representación exponencial no puede convertirse a entero")


@dataclass(frozen=True)
class Polar:
    radio: float
    angulo: float

    def __int__(self):
        raise TypeError("Representación exponencial no puede convertirse a entero")