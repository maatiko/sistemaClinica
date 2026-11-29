from tkinter import NO

from model import paciente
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
        self.__dao_paciente.add(paciente)
        return True

    def remover_paciente(self, cpf):
        
        if cpf is None or not cpf.strip():
            raise ValueError("CPF do paciente não informado.")
        paciente = self.__dao_paciente.get(cpf)
        if paciente is None:
            raise ValueError("O paciente não existe.")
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
            raise ValueError
        
        #falta a checagem se o cpf está em uso, porém precisaria de aplicar o DAO nos profissionais também
        #faço esse método quando fizer aplicar o DAO nos profissionais
        paciente_novo = Paciente(novo_nome,novo_cpf,novo_telefone,nova_data_nascimento)
        if paciente_novo.cpf == cpf_atual:
            self.__dao_paciente.update(cpf_atual, paciente_novo)
        elif paciente_novo.cpf != cpf_atual:
            self.__dao_paciente.remove(cpf_atual)
            self.__dao_paciente.add(paciente_novo)


        if self.__cpf_em_uso(novo_cpf, cpf_atual):
            raise ValueError("Já existe uma pessoa com esse CPF.")

        return True

    #lembrete: como vou ver o cpf em uso? teria que aplicar nos dois controladores e nos dois daos para funcionar
    #melhor aplicar quando tiver pronto o ProfissionalDAO
    #def __cpf_em_uso(self, cpf, cpf_atual=None):
     #   if cpf == cpf_atual:
      #      return False

       # if self.__sistema is not None:
        #    return self.__sistema.cpf_pessoa_em_uso(cpf)

   
    #mesma coisa, só aplico quando aplicar no outro também
   # def verificar_existencia_paciente(self, cpf_paciente):
       # if cpf_paciente is None or cpf_paciente.strip() == "":
       #     raise ValueError("CPF do paciente não informado.")

       # existe = any(
       #     paciente.cpf == cpf_paciente
       #     for paciente in self.__dao_paciente
       # )

       # if not existe:
        #    raise ValueError("Paciente não encontrado.")

       # return True

    def buscar_paciente_cpf(self, cpf):
        paciente = self.__dao_paciente.get(cpf)
        if paciente is None:
            raise ValueError
        return paciente
    

 