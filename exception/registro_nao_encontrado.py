from exception.clinica_exception import ClinicaException


class RegistroNaoEncontradoException(ClinicaException):

    def __init__(self, registro=None):
        self.registro = registro
        if registro is None:
            mensagem = "Registro não encontrado."
        else:
            mensagem = f"Registro '{registro}' não encontrado."
        super().__init__(mensagem)