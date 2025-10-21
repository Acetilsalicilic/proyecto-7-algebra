from calculo.Representaciones import Binomica
from calculo.analisis import a_complejo


def test_binomica_1():
    in1 = '1 + i'
    objetivo = Binomica(1, 1)
    res = a_complejo(in1)

    assert objetivo == res

def test_binomica_2():
    in1 = '-1 - i'
    objetivo = Binomica(-1, -1)
    res = a_complejo(in1)

    assert objetivo == res

def test_binomica_3():
    in1 = '5'
    objetivo = Binomica(5, 0)
    res = a_complejo(in1)

    assert objetivo == res

def test_binomica_4():
    in1 = '2i'
    objetivo = Binomica(0, 2)
    res = a_complejo(in1)

    assert objetivo == res