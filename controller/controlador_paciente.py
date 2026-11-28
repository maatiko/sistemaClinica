from model.paciente import Paciente
from view.tela_paciente import TelaPaciente

class ControladorPaciente:
    def __init__(self, controlador_sistema=None):
        self.__pacientes = []
        self.__sistema = controlador_sistema
        self.__tela_paciente = TelaPaciente(self)

    def abrir_tela(self):
        self.__tela_paciente.menu_pacientes()

    def adicionar_paciente(self, nome, cpf, telefone, data_nascimento):
        if self.__cpf_em_uso(cpf):
            raise ValueError("Já existe uma pessoa com esse CPF.")

        paciente = Paciente(nome, cpf, telefone, data_nascimento)
        self.__pacientes.append(paciente)
        return True

    def remover_paciente(self, cpf):
        if cpf is None or not cpf.strip():
            raise ValueError("CPF do paciente não informado.")

        paciente = next(
            (p for p in self.__pacientes if p.cpf == cpf),
            None
        )

        if paciente is None:
            raise ValueError("Paciente não encontrado.")

        self.__pacientes.remove(paciente)
        return True


    def mostrar_pacientes(self):
        return self.__pacientes

    def alterar_dados_paciente(
        self,
        cpf_atual,
        novo_nome,
        novo_cpf,
        novo_telefone,
        nova_data_nascimento
    ):
        if cpf_atual is None or not cpf_atual.strip():
            raise ValueError("CPF do paciente não informado.")

        paciente = next(
            (p for p in self.__pacientes if p.cpf == cpf_atual),
            None
        )

        if paciente is None:
            raise ValueError("Paciente não encontrado.")

        if self.__cpf_em_uso(novo_cpf, cpf_atual):
            raise ValueError("Já existe uma pessoa com esse CPF.")

        if nova_data_nascimento is None:
            raise ValueError("Data de nascimento não informada.")

        paciente.nome = novo_nome
        paciente.cpf = novo_cpf
        paciente.telefone = novo_telefone
        paciente.data_nascimento = nova_data_nascimento

        return True

    def __cpf_em_uso(self, cpf, cpf_atual=None):
        if cpf == cpf_atual:
            return False

        if self.__sistema is not None:
            return self.__sistema.cpf_pessoa_em_uso(cpf)

        return any(paciente.cpf == cpf for paciente in self.__pacientes)

    def verificar_existencia_paciente(self, cpf_paciente):
        if cpf_paciente is None or cpf_paciente.strip() == "":
            raise ValueError("CPF do paciente não informado.")

        existe = any(
            paciente.cpf == cpf_paciente
            for paciente in self.__pacientes
        )

        if not existe:
            raise ValueError("Paciente não encontrado.")

        return True

    def buscar_paciente_cpf(self, cpf):
        if not cpf:
            return None

        for paciente in self.__pacientes:
            if paciente.cpf == cpf:
                return paciente

        return None

 