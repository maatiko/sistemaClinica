import FreeSimpleGUI as sg
from view.tela_base import TelaBase


class TelaRelatorio(TelaBase):

    def __init__(self, controlador_relatorio):
        super().__init__()
        self.__controlador = controlador_relatorio

    def init_components(self):
        layout = [
            [sg.Text('Módulo de Relatórios', font=('Helvetica', 18))],
            [sg.Button('Consultas e Clínicas', key='-REL_CONSULTAS-'),
             sg.Button('Procedimentos', key='-REL_PROCEDIMENTOS-'),
             sg.Button('Voltar', key='-VOLTAR-')],
            [sg.Multiline('Escolha um relatório.', key='-SAIDA-', size=(90, 14),
                          disabled=True, font=('Courier', 10))],
        ]
        self._criar_window('Relatórios', layout, modal=True)

    def menu_relatorio(self):
        self.init_components()
        try:
            while True:
                botao, _ = self.open()
                if botao == '-VOLTAR-':
                    break
                try:
                    if botao == '-REL_CONSULTAS-':
                        texto = self.__relatorio_consultas()
                    elif botao == '-REL_PROCEDIMENTOS-':
                        texto = self.__relatorio_procedimentos()
                    else:
                        continue
                except Exception as erro:
                    texto = f'Erro ao gerar o relatório: {erro}'
                self.window['-SAIDA-'].update(texto)
        finally:
            self.close()

    @staticmethod
    def __linha_consulta(titulo, c):
        return (f"{titulo}: Atendimento #{c.id_atendimento} | R$ {c.valor_total:.2f} | "
                f"Paciente: {c.paciente.nome} | Data: {c.data} | "
                f"Horário: {c.horario} às {c.horario_fim}")

    def __relatorio_consultas(self):
        dados = self.__controlador.gerar_relatorio_consulta()
        top = dados.get('clinica_com_mais_atendimentos')
        cara = dados.get('consulta_mais_cara')
        barata = dados.get('consulta_mais_barata')
        if not top and not cara and not barata:
            return 'Nenhuma consulta registrada no sistema para gerar relatórios.'
        linhas = ['RELATÓRIO DE CONSULTAS', '=' * 60]
        if top:
            nome = top['clinica'].nome if hasattr(top['clinica'], 'nome') else top['clinica']
            linhas.append(f"Clínica líder em atendimentos: {nome} "
                          f"({top['quantidade_atendimentos']} atendimento(s))")
        if cara:
            linhas.append(self.__linha_consulta('Mais caro', cara))
        if barata:
            linhas.append(self.__linha_consulta('Mais barato', barata))
        return '\n'.join(linhas)

    def __relatorio_procedimentos(self):
        dados = self.__controlador.gerar_relatorio_procedimento()
        popular = dados.get('procedimento_mais_popular')
        caro = dados.get('procedimento_mais_caro')
        barato = dados.get('procedimento_mais_barato')
        if not popular and not caro and not barato:
            return 'Nenhum procedimento registrado em consultas para gerar relatórios.'
        linhas = ['RELATÓRIO DE PROCEDIMENTOS', '=' * 60]
        if popular:
            linhas.append(f"Mais realizado: {popular['descricao']} ({popular['quantidade']} vez(es))")
        if caro:
            linhas.append(f"Mais caro: {caro.descricao} - R$ {caro.custo:.2f} "
                          f"(Dr(a). {caro.profissional.nome})")
        if barato:
            linhas.append(f"Mais barato: {barato.descricao} - R$ {barato.custo:.2f} "
                          f"(Dr(a). {barato.profissional.nome})")
        return '\n'.join(linhas)