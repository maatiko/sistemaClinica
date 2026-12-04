from exception.sistema_exception import SistemaException


class RegistroNaoEncontradoException(SistemaException):

    def __init__(self, registro=None):
        self.__registro = registro
        if registro is None:
            mensagem = "Registro não encontrado."
        else:
            mensagem = f"Registro '{registro}' não encontrado."
        super().__init__(mensagem)