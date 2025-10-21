class ErrorAnalisis(Exception):
    def __init__(self, message='Error al analizar el string') -> None:
        super().__init__(message)