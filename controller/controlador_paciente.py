from exception.cpf_nao_encontrado import CpfNaoEncontradoException
from model.paciente import Paciente
from view.tela_paciente import TelaPaciente
from dao.dao_paciente import PacienteDAO

class ControladorPaciente:
    def __init__(self, controlador_sistema=None):
        self.__dao_paciente = PacienteDAO()
        self.__sistema = controlador_sistema
        self.__tela_paciente = TelaPaciente(self)

    def abrir_tela(self):
        self.__tela_paciente.menu_pacientes()

    def adicionar_paciente(self, nome, cpf, telefone, data_nascimento):
        
        if self.__cpf_em_uso(cpf):
            raise ValueError("Já existe uma pessoa com esse CPF.")

        paciente = Paciente(nome, cpf, telefone, data_nascimento)
        if paciente.verificar_idade() < 18:
            raise ValueError("Somente maiores de 18 anos podem se cadastrar no sistema.")
        self.__dao_paciente.add(paciente)
        return True

    def remover_paciente(self, cpf):
        
        if cpf is None or not cpf.strip():
            raise ValueError("CPF do paciente não informado.")
        paciente = self.__dao_paciente.get(cpf)
        if paciente is None:
            raise CpfNaoEncontradoException(cpf)
        self.__dao_paciente.remove(cpf)
        return True

    def mostrar_pacientes(self):
        return list(self.__dao_paciente.get_all())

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
        if nova_data_nascimento is None:
            raise ValueError("Data de nascimento não informada.")

        
        paciente_atual = self.__dao_paciente.get(cpf_atual)
        if paciente_atual is None:
            raise CpfNaoEncontradoException(cpf_atual)
        if self.__cpf_em_uso(novo_cpf,paciente_atual):
            raise ValueError("CPF já em uso")
        paciente_novo = Paciente(novo_nome,novo_cpf,novo_telefone,nova_data_nascimento)
        
        if paciente_novo.cpf == cpf_atual:
            self.__dao_paciente.update(cpf_atual, paciente_novo)
        elif paciente_novo.cpf != cpf_atual:
            self.__dao_paciente.remove(cpf_atual)
            self.__dao_paciente.add(paciente_novo)
        return True

    def __cpf_em_uso(self, cpf, pessoa_atual=None):
        return self.__sistema.cpf_pessoa_em_uso(cpf,pessoa_atual)

    def buscar_paciente_cpf(self, cpf):
        paciente = self.__dao_paciente.get(cpf)
        if paciente is None:
            raise CpfNaoEncontradoException(cpf)
        return paciente
    

 
