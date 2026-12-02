from view.tela_base import TelaBase

CAMPOS = [
    ('Descrição (Ex: Raio-X)', 'descricao'),
    ('Custo (R$)', 'custo'),
    ('Registro do profissional', 'registro'),
]


class TelaProcedimento(TelaBase):

    def __init__(self, controlador_atend):
        super().__init__()
        self.__controlador = controlador_atend
        self.__id_atendimento = None

    def menu_procedimentos(self, id_atendimento):
        self.__id_atendimento = id_atendimento
        self._executar_menu(
            f'Procedimentos do atendimento #{id_atendimento}',
            ['Descrição', 'Custo', 'Profissional', 'Registro'],
            [30, 12, 26, 12],
            self.__linhas,
            [('Adicionar', self.__adicionar),
             ('Alterar', self.__alterar),
             ('Excluir', self.__excluir)],
        )

    def __procedimentos(self):
        return list(self.__controlador.listar_procedimentos_da_consulta(self.__id_atendimento))

    def __linhas(self):
        return [[p.descricao, f"R$ {p.custo:.2f}", p.profissional.nome, p.profissional.registro]
                for p in self.__procedimentos()]

    def __adicionar(self, indice):
        self._formulario(
            'Novo procedimento', CAMPOS, None,
            lambda d: self.__controlador.adicionar_procedimento_na_consulta(
                self.__id_atendimento, d['descricao'],
                self._converter_valor(d['custo'], 'custo'), d['registro']))

    def __alterar(self, indice):
        proc = self._selecionado(indice, self.__procedimentos())
        desc_atual = proc.descricao
        iniciais = {'descricao': proc.descricao, 'custo': f"{proc.custo:.2f}",
                    'registro': proc.profissional.registro}
        self._formulario(
            'Alterar procedimento', CAMPOS, iniciais,
            lambda d: self.__controlador.alterar_procedimento_da_consulta(
                self.__id_atendimento, desc_atual, d['descricao'],
                self._converter_valor(d['custo'], 'custo'), d['registro']))

    def __excluir(self, indice):
        proc = self._selecionado(indice, self.__procedimentos())
        if self.confirmar('Excluir procedimento', f"Excluir '{proc.descricao}'?"):
            self.__controlador.excluir_procedimento_da_consulta(
                self.__id_atendimento, proc.descricao)