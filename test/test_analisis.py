import pytest
from calculo.Representaciones import Binomica, Exponencial, Polar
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


@pytest.mark.parametrize("parametro", [
    (Polar(1, 2*math.pi), "cis(2π)"),
    (Polar(2, math.pi), "2cis(π)")
])
def test_polar_pi(parametro):
    objetivo, s = parametro
    res = a_complejo(s)
    assert res == objetivo


@pytest.mark.parametrize("parametro", [
    (Polar(1, 2*math.pi), "cis(0°)"),
    (Polar(2, math.pi), "2cis(180°)")
])
def test_polar_grados(parametro):
    objetivo, s = parametro
    res = a_complejo(s)
    assert res == objetivo


@pytest.mark.parametrize("parametro", [
    (Polar(1, math.pi/2), "cis(1/2pi)"),
    (Polar(2, math.pi * (3/2)), "2cis(3/2pi)")
])
def test_polar_radianes_div(parametro):
    objetivo, s = parametro
    res = a_complejo(s)
    assert res == objetivo


@pytest.mark.parametrize("parametro", [
    (Exponencial(2, 0), "2e^(2pi)"),
    (Exponencial(1, math.pi), "e^(pi)")
])
def test_exp_literal(parametro):
    objetivo, s = parametro
    res = a_complejo(s)
    assert res == objetivo


@pytest.mark.parametrize("parametro", [
    (Exponencial(2, 0), "2e^(2π)"),
    (Exponencial(1, math.pi), "e^(π)")
])
def test_exp_pi(parametro):
    objetivo, s = parametro
    res = a_complejo(s)
    assert res == objetivo