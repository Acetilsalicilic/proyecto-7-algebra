import pytest
import math
from calculo.Operacion_E import Operacion
from calculo.Representaciones import Binomica, Polar
from calculo.operaciones import operar

# Binómica
@pytest.mark.parametrize('parametro', [
    (Binomica(2, 0), (Binomica(1, 1), Binomica(1, -1))),
    (Binomica(-1, 3), (Binomica(-6, 4), Binomica(5, -1)))
])
def test_binomica_suma(parametro):
    objetivo, (z1, z2) = parametro
    assert objetivo == operar(z1, z2, Operacion.SUMA)[0].w()


# Polar
@pytest.mark.parametrize('resultados,z1,z2', [
    pytest.param(
        [Polar(1, math.pi/2), Polar(1, (3*math.pi/2))],
        Polar(1, math.pi), # 180 grados
        Polar(2, 0) # 2 + 0i
    ),
    pytest.param(
        [Polar(3 ** (1/3), math.pi / 2), Polar(3**(1/3), 7*math.pi/6), Polar(3**(1/3), 11*math.pi/6)],
        Polar(3, 3*math.pi/2),
        Polar(3, 0)
    )
])
def test_polar_raiz(resultados, z1, z2):
    lista_resultados = operar(z1, z2, Operacion.RAIZ)

    assert len(resultados) == len(lista_resultados)

    for indice, resultado in enumerate(lista_resultados):
        assert resultados[indice] == resultado.w()
    