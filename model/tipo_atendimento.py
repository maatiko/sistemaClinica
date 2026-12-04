from math import isfinite


class TipoAtendimento:
    def __init__(self, codigo: int, nome: str, descricao: str, valor: float):
        self.__codigo = codigo
        self.__nome = nome
        self.__descricao = descricao
        self.__valor = self.__validar_valor(valor)

    @staticmethod
    def __validar_valor(valor):
        if (
            isinstance(valor, (int, float))
            and not isinstance(valor, bool)
            and isfinite(valor)
            and valor >= 0
        ):
            return float(valor)
        raise ValueError("O valor do tipo de atendimento deve ser finito e não negativo.")

    @property
    def codigo(self):
        return self.__codigo

    @codigo.setter
    def codigo(self, novo_codigo):
        if isinstance(novo_codigo, int) and novo_codigo > 0:
            self.__codigo = novo_codigo
        else:
            raise ValueError("Isso não funciona como código de Tipo Atendimento.")

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, novo_nome):
        if isinstance(novo_nome, str) and novo_nome.strip():
            self.__nome = novo_nome
        else:
            raise ValueError("Isso não funciona como nome de Tipo Atendimento.")

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, nova_descricao):
        if isinstance(nova_descricao, str) and nova_descricao.strip():
            self.__descricao = nova_descricao
        else:
            raise ValueError("Isso não funciona como descrição de Tipo Atendimento.")

    @property
    def valor(self):
        return self.__valor

    @valor.setter
    def valor(self, novo_valor):
        self.__valor = self.__validar_valor(novo_valor)

    def __str__(self):
        return f"{self.__nome} | {self.__descricao} | R$ {self.__valor:.2f}"
