import pytest
from calculo.Representaciones import Binomica, Polar
from calculo.analisis import a_complejo
from calculo.excepciones import ErrorAnalisis
import math


@pytest.mark.parametrize("parametro", [
    (Binomica(1, 1), "1 + i"),
    (Binomica(-1, -1), '-1 - i'),
    (Binomica(1, 0), '1'),
    (Binomica(0, 1), 'i'),
])
def test_binomica_int(parametro):
    objetivo, s = parametro
    res = a_complejo(s)

    assert res == objetivo


@pytest.mark.parametrize("entrada_invalida", [
    '',
    'asb'
])
def test_binomica_vacio(entrada_invalida):
    with pytest.raises(ErrorAnalisis):
        a_complejo(entrada_invalida)


@pytest.mark.parametrize("parametro", [
    (Polar(1, 2*math.pi), "cis(2pi)"),
    (Polar(2, math.pi), "2cis(pi)")
])
def test_polar_literal(parametro):
    objetivo, s = parametro
    res = a_complejo(s)
    assert res == objetivo