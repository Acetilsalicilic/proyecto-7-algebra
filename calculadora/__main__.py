import sys
import argparse

# funciones internas
from .cli.cli import cli


def main():
    parser = argparse.ArgumentParser(
        prog="calculadora",
        description="Una calculadora de números complejos.",
        epilog="¡Gracias por usar la calculadora!"
    )
    parser.add_argument(
        '--cli', action='store_true',
        help='Ejecuta la interfaz de línea de comandos.'
    )
    parser.add_argument(
        '--gui', action='store_true',
        help='Ejecuta la interfaz gráfica de usuario (no implementada en este ejemplo).'
    )

    args = parser.parse_args()

    if args.cli:
        cli()
    else:
        print('Especifica una opción: --cli, --gui')
        parser.print_help()

if __name__ == '__main__':
    main()