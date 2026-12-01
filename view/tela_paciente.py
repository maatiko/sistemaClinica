from view.tela_base import TelaBase

CAMPOS = [
    ('Nome', 'nome'),
    ('CPF (somente números)', 'cpf'),
    ('Telefone (DDD + número)', 'telefone'),
    ('Nascimento (DD/MM/AAAA)', 'nascimento'),
]


class TelaPaciente(TelaBase):

    def __init__(self, controlador_paciente):
        super().__init__()
        self.__controlador = controlador_paciente

    def menu_pacientes(self):
        self._executar_menu(
            'Pacientes',
            ['Nome', 'CPF', 'Telefone', 'Nascimento'],
            [30, 14, 14, 12],
            self.__linhas,
            [('Cadastrar', self.__cadastrar),
             ('Alterar', self.__alterar),
             ('Remover', self.__remover)],
        )

    @staticmethod
    def __formatar_data(data):
        return data.strftime('%d/%m/%Y') if hasattr(data, 'strftime') else str(data)

    def __linhas(self):
        return [[p.nome, p.cpf, p.telefone, self.__formatar_data(p.data_nascimento)]
                for p in self.__controlador.mostrar_pacientes()]

    def __cadastrar(self, indice):
        self._formulario(
            'Cadastro de paciente', CAMPOS, None,
            lambda d: self.__controlador.adicionar_paciente(
                d['nome'], d['cpf'], d['telefone'], self._converter_data(d['nascimento'])))

    def __alterar(self, indice):
        paciente = self._selecionado(indice, self.__controlador.mostrar_pacientes())
        cpf_atual = paciente.cpf
        iniciais = {'nome': paciente.nome, 'cpf': paciente.cpf, 'telefone': paciente.telefone,
                    'nascimento': self.__formatar_data(paciente.data_nascimento)}
        self._formulario(
            'Alteração de paciente', CAMPOS, iniciais,
            lambda d: self.__controlador.alterar_dados_paciente(
                cpf_atual, d['nome'], d['cpf'], d['telefone'],
                nova_data_nascimento=self._converter_data(d['nascimento'])))

    def __remover(self, indice):
        paciente = self._selecionado(indice, self.__controlador.mostrar_pacientes())
        if self.confirmar('Remover paciente', f"Remover o paciente '{paciente.nome}'?"):
            self.__controlador.remover_paciente(paciente.cpf)