from exception.clinica_exception import ClinicaException


class CpfNaoEncontradoException(ClinicaException):

    def __init__(self, cpf=None):
        self.cpf = cpf
        if cpf is None:
            mensagem = "CPF não encontrado."
        else:
            mensagem = f"CPF '{cpf}' não encontrado."
        super().__init__(mensagem)