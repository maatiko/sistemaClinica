import FreeSimpleGUI as sg
from datetime import datetime


class TelaBase:
    def __init__(self):
        self.__window = None
        sg.theme('Reddit')

    @property
    def window(self):
        return self.__window

    def _criar_window(self, titulo, layout, **kwargs):
        self.close()
        self.__window = sg.Window(titulo, layout, finalize=True, **kwargs)

    def open(self, ao_fechar='-VOLTAR-'):
        """Exibe a tela e devolve (botão clicado, dicionário de valores).
        Se o usuário fechar pelo X, devolve `ao_fechar` como botão."""
        botao, valores = self.__window.read()
        if botao == sg.WINDOW_CLOSED:
            botao = ao_fechar
        return botao, valores

    def close(self):
        if self.__window is not None:
            self.__window.close()
            self.__window = None

    def show_message(self, titulo, mensagem):
        sg.popup(mensagem, title=titulo)

    def confirmar(self, titulo, mensagem):
        return sg.popup_yes_no(mensagem, title=titulo) == 'Yes'

    def pedir_texto(self, titulo, mensagem):
        """Devolve o texto digitado, ou None se o usuário cancelar."""
        return sg.popup_get_text(mensagem, title=titulo)

    def _executar_menu(self, titulo, cabecalhos, larguras, obter_linhas, acoes):
        botoes = [sg.Button(texto, key=f'-ACAO{i}-') for i, (texto, _) in enumerate(acoes)]
        botoes.append(sg.Button('Voltar', key='-VOLTAR-'))
        layout = [
            [sg.Text(titulo, font=('Helvetica', 18))],
            [sg.Table(values=obter_linhas(),
                      headings=cabecalhos,
                      key='-TABELA-',
                      col_widths=larguras,
                      auto_size_columns=False,
                      justification='left',
                      num_rows=12,
                      select_mode=sg.TABLE_SELECT_MODE_BROWSE)],
            botoes,
        ]
        self._criar_window(titulo, layout, modal=True)
        try:
            while True:
                botao, valores = self.open()
                if botao == '-VOLTAR-':
                    break
                if botao.startswith('-ACAO'):
                    funcao = acoes[int(botao[5:-1])][1]
                    selecionadas = valores['-TABELA-']
                    indice = selecionadas[0] if selecionadas else None
                    try:
                        funcao(indice)
                    except Exception as erro:
                        self.show_message('Atenção', str(erro) or 'Operação inválida.')
                    self.window['-TABELA-'].update(values=obter_linhas())
        finally:
            self.close()

    def _formulario(self, titulo, campos, valores, acao):
        valores = valores or {}
        while True:
            layout = [[sg.Text(titulo, font=('Helvetica', 16))]]
            for campo in campos:
                rotulo, chave = campo[0], campo[1]
                inicial = str(valores.get(chave, ''))
                if len(campo) > 2:
                    entrada = sg.Combo(campo[2], default_value=inicial, key=chave,
                                       readonly=True, size=(40, 1))
                else:
                    entrada = sg.InputText(inicial, key=chave, size=(42, 1))
                layout.append([sg.Text(rotulo, size=(24, 1)), entrada])
            layout.append([sg.Button('Salvar', key='-SALVAR-', bind_return_key=True),
                           sg.Button('Cancelar', key='-CANCELAR-')])
            janela = sg.Window(titulo, layout, modal=True, finalize=True)
            botao, dados = janela.read()
            janela.close()
            if botao != '-SALVAR-':
                return False
            dados = {chave: str(valor).strip() for chave, valor in dados.items()}
            valores = dados
            try:
                if any(not valor for valor in dados.values()):
                    raise ValueError('Preencha todos os campos.')
                acao(dados)
                return True
            except Exception as erro:
                self.show_message('Atenção', str(erro) or 'Dados inválidos.')

    @staticmethod
    def _selecionado(indice, objetos):
        objetos = list(objetos)
        if indice is None or indice >= len(objetos):
            raise ValueError('Selecione uma linha da tabela primeiro.')
        return objetos[indice]

    @staticmethod
    def _converter_data(texto):
        try:
            return datetime.strptime(texto.strip(), '%d/%m/%Y').date()
        except ValueError:
            raise ValueError('Data inválida. Use o formato DD/MM/AAAA.')

    @staticmethod
    def _converter_valor(texto, campo='valor'):
        try:
            return float(str(texto).strip().replace(',', '.'))
        except ValueError:
            raise ValueError(f'O {campo} deve ser um número válido.')
        