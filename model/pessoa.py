from abc import ABC, abstractmethod
class Pessoa(ABC):
    def __init__(self, nome, cpf, telefone):
        self.__nome = self.__validar_nome(nome)
        self.__cpf = self.__validar_cpf(cpf)
        self.__telefone = self.__validar_telefone(telefone)

    @staticmethod
    def __validar_nome(nome):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome é obrigatório.")
        nome = nome.strip()
        if len(nome) < 2 or not any(letra.isalpha() for letra in nome):
            raise ValueError("Nome inválido. Digite um nome com letras.")
        return nome

    @staticmethod
    def __validar_cpf(cpf):
        if not isinstance(cpf, str) or not cpf.strip():
            raise ValueError("O CPF é obrigatório.")
        cpf = cpf.strip()
        if not cpf.isdigit() or len(cpf) != 11:
            raise ValueError("CPF inválido. Digite os 11 números do CPF.")
        return cpf

    @staticmethod
    def __validar_telefone(telefone):
        if not isinstance(telefone, str) or not telefone.strip():
            raise ValueError("O telefone é obrigatório.")
        telefone = telefone.strip()
        if not telefone.isdigit() or len(telefone) not in (10, 11):
            raise ValueError(
                "Telefone inválido. Digite DDD e número com 10 ou 11 dígitos."
            )
        return telefone

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, novo_nome):
        self.__nome = self.__validar_nome(novo_nome)

    @property
    def cpf(self):
        return self.__cpf

    @cpf.setter
    def cpf(self, novo_cpf):
        self.__cpf = self.__validar_cpf(novo_cpf)

    @property
    def telefone(self):
        return self.__telefone

    @telefone.setter
    def telefone(self, novo_telefone):
        self.__telefone = self.__validar_telefone(novo_telefone)

    @abstractmethod
    def verificar_tipo(self):
        pass
