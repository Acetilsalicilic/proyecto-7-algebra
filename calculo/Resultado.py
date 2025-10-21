'''
Objeto de resultado enriquecido

Contiene los resultados en todos los formatos:
- Binario
- Exponencial
- Polar

Además, la información necesaria para recrear, usando LaTeX, la operación
que se llevó a cabo.
'''
from calculo.Representaciones import Binomica, Polar, Exponencial
from calculo.conversion import convertir_a
from Operacion_E import Operacion


class Resultado:
    # Contiene el resultado en todos los formatos
    resultado: dict
    # Contiene el resultado que está de acuerdo con la representación de los operandos
    coordinado: Binomica | Polar | Exponencial
    # Los operandos que se usaron durante la operación
    operandos: tuple
    # La operación de la que es resultado
    operacion: Operacion

    def __init__(self, z: Binomica | Polar | Exponencial, operandos: tuple, operacion: Operacion) -> None:
        self.resultado[Binomica] = convertir_a(z, Binomica)
        self.resultado[Polar] = convertir_a(z, Polar)
        self.resultado[Exponencial] = convertir_a(z, Exponencial)

        self.coordinado = z

        self.operandos = operandos

        self.operacion = operacion
        