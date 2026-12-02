import FreeSimpleGUI as sg
from view.tela_base import TelaBase

FORMAS = {
    '-R_DINHEIRO-': '-COL_DINHEIRO-',
    '-R_CARTAO-': '-COL_CARTAO-',
    '-R_PIX-': '-COL_PIX-',
}


class TelaPagamento(TelaBase):

    def __init__(self, controlador_pagamento):
        super().__init__()
        self.__controlador = controlador_pagamento
        self.__filtro_cpf = None

    def menu_pagamento(self):
        self.__filtro_cpf = None
        self._executar_menu(
            'Pagamentos',
            ['Atendimento', 'Paciente', 'Valor', 'Data', 'Forma'],
            [12, 24, 12, 16, 40],
            self.__linhas,
            [('Registrar pagamento', self.__registrar),
             ('Consultar saldo', self.__consultar_saldo),
             ('Buscar por CPF', self.__buscar_por_cpf),
             ('Mostrar todos', self.__mostrar_todos)],
        )

    def __pagamentos(self):
        if self.__filtro_cpf:
            return self.__controlador.buscar_por_cpf(self.__filtro_cpf)
        return self.__controlador.listar_pagamentos()

    def __linhas(self):
        linhas = []
        for pag in self.__pagamentos():
            data = (pag.data_pagamento.strftime('%d/%m/%Y %H:%M')
                    if hasattr(pag.data_pagamento, 'strftime') else str(pag.data_pagamento))
            linhas.append([f"#{pag.consulta.id_atendimento}", pag.consulta.paciente.nome,
                           f"R$ {pag.valor_pago:.2f}", data, pag.descricao_detalhada()])
        return linhas

    def __buscar_por_cpf(self, indice):
        cpf = self.pedir_texto('Buscar por CPF', 'CPF do paciente:')
        if cpf is not None:
            self.__filtro_cpf = cpf.strip() or None

    def __mostrar_todos(self, indice):
        self.__filtro_cpf = None

    @staticmethod
    def __texto_resumo(resumo):
        situacao = 'QUITADO' if resumo['quitado'] else 'em aberto'
        return (f"Atendimento #{resumo['id_atendimento']}\n"
                f"Paciente: {resumo['paciente_nome']} (CPF: {resumo['paciente_cpf']})\n"
                f"Valor total: R$ {resumo['valor_total']:.2f}\n"
                f"Total pago: R$ {resumo['total_pago']:.2f}\n"
                f"Valor restante: R$ {resumo['valor_restante']:.2f} ({situacao})")

    def __consultar_saldo(self, indice):
        id_atendimento = self.pedir_texto('Consultar saldo', 'ID do atendimento:')
        if id_atendimento is None:
            return
        resumo = self.__controlador.obter_resumo_financeiro_consulta(id_atendimento.strip())
        self.show_message('Saldo do atendimento', self.__texto_resumo(resumo))

    def __registrar(self, indice):
        id_atendimento = self.pedir_texto('Registrar pagamento', 'ID do atendimento:')
        if id_atendimento is None:
            return
        id_atendimento = id_atendimento.strip()
        resumo = self.__controlador.obter_resumo_financeiro_consulta(id_atendimento)
        if resumo['quitado']:
            self.show_message('Pagamento', 'Esta consulta já está totalmente quitada!')
            return
        self.__formulario_pagamento(id_atendimento, resumo)

    def __formulario_pagamento(self, id_atendimento, resumo):
        rotulo = (22, 1)
        dinheiro = [[sg.Text('Quantia entregue (R$)', size=rotulo),
                     sg.InputText(key='-QUANTIA-', size=(20, 1))]]
        cartao = [
            [sg.Text('Número do cartão', size=rotulo), sg.InputText(key='-NUMCARTAO-', size=(26, 1))],
            [sg.Text('Bandeira', size=rotulo), sg.InputText(key='-BANDEIRA-', size=(26, 1))],
            [sg.Text('Parcelas', size=rotulo), sg.InputText('1', key='-PARCELAS-', size=(6, 1))],
        ]
        pix = [[sg.Text('CPF do pagador', size=rotulo),
                sg.InputText(key='-CPF_PAGADOR-', size=(20, 1))]]
        layout = [
            [sg.Text('Registrar pagamento', font=('Helvetica', 16))],
            [sg.Text(self.__texto_resumo(resumo), size=(70, 5))],
            [sg.Text('Valor a pagar (R$)', size=rotulo), sg.InputText(key='-VALOR-', size=(20, 1))],
            [sg.Text('Data (DD/MM/AAAA)', size=rotulo), sg.InputText(key='-DATA-', size=(20, 1)),
             sg.Text('(vazio = hoje)')],
            [sg.Text('Forma de pagamento', size=rotulo),
             sg.Radio('Dinheiro', 'FORMA', default=True, key='-R_DINHEIRO-', enable_events=True),
             sg.Radio('Cartão de Crédito', 'FORMA', key='-R_CARTAO-', enable_events=True),
             sg.Radio('PIX', 'FORMA', key='-R_PIX-', enable_events=True)],
            [sg.pin(sg.Column(dinheiro, key='-COL_DINHEIRO-', visible=True))],
            [sg.pin(sg.Column(cartao, key='-COL_CARTAO-', visible=False))],
            [sg.pin(sg.Column(pix, key='-COL_PIX-', visible=False))],
            [sg.Button('Registrar', key='-SALVAR-'), sg.Button('Cancelar', key='-CANCELAR-')],
        ]
        janela = sg.Window('Registrar pagamento', layout, modal=True, finalize=True)
        try:
            while True:
                botao, v = janela.read()
                if botao in (sg.WINDOW_CLOSED, '-CANCELAR-'):
                    return
                if botao in FORMAS:
                    for radio, coluna in FORMAS.items():
                        janela[coluna].update(visible=bool(v.get(radio)))
                    continue
                if botao == '-SALVAR-':
                    try:
                        pagamento = self.__enviar(id_atendimento, v)
                    except Exception as erro:
                        self.show_message('Atenção', str(erro) or 'Dados inválidos.')
                        continue
                    novo = self.__controlador.obter_resumo_financeiro_consulta(id_atendimento)
                    self.show_message(
                        'Pagamento registrado',
                        f"Valor pago: R$ {pagamento.valor_pago:.2f} | "
                        f"Forma: {pagamento.descricao_detalhada()}\n"
                        f"Novo valor restante: R$ {novo['valor_restante']:.2f}")
                    return
        finally:
            janela.close()

    def __enviar(self, id_atendimento, v):
        valor = self._converter_valor(v['-VALOR-'], 'valor do pagamento')
        data = str(v['-DATA-']).strip() or None
        if v['-R_DINHEIRO-']:
            tipo = '1'
            quantia = str(v['-QUANTIA-']).strip()
            dados = {'quantia_recebida':
                     self._converter_valor(quantia, 'valor entregue') if quantia else valor}
        elif v['-R_CARTAO-']:
            tipo = '2'
            try:
                parcelas = int(str(v['-PARCELAS-']).strip() or '1')
            except ValueError:
                raise ValueError('O número de parcelas deve ser um inteiro.')
            dados = {'numero_cartao': str(v['-NUMCARTAO-']).strip(),
                     'bandeira': str(v['-BANDEIRA-']).strip(),
                     'parcelas': parcelas}
        else:
            tipo = '3'
            dados = {'cpf_pagador': str(v['-CPF_PAGADOR-']).strip()}
        return self.__controlador.processar_pagamento(
            id_atendimento, valor, tipo, dados, data_pagamento=data)