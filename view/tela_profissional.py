from view.tela_base import TelaBase

CAMPOS = [
    ('Nome', 'nome'),
    ('CPF (somente números)', 'cpf'),
    ('Telefone (DDD + número)', 'telefone'),
    ('Especialidade', 'especialidade'),
    ('Registro profissional', 'registro'),
]


class TelaProfissional(TelaBase):

    def __init__(self, controlador_profissional):
        super().__init__()
        self.__controlador = controlador_profissional

    def menu_profissionais(self):
        self._executar_menu(
            'Profissionais',
            ['Nome', 'CPF', 'Telefone', 'Especialidade', 'Registro'],
            [26, 14, 14, 18, 12],
            self.__linhas,
            [('Cadastrar', self.__cadastrar),
             ('Alterar', self.__alterar),
             ('Remover', self.__remover)],
        )

    def __linhas(self):
        return [[p.nome, p.cpf, p.telefone, p.especialidade, p.registro]
                for p in self.__controlador.mostrar_profissionais()]

    def __cadastrar(self, indice):
        self._formulario(
            'Cadastro de profissional', CAMPOS, None,
            lambda d: self.__controlador.adicionar_profissional(
                d['nome'], d['cpf'], d['telefone'], d['especialidade'], d['registro']))

    def __alterar(self, indice):
        prof = self._selecionado(indice, self.__controlador.mostrar_profissionais())
        cpf_atual = prof.cpf
        iniciais = {'nome': prof.nome, 'cpf': prof.cpf, 'telefone': prof.telefone,
                    'especialidade': prof.especialidade, 'registro': prof.registro}
        self._formulario(
            'Alteração de profissional', CAMPOS, iniciais,
            lambda d: self.__controlador.alterar_dados_profissional(
                cpf_atual, d['nome'], d['cpf'], d['telefone'],
                nova_especialidade=d['especialidade'], novo_registro=d['registro']))

    def __remover(self, indice):
        prof = self._selecionado(indice, self.__controlador.mostrar_profissionais())
        if self.confirmar('Remover profissional', f"Remover o profissional '{prof.nome}'?"):
            self.__controlador.remover_profissional(prof.cpf)