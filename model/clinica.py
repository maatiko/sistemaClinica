from datetime import datetime


class Clinica:

    def __init__(self,codigo, nome,localizacao,descricao,horario_abertura,horario_fechamento):
        self.__codigo = codigo
        self.__nome = nome
        self.__localizacao = localizacao
        self.__descricao = descricao
        abertura = self.__normalizar_horario(horario_abertura)
        fechamento = self.__normalizar_horario(horario_fechamento)
        self.__validar_expediente(abertura, fechamento)
        self.__horario_abertura = abertura
        self.__horario_fechamento = fechamento

    @property
    def codigo(self):
            return self.__codigo
        
    @codigo.setter
    def codigo(self, novo_cod):
            if isinstance(novo_cod,int) and (novo_cod) > 0:
                self.__codigo = novo_cod
    
    @property
    def nome(self):
        return self.__nome
    
    @nome.setter
    def nome(self, novo_nome):
        if isinstance(novo_nome,str) and len(novo_nome) > 1:
            self.__nome = novo_nome

    @property
    def localizacao(self):
        return self.__localizacao
    
    @localizacao.setter
    def localizacao(self, nova_localizacao):
        if isinstance(nova_localizacao,str) and len(nova_localizacao) > 1:
            self.__localizacao = nova_localizacao

    @property
    def descricao(self):
        return self.__descricao
    
    @descricao.setter
    def descricao(self, nova_descricao):
        if isinstance(nova_descricao,str) and len(nova_descricao) > 1:
            self.__descricao = nova_descricao

    @property
    def horario_abertura(self):
        return self.__horario_abertura
    
    @horario_abertura.setter
    def horario_abertura(self, novo_horario_funcionamento):
        abertura = self.__normalizar_horario(novo_horario_funcionamento)
        fechamento_atual = getattr(self, "_Clinica__horario_fechamento", None)
        if fechamento_atual is not None:
            self.__validar_expediente(abertura, fechamento_atual)
        self.__horario_abertura = abertura
        
    @property
    def horario_fechamento(self):
        return self.__horario_fechamento
    
    @horario_fechamento.setter
    def horario_fechamento(self, novo_horario_fechamento):
        fechamento = self.__normalizar_horario(novo_horario_fechamento)
        abertura_atual = getattr(self, "_Clinica__horario_abertura", None)
        if abertura_atual is not None:
            self.__validar_expediente(abertura_atual, fechamento)
        self.__horario_fechamento = fechamento

    @staticmethod
    def __normalizar_horario(horario):
        if not isinstance(horario, str):
            raise ValueError("Horário inválido. Use o formato HH:MM.")
        try:
            return datetime.strptime(horario, "%H:%M").strftime("%H:%M")
        except ValueError:
            raise ValueError("Horário inválido. Use o formato HH:MM.")

    @staticmethod
    def __validar_expediente(abertura, fechamento):
        abertura = datetime.strptime(abertura, "%H:%M").time()
        fechamento = datetime.strptime(fechamento, "%H:%M").time()
        if abertura >= fechamento:
            raise ValueError("O horário de abertura deve ser anterior ao horário de fechamento.")

    def __str__(self):
        return f"Clínica: {self.__nome} | Cidade: {self.__localizacao} | Descrição: {self.__descricao} | Abertura: {self.__horario_abertura} | Fechamento: {self.__horario_fechamento}"
