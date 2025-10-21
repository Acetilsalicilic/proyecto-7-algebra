class ErrorAnalisis(Exception):
    def __init__(self, message='Error al analizar el string', razon='') -> None:
        super().__init__(f'{message}{" :" if razon else ""}{razon}')