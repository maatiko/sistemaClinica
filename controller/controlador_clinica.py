from dao.dao_clinica import ClinicaDAO
from view.tela_clinica import TelaClinica
from model.clinica import Clinica
class ControladorClinica:
    def __init__(self):
        self.__dao_clinica = ClinicaDAO()
        self.__tela_clinica = TelaClinica(self)

    def abrir_tela(self):
        self.__tela_clinica.menu_clinica()

    def adicionar_clinica(self,nome,localizacao,descricao,horario_abertura,horario_fechamento):
        cod = self.__pegar_maior_cod()
        if self.buscar_clinica_nome(nome):
            raise ValueError("Já existe uma clínica com esse nome")
        clinica = Clinica(cod,nome,localizacao,descricao,horario_abertura,horario_fechamento)
        self.__dao_clinica.add(clinica)
        return True

    def excluir_clinica(self, nome_clinica):
        if nome_clinica is None or nome_clinica.strip() == "":
            raise ValueError("Clínica não informada.")
        
        clinica_encontrada = self.buscar_clinica_nome(nome_clinica)
        if clinica_encontrada is None:
            raise ValueError("Clínica não encontrada.")
        self.__dao_clinica.remove(clinica_encontrada.codigo)
        return True

    def listar_clinicas(self):
        return list(self.__dao_clinica.get_all())

    def alterar_dados_clinica(self, nome_atual, novo_nome, nova_localizacao,
                              nova_descricao, novo_horario_abertura,
                              novo_horario_fechamento):
        if nome_atual is None:
            raise ValueError("Clínica não informada.")

        clinica_atual = self.buscar_clinica_nome(nome_atual)
        if clinica_atual is None:
            raise ValueError("Não existe uma clinica com esse nome")
        elif novo_nome != nome_atual and self.buscar_clinica_nome(novo_nome):
            raise ValueError("Já existe uma clínica com esse nome.")
        clinica_nova = Clinica(clinica_atual.codigo,novo_nome,nova_localizacao,nova_descricao,novo_horario_abertura,novo_horario_fechamento)
        self.__dao_clinica.update(clinica_atual.codigo,clinica_nova)
        return True

    def buscar_clinica_nome(self,nome):
        for clinica in self.__dao_clinica.get_all():
            if clinica.nome == nome:
                return clinica
        return None
    
    def __pegar_maior_cod(self):
        cod = 0
        for clinica in self.__dao_clinica.get_all():
            if clinica.codigo > cod:
                cod = clinica.codigo
        return cod + 1
        