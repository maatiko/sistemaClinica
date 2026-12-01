from view.tela_base import TelaBase

CAMPOS = [
    ('Nome', 'nome'),
    ('Cidade', 'cidade'),
    ('Descrição', 'descricao'),
    ('Abertura (HH:MM)', 'abertura'),
    ('Fechamento (HH:MM)', 'fechamento'),
]


class TelaClinica(TelaBase):

    def __init__(self, controlador_clin):
        super().__init__()
        self.__controlador = controlador_clin

    def menu_clinica(self):
        self._executar_menu(
            'Clínicas',
            ['Nome', 'Cidade', 'Descrição', 'Abertura', 'Fechamento'],
            [22, 16, 30, 10, 10],
            self.__linhas,
            [('Incluir', self.__incluir),
             ('Alterar', self.__alterar),
             ('Excluir', self.__excluir)],
        )

    def __linhas(self):
        return [[c.nome, c.localizacao, c.descricao, c.horario_abertura, c.horario_fechamento]
                for c in self.__controlador.listar_clinicas()]

    def __incluir(self, indice):
        self._formulario(
            'Nova clínica', CAMPOS, None,
            lambda d: self.__controlador.adicionar_clinica(
                d['nome'], d['cidade'], d['descricao'], d['abertura'], d['fechamento']))

    def __alterar(self, indice):
        clinica = self._selecionado(indice, self.__controlador.listar_clinicas())
        nome_atual = clinica.nome
        iniciais = {'nome': clinica.nome, 'cidade': clinica.localizacao,
                    'descricao': clinica.descricao, 'abertura': clinica.horario_abertura,
                    'fechamento': clinica.horario_fechamento}
        self._formulario(
            'Alterar clínica', CAMPOS, iniciais,
            lambda d: self.__controlador.alterar_dados_clinica(
                nome_atual, d['nome'], d['cidade'], d['descricao'],
                d['abertura'], d['fechamento']))

    def __excluir(self, indice):
        clinica = self._selecionado(indice, self.__controlador.listar_clinicas())
        if self.confirmar('Excluir clínica', f"Excluir a clínica '{clinica.nome}'?"):
            self.__controlador.excluir_clinica(clinica.nome)