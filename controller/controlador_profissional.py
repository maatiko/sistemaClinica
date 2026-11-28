from model.profissional import Profissional
from view.tela_profissional import TelaProfissional

class ControladorProfissional:
    def __init__(self, controlador_sistema):
        self.__profissionais = []
        self.__sistema = controlador_sistema
        self.__tela_profissional = TelaProfissional(self)

    def abrir_tela(self):
        self.__tela_profissional.menu_profissionais()

    def adicionar_profissional(
        self, nome, cpf, telefone, especialidade, registro
    ):
        if self.__cpf_em_uso(cpf):
            raise ValueError("Já existe uma pessoa com esse CPF.")

        profissional = Profissional(
            nome, cpf, telefone, especialidade, registro
        )
        self.__profissionais.append(profissional)
        return True

    def remover_profissional(self, cpf):
        if cpf is None or not cpf.strip():
            raise ValueError("CPF do profissional não informado.")

        profissional = next(
            (p for p in self.__profissionais if p.cpf == cpf),
            None
        )

        if profissional is None:
            raise ValueError("Profissional não encontrado.")

        self.__profissionais.remove(profissional)
        return True



    def mostrar_profissionais(self):
        return self.__profissionais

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

        profissional = next(
            (p for p in self.__profissionais if p.cpf == cpf_atual),
            None
        )

        if profissional is None:
            raise ValueError("Profissional não encontrado.")

        if self.__cpf_em_uso(novo_cpf, cpf_atual):
            raise ValueError("Já existe uma pessoa com esse CPF.")

        if nova_especialidade is None or novo_registro is None:
            raise ValueError(
                "Especialidade e registro são obrigatórios."
            )

        profissional.nome = novo_nome
        profissional.cpf = novo_cpf
        profissional.telefone = novo_telefone
        profissional.especialidade = nova_especialidade
        profissional.registro = novo_registro

        return True

    def __cpf_em_uso(self, cpf, cpf_atual=None):
        if cpf == cpf_atual:
            return False

        if self.__sistema is not None:
            return self.__sistema.cpf_pessoa_em_uso(cpf)

        return any(
            profissional.cpf == cpf
            for profissional in self.__profissionais
        )


    def verificar_existencia_profissional(self, cpf_profissional):
        if (
            cpf_profissional is None
            or cpf_profissional.strip() == ""
        ):
            raise ValueError(
                "CPF do profissional não informado."
            )

        existe = any(
            profissional.cpf == cpf_profissional
            for profissional in self.__profissionais
        )

        if not existe:
            raise ValueError("Profissional não encontrado.")

        return True

    def buscar_profissional_registro(self, registro):
        if not registro:
            return None

        for profissional in self.__profissionais:
            if profissional.registro == registro:
                return profissional

        return None