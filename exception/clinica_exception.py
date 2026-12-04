class ClinicaException(ValueError):

    def __init__(self, mensagem="Erro no sistema de clínicas."):
        super().__init__(mensagem)