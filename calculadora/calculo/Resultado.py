'''
Objeto de resultado enriquecido

Contiene los resultados en todos los formatos:
- Binario
- Exponencial
- Polar

Además, la información necesaria para recrear, usando LaTeX, la operación
que se llevó a cabo.
'''
from ..calculo.Representaciones import Binomica, Polar, Exponencial
from ..calculo.conversion import convertir_a
from ..calculo.Operacion_E import Operacion


class Resultado:
    # Contiene el resultado en todos los formatos
    __resultado: dict
    # Contiene el resultado que está de acuerdo con la representación de los operandos
    __coordinado: Binomica | Polar | Exponencial
    # Los operandos que se usaron durante la operación
    __operandos: tuple
    # La operación de la que es resultado
    __operacion: Operacion
    # El nombre del método usaro
    __metodo_usado = None

    def __init__(self, w: Binomica | Polar | Exponencial, operandos: tuple, operacion: Operacion, metodo_usado=None) -> None:
        self.__resultado = dict()

        self.__resultado[Binomica] = convertir_a(w, Binomica)
        self.__resultado[Polar] = convertir_a(w, Polar)
        self.__resultado[Exponencial] = convertir_a(w, Exponencial)

        self.__coordinado = w

        self.__operandos = operandos

        self.__operacion = operacion

        self.__metodo_usado = metodo_usado.__qualname__ if metodo_usado else None
    
    def convertir_coordinado(self, tipo) -> None:
        self.__coordinado = convertir_a(self.__coordinado, tipo)
    
    def w(self):
        return self.__coordinado
    
    def obtener_metodo_usado(self) -> str | None:
        return self.__metodo_usado

        