from exception.sistema_exception import SistemaException


class CpfNaoEncontradoException(SistemaException):

    def __init__(self, cpf=None):
        self.__cpf = cpf
        if cpf is None:
            mensagem = "CPF não encontrado."
        else:
            mensagem = f"CPF '{cpf}' não encontrado."
        super().__init__(mensagem)