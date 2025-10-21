from Representaciones import Binomica, Polar, Exponencial
from calculo.Resultado import Resultado
from Operacion_E import Operacion

# ============================================================================
# OPERACIONES BINÓMICAS
# ============================================================================

def binomica_suma(z1: Binomica, z2: Binomica) -> Resultado:
    w1 = Binomica(z1.real + z2.real, z1.imag + z2.imag)
    return Resultado(w1, (z1, z2), Operacion.SUMA)

def binomica_resta(z1: Binomica, z2: Binomica) -> Binomica:
    pass

def binomica_multiplicacion(z1: Binomica, z2: Binomica) -> Binomica:
    pass

def binomica_division(z1: Binomica, z2: Binomica) -> Binomica:
    pass

def binomica_conjugado(z: Binomica) -> Binomica:
    pass

# ============================================================================
# OPERACIONES POLARES
# ============================================================================

def polar_multiplicacion(z1: Polar, z2: Polar) -> Polar:
    pass

def polar_division(z1: Polar, z2: Polar) -> Polar:
    pass

def polar_potencia(z: Polar, n: int) -> Polar:
    pass

'''
En este caso, debe devolver list[Resultado]
'''
def polar_raiz(z: Polar, n: int, k: int = 0) -> list[Resultado]:
    pass

# ============================================================================
# OPERACIONES EXPONENCIALES
# ============================================================================

def exponencial_multiplicacion(z1: Exponencial, z2: Exponencial) -> Exponencial:
    pass

def exponencial_division(z1: Exponencial, z2: Exponencial) -> Exponencial:
    pass

def polar_potencia(z: Polar, n: int) -> Polar:
    pass

'''
En este caso, debe devolver list[Resultado]
'''
def polar_raiz(z: Polar, n: int, k: int = 0) -> list[Resultado]:
    pass


# ============================================================================
# DISPATCH TABLE - Tabla de operaciones
# ============================================================================

dic_operaciones = {
    # Operaciones Binómicas
    (Binomica, Operacion.SUMA): binomica_suma,
    (Binomica, Operacion.RESTA): binomica_resta,
    (Binomica, Operacion.MULTIPLICACION): binomica_multiplicacion,
    (Binomica, Operacion.DIVISION): binomica_division,
    (Binomica, Operacion.CONJUGADO): binomica_conjugado,
    
    # Operaciones Polares
    (Polar, Operacion.MULTIPLICACION): polar_multiplicacion,
    (Polar, Operacion.DIVISION): polar_division,
    (Polar, Operacion.POTENCIA): polar_potencia,
    (Polar, Operacion.RAIZ): polar_raiz,
    
    # Operaciones Exponenciales
    (Exponencial, Operacion.MULTIPLICACION): exponencial_multiplicacion,
    (Exponencial, Operacion.DIVISION): exponencial_division,
}

def operar(z1: Binomica | Polar | Exponencial, z2: Binomica | Polar | Exponencial, operacion: tuple) -> Resultado | list[Resultado]:
    funcion = dic_operaciones.get(operacion, None)

    if funcion:
        return funcion(z1, z2)
    else:
        raise TypeError('La operación requerida no existe')