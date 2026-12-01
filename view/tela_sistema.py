import FreeSimpleGUI as sg
from view.tela_base import TelaBase


class TelaSistema(TelaBase):

    def __init__(self, ControladorSistema):
        super().__init__()
        self.__sistema = ControladorSistema

    def init_components(self):
        botoes = [
            ('Menu das Clínicas', '1'),
            ('Menu de Pacientes', '2'),
            ('Menu de Profissionais', '3'),
            ('Menu de Tipos de Atendimento', '4'),
            ('Menu de Consultas', '5'),
            ('Menu de Pagamento', '6'),
            ('Menu de Relatórios', '7'),
        ]
        layout = [[sg.Text('Sistema de Gestão de Clínicas', font=('Helvetica', 20))]]
        layout += [[sg.Button(texto, key=chave, size=(32, 2))] for texto, chave in botoes]
        layout.append([sg.Button('Sair', key='0', size=(32, 1))])
        self._criar_window('Gestão de Clínicas', layout, element_justification='center')

    def iniciar(self):
        self.init_components()
        try:
            while True:
                botao, _ = self.open(ao_fechar='0')
                if botao == '0':
                    break
                self.__sistema.abrir_menu(botao)
        finally:
            self.close()