from ..calculo import operaciones
from ..calculo.Operacion_E import Operacion
from ..calculo.analisis import a_complejo
from ..calculo.operaciones import operar
from ..graficos.argand import graficar_en_argand

codigos_salida = ['q', 'exit', 'quit', 'salir']

prompt_operacion = 'op >>> '
prompt_num1 = 'z1 >>> '
prompt_num2 = 'z2 >>> '
prompt_opcion = '[s/n]> '

def ayuda() -> None:
    print('### OPERACIONES ###')
    for operacion in Operacion:
        print(f'\t- {operacion.name.lower()}')
    print('### CÓDIGOS DE SALIDA ###')
    for codigo_salida in codigos_salida:
        print('\t> ', codigo_salida)
    print('### PROMPTS ###')
    print(prompt_operacion, ' - espera que ingreses el nombre de una operación')
    print(prompt_num1, ' - espera que ingreses un número complejo z1')
    print(prompt_num2, ' - espera que ingreses un número complejo z2')
    print(prompt_opcion, ' - espera que ingreses un "si" o "no" para elegir')
    print('\n-> Presiona ENTER para continuar...')
    input()
    print('\n')      


def cli() -> None:
    print('CALCULADORA COMPLEJOS')
    print('Bienvenido, éstas son las opciones:')
    print('* Ayuda (ver comandos): escribe "ayuda"')
    print('* Para salir: cualquiera de los siguientes:')
    for codigo_salida in codigos_salida:
        print('\t> ', codigo_salida)
    print('\n')
    print('Estas son las operaciones permitidas. Puedes volver a verlas usando "ayuda"')
    for no, operacion in enumerate(Operacion):
            print(f'\t- {operacion.name.lower()}')
    print('\n\n')

    while(True):
        print('Elige la operación a realizar.')
        print(prompt_operacion, end='')
        operacion = input()

        if operacion in codigos_salida:
            break
        
        if operacion == 'ayuda':
            ayuda()
            continue

        codigo = Operacion.CONJUGADO
        try:
            codigo = Operacion[operacion.upper()]
        except:
            print('[x] => La operación no existe')
            continue
        
        print('Ingresa el primer número (z1):')
        print(prompt_num1, end='')
        z1_s = input()

        if z1_s in codigos_salida:
            break
        if z1_s == 'ayuda':
            ayuda()
            continue

        z1 = a_complejo(z1_s)

        print('Ingresa el segundo número (z2):')
        print(prompt_num2, end='')
        z2_s = input()

        if z2_s in codigos_salida:
            break
        if z2_s == 'ayuda':
            ayuda()
            continue

        z2 = a_complejo(z2_s)

        print(f'# Realizando [{codigo.name.lower()}] con los números:')
        print('z1 = ', z1)
        print('z2 = ', z2)

        # realizar la operacion
        resultados = operar(z1, z2, codigo)

        print('El resultado es:')
        for no, w in enumerate(resultados):
            print(f'\t> w{no} = ', w.w())
        
        print('-> ¿Quieres ver el plano de Argand? [si|no]')
        print(prompt_opcion, end='')
        visualizar = input()

        if visualizar.lower() == 'si':
            graficar_en_argand(z1, z2, resultados)
        
        print('-> Presiona ENTER para continuar...')
        if input() in codigos_salida:
            break



if __name__ == '__main__':
    cli()