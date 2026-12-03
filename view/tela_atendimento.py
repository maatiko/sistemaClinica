from view.tela_base import TelaBase
from view.tela_procedimento import TelaProcedimento

CAMPOS_AGENDAR = [
    ('Nome da clínica', 'clinica'),
    ('CPF do paciente', 'cpf'),
    ('Registro do profissional', 'registro'),
    ('Tipo de consulta', 'tipo'),
    ('Data (DD/MM/AAAA)', 'data'),
    ('Horário de início (HH:MM)', 'inicio'),
    ('Horário de fim (HH:MM)', 'fim'),
]

CAMPOS_REAGENDAR = [
    ('Nova data (DD/MM/AAAA)', 'data'),
    ('Novo horário de início (HH:MM)', 'inicio'),
    ('Novo horário de fim (HH:MM)', 'fim'),
]


class TelaAtendimento(TelaBase):

    def __init__(self, controlador_atend):
        super().__init__()
        self.__controlador = controlador_atend
        self.__tela_procedimento = TelaProcedimento(controlador_atend)

    def menu_consulta(self):
        self._executar_menu(
            'Consultas',
            ['ID', 'Data', 'Início', 'Fim', 'Clínica', 'Paciente', 'Profissional', 'Tipo', 'Total'],
            [5, 11, 7, 7, 18, 20, 20, 16, 11],
            self.__linhas,
            [('Agendar', self.__agendar),
             ('Alterar', self.__alterar),
             ('Excluir', self.__excluir),
             ('Procedimentos', self.__procedimentos)],
        )

    def __linhas(self):
        return [[str(c.id_atendimento), c.data, c.horario, c.horario_fim, c.clinica.nome,
                 c.paciente.nome, c.profissional.nome, c.tipo.nome, f"R$ {c.valor_total:.2f}"]
                for c in self.__controlador.listar_consultas()]

    def __agendar(self, indice):
        tipos = self.__controlador.listar_tipos_atendimento()
        if not tipos:
            self.show_message('Agendamento', 'Cadastre um tipo de atendimento antes de agendar uma consulta.')
            return

        opcoes_tipo = {tipo.nome: tipo.codigo for tipo in tipos}
        campos = (
            CAMPOS_AGENDAR[:3]
            + [('Tipo de consulta', 'tipo', list(opcoes_tipo))]
            + CAMPOS_AGENDAR[4:]
        )

        def acao(d):
            if d['tipo'] not in opcoes_tipo:
                raise ValueError('Selecione um tipo de atendimento válido.')
            codigo_tipo = opcoes_tipo[d['tipo']]
            id_atendimento = self.__controlador.agendar_consulta(
                d['clinica'], d['cpf'], d['registro'], codigo_tipo,
                d['data'], d['inicio'], d['fim'])
            self.show_message('Agendamento', f'Atendimento agendado com sucesso. ID: {id_atendimento}')
        self._formulario('Agendar consulta', campos, None, acao)

    def __alterar(self, indice):
        consulta = self._selecionado(indice, self.__controlador.listar_consultas())
        iniciais = {'data': consulta.data, 'inicio': consulta.horario, 'fim': consulta.horario_fim}
        self._formulario(
            f'Reagendar atendimento #{consulta.id_atendimento}', CAMPOS_REAGENDAR, iniciais,
            lambda d: self.__controlador.alterar_dados_consulta(
                consulta.id_atendimento, d['data'], d['inicio'], d['fim']))

    def __excluir(self, indice):
        consulta = self._selecionado(indice, self.__controlador.listar_consultas())
        if self.confirmar('Excluir consulta', f"Excluir o atendimento #{consulta.id_atendimento}?"):
            self.__controlador.excluir_consulta(consulta.id_atendimento)

    def __procedimentos(self, indice):
        consulta = self._selecionado(indice, self.__controlador.listar_consultas())
        self.__tela_procedimento.menu_procedimentos(consulta.id_atendimento)
