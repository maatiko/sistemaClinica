from exception.cpf_nao_encontrado import CpfNaoEncontradoException
from model.profissional import Profissional
from view.tela_profissional import TelaProfissional
from dao.dao_profissional import ProfissionalDAO
class ControladorProfissional:
    def __init__(self, controlador_sistema):
        self.__dao_profissionais = ProfissionalDAO()
        self.__sistema = controlador_sistema
        self.__tela_profissional = TelaProfissional(self)

    def abrir_tela(self):
        self.__tela_profissional.menu_profissionais()

    def adicionar_profissional(self, nome, cpf, telefone, especialidade, registro):
        if self.__cpf_em_uso(cpf):
            raise ValueError("Já existe uma pessoa com esse CPF.")
        if self.__registro_em_uso(registro):
            raise ValueError("Já existe um profissional com esse registro")
        profissional = Profissional( nome, cpf, telefone, especialidade, registro )
        self.__dao_profissionais.add(profissional)
        return True

    def remover_profissional(self, cpf):
        if cpf is None or not cpf.strip():
            raise ValueError("CPF do profissional não informado.")

        profissional = self.__dao_profissionais.get(cpf)
        if profissional is None:
            raise CpfNaoEncontradoException(cpf)
        self.__dao_profissionais.remove(cpf)
        return True
    
    def mostrar_profissionais(self):
        return list(self.__dao_profissionais.get_all())

    def buscar_profissional_registro(self, registro):
        for profissional in self.__dao_profissionais.get_all():
            if profissional.registro == registro:
                return profissional
        return None

    def alterar_dados_profissional(
        self,
        cpf_atual,
        novo_nome,
        novo_cpf,
        novo_telefone,
        nova_especialidade,
        novo_registro
    ):
        if cpf_atual is None or not cpf_atual.strip():
            raise ValueError("CPF do profissional não informado.")
        
        profissional_atual = self.__dao_profissionais.get(cpf_atual)
        if profissional_atual is None:
            raise CpfNaoEncontradoException(cpf_atual)
        
        if nova_especialidade is None or novo_registro is None:
            raise ValueError("Especialidade e registro são obrigatórios.")
      
        if self.__cpf_em_uso(novo_cpf, profissional_atual):
            raise ValueError("Já existe uma pessoa com esse CPF.")
        
        if self.__registro_em_uso(novo_registro,profissional_atual):
            raise ValueError("Registro já utilizado")

        profissional_novo = Profissional(novo_nome,novo_cpf,novo_telefone,nova_especialidade,novo_registro)
        
        if novo_cpf == cpf_atual:
            self.__dao_profissionais.update(cpf_atual,profissional_novo)
        elif profissional_novo.cpf != cpf_atual:
            self.__dao_profissionais.remove(cpf_atual)
            self.__dao_profissionais.add(profissional_novo)
        
        return True

    def __cpf_em_uso(self, cpf, pessoa_atual=None):
        return self.__sistema.cpf_pessoa_em_uso(cpf,pessoa_atual)

    def __registro_em_uso(self, registro, profissional_atual=None):
        return any(profissional.registro == registro
            and profissional is not profissional_atual
            for profissional in self.__dao_profissionais.get_all())

        
