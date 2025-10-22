import math
from ..calculo.Representaciones import Binomica, Polar, Exponencial
from ..calculo.Resultado import Resultado
from ..calculo.Operacion_E import Operacion
from ..calculo.conversion import convertir_a
from ..calculo.excepciones import ErrorOperacion

# ============================================================================
# OPERACIONES BINÓMICAS
# ============================================================================

def binomica_suma(z1: Binomica, z2: Binomica) -> list[Binomica]:
    return [Binomica(z1.real + z2.real, z1.imag + z2.imag)]
    

def binomica_resta(z1: Binomica, z2: Binomica) -> list[Binomica]:
    return [Binomica(z1.real - z2.real, z1.imag - z2.imag)]

def binomica_multiplicacion(z1: Binomica, z2: Binomica) -> list[Binomica]:
    return [Binomica(z1.real*z2.real - z1.imag*z2.imag, z1.real*z2.imag + z1.imag*z2.real)]

def binomica_division(z1: Binomica, z2: Binomica) -> list[Binomica]:
    divisor = z2.real**2 + z2.imag**2
    if divisor == 0:
        raise ErrorOperacion(razon='El divisor es cero')
    
    return [Binomica((z1.real*z2.real + z1.imag*z2.imag) / divisor, (z1.imag*z2.real - z1.real*z2.imag) / divisor)]

def binomica_conjugado(z1: Binomica, z2 = None) -> list[Binomica]:
    return [Binomica(z1.real, -z1.imag)]

# ============================================================================
# OPERACIONES POLARES
# ============================================================================

def polar_multiplicacion(z1: Polar, z2: Polar) -> list[Polar]:
    return [Polar(z1.radio * z2.radio, z1.angulo + z2.angulo)]
    

def polar_division(z1: Polar, z2: Polar) -> list[Polar]:
    if z2.radio == 0:
        raise ErrorOperacion(razon='el radio de z2 es cero')
    return [Polar(z1.radio / z2.radio, z1.angulo - z2.angulo)]


def polar_potencia(z1: Polar, z2: Polar) -> list[Polar]:
    z2_b = convertir_a(z2, Binomica)
    n = int(z2_b)
    
    return [Polar(z1.radio ** n, z1.angulo * n)]


def polar_raiz(z1: Polar, z2: Polar) -> list[Polar]:
    z2_b = convertir_a(z2, Binomica)
    n = int(z2_b)
    
    k = list(range(0, n))

    w = list()
    for elem in k:
        w.append(Polar(z1.radio ** (1/n), (z1.angulo + 2 * math.pi * elem) / n))
    return w


# ============================================================================
# OPERACIONES EXPONENCIALES
# ============================================================================

def exponencial_multiplicacion(z1: Exponencial, z2: Exponencial) -> list[Exponencial]:
    return [Exponencial(z1.radio*z2.radio, z1.angulo+z2.angulo)]

def exponencial_division(z1: Exponencial, z2: Exponencial) -> list[Exponencial]:
    if z2.radio == 0:
        raise ErrorOperacion(razon='el radio de z2 es cero')
    return [Exponencial(z1.radio/z2.radio, z1.angulo - z2.angulo)]

def exponencial_potencia(z1: Polar, z2: Polar) -> list[Exponencial]:
    z2_b = convertir_a(z2, Binomica)
    n = int(z2_b)
    return [Exponencial(z1.radio ** n, z1.angulo * n)]

def exponencial_raiz(z1: Exponencial, z2: Exponencial) -> list[Exponencial]:
    z2_b = convertir_a(z2, Binomica)
    n = int(z2_b)
    
    k = list(range(0, n))

    w = list()
    for elem in k:
        w.append(Exponencial(z1.radio ** (1/n), (z1.angulo + 2 * math.pi * elem) / n))
    return w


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


def operar(z1: Binomica | Polar | Exponencial, z2: Binomica | Polar | Exponencial, codigo_operacion: Operacion) -> list[Resultado]:
    tipo = None
    if type(z1) == type(z2):
        tipo = type(z1)
    else:
        tipo = Binomica
    
    # hacer que la operación suceda, aunque no esté definida para el tipo
    funcion = dic_operaciones.get((tipo, codigo_operacion), None)

    if not funcion:
        funcion = dic_operaciones.get((Binomica, codigo_operacion), None)
        tipo = Binomica
    
    if not funcion:
        funcion = dic_operaciones.get((Polar, codigo_operacion), None)
        tipo = Polar
    
    if not funcion:
        funcion = dic_operaciones.get((Exponencial, codigo_operacion), None)
        tipo = Exponencial
    
    if not funcion:
        raise ErrorOperacion(razon=f'La operación solicitada ({codigo_operacion}) no existe')
    
    # asegurarnos que el tipo del resultado esperado corresponda
    z1_c = convertir_a(z1, tipo)
    z2_c = convertir_a(z2, tipo)

    w = funcion(z1_c, z2_c)
    # Crear el resutado
    lista_resultado = [Resultado(w1, (z1, z2), codigo_operacion, funcion) for w1 in w]
    
    # convertir el coordinado
    for w1 in lista_resultado:
        w1.convertir_coordinado(tipo)
    
    return lista_resultado
