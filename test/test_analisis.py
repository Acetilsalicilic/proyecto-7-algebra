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