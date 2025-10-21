class ErrorAnalisis(Exception):
    def __init__(self, message='Error al analizar el string', razon='') -> None:
        super().__init__(f'{message}{" :" if razon else ""}{razon}')


class ErrorRepresentacion(Exception):
    def __init__(self, message='Error en la representación', razon='') -> None:
        super().__init__(f'{message}{" :" if razon else ""}{razon}')
    

class ErrorOperacion(Exception):
    def __init__(self, message='Error al realizar la operación', razon='') -> None:
        super().__init__(f'{message}{" :" if razon else ""}{razon}')