from view.tela_base import TelaBase

CAMPOS = [
    ('Nome', 'nome'),
    ('Descrição', 'descricao'),
    ('Valor (R$)', 'valor'),
]


class TelaTipoAtendimento(TelaBase):

    def __init__(self, controlador_tipo_atendiemnto):
        super().__init__()
        self.__controlador = controlador_tipo_atendiemnto

    def menu_tipo_atendimento(self):
        self._executar_menu(
            'Tipos de Atendimento',
            ['Código', 'Nome', 'Descrição', 'Valor'],
            [8, 24, 40, 12],
            self.__linhas,
            [('Cadastrar', self.__cadastrar),
             ('Alterar', self.__alterar),
             ('Remover', self.__remover)],
        )

    def __linhas(self):
        return [[str(t.codigo), t.nome, t.descricao, f"R$ {t.valor:.2f}"]
                for t in self.__controlador.listar_tipo_atendimento()]

    def __cadastrar(self, indice):
        self._formulario(
            'Cadastro de tipo de atendimento', CAMPOS, None,
            lambda d: self.__controlador.adicionar_tipo_atendimento(
                d['nome'], d['descricao'], self._converter_valor(d['valor'])))

    def __alterar(self, indice):
        tipo = self._selecionado(indice, self.__controlador.listar_tipo_atendimento())
        nome_atual = tipo.nome
        iniciais = {'nome': tipo.nome, 'descricao': tipo.descricao, 'valor': f"{tipo.valor:.2f}"}
        self._formulario(
            'Alteração de tipo de atendimento', CAMPOS, iniciais,
            lambda d: self.__controlador.alterar_tipo_atendimento(
                nome_atual, d['nome'], d['descricao'], self._converter_valor(d['valor'])))

    def __remover(self, indice):
        tipo = self._selecionado(indice, self.__controlador.listar_tipo_atendimento())
        if self.confirmar('Remover tipo', f"Remover o tipo '{tipo.nome}'?"):
            self.__controlador.remover_tipo_atendimento(tipo.nome)
