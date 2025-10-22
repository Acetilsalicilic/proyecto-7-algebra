from ..calculo.Resultado import Resultado
from ..calculo.Representaciones import Binomica, Exponencial, Polar
from ..calculo.conversion import convertir_a

import matplotlib.pyplot as plt



def graficar_en_argand(z1_a, z2_a, resultados: list[Resultado]):
    _, (ax, axr) = plt.subplots(1, 2)

    z1 = convertir_a(z1_a, Binomica)
    z2 = convertir_a(z2_a, Binomica)
    
    # Colocar los puntos en la gráfica
    ax.plot(z1.real, z1.imag, 'r^')
    ax.plot(z2.real, z2.imag, 'b^')

    # determinar la magnitud del margen a dejar en la gráfica
    oper_sizes = [abs(s) for s in [z1.real, z1.imag, z2.real, z2.imag]]

    # escalar el márgen
    oper_max_size = max(oper_sizes) * 1.3

    # establecer los márgenes para que quepan los vectores
    ax.set_ylim(-oper_max_size, oper_max_size)
    ax.set_xlim(-oper_max_size, oper_max_size)

    # Colocar los vectores (flechas)
    ax.annotate('', (z1.real, z1.imag), (0, 0), arrowprops={'width': 0.2})
    ax.annotate('', (z2.real, z2.imag), (0, 0), arrowprops={'width': 0.2})

    # Colocar los ejex x e y en el origen
    ax.spines[["left", "bottom"]].set_position(("data", 0))

    # Mostrar el grid de la gráfica 1
    ax.grid(True)

    # Establecer el título



    # --- RESULTADO ---
    # Convertir todas las representaciones a binomica
    resultados_b = [convertir_a(w.w(), Binomica) for w in resultados]

    # Determinar la magnitud del margen
    maximo_real = max([abs(w.real) for w in resultados_b])
    maximo_imag = max([abs(w.imag) for w in resultados_b])

    res_max_size = max(maximo_real, maximo_imag) * 1.3

    for w1 in resultados_b:
        # colocar el punto en la gráfica
        axr.plot(w1.real, w1.imag, 'g*')

        # Establecer los límites
        axr.set_ylim(-res_max_size, res_max_size)
        axr.set_xlim(-res_max_size, res_max_size)

        # Colocar los ejes x e y en el orígen
        axr.spines[["left", "bottom"]].set_position(("data", 0))

        # Mostrar el grid
        axr.grid(True)
        # Dibujar la flecha
        axr.annotate('', (w1.real, w1.imag), (0, 0), arrowprops={'width': 0.2})

    plt.show()
