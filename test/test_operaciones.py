import pytest
from calculo.Operacion_E import Operacion
from calculo.Representaciones import Binomica
from calculo.operaciones import operar

# Binómica
@pytest.mark.parametrize('parametro', [
    (Binomica(2, 0), (Binomica(1, 1), Binomica(1, -1))),
    (Binomica(-1, 3), (Binomica(-6, 4), Binomica(5, -1)))
])
def test_binomica_suma(parametro):
    objetivo, (z1, z2) = parametro
    assert objetivo == operar(z1, z2, Operacion.SUMA)[0].w()