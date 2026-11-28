from datetime import datetime

class TelaPaciente:
    def __init__(self, controlador_paciente):
        self.__controlador = controlador_paciente

    def menu_pacientes(self):
        while True:
            print("\n--- MENU DE PACIENTES ---")
            print("1. Cadastrar Paciente")
            print("2. Remover Paciente")
            print("3. Alterar Dados do Paciente")
            print("4. Listar Pacientes")
            print("0. Voltar")

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self.cadastrar_paciente()
            elif opcao == "2":
                self.remover_paciente()
            elif opcao == "3":
                self.alterar_paciente()
            elif opcao == "4":
                self.listar_pacientes()
            elif opcao == "0":
                break
            else:
                print("Opção inválida! Tente novamente.")


    def cadastrar_paciente(self):
        print("\n--- CADASTRO DE PACIENTE ---")

        nome = input("Nome: ").strip()
        cpf = input("CPF (somente números): ").strip()
        telefone = input("Telefone (DDD + número): ").strip()

        while True:
            data_nascimento = input(
                "Data de nascimento (DD/MM/AAAA): "
            ).strip()

            try:
                data_convertida = datetime.strptime(
                    data_nascimento, "%d/%m/%Y"
                ).date()
                break
            except ValueError:
                print("Data inválida! Use o formato DD/MM/AAAA.")

        try:
            self.__controlador.adicionar_paciente(
                nome, cpf, telefone, data_convertida
            )
            print("Paciente cadastrado com sucesso!")
        except ValueError as e:
            print(f"Erro ao cadastrar paciente: {e}")

    def remover_paciente(self):
        print("\n--- REMOÇÃO DE PACIENTE ---")
        cpf = input("CPF do paciente: ").strip()

        try:
            self.__controlador.remover_paciente(cpf)
            print("Paciente removido com sucesso!")
        except ValueError as e:
            print(f"Erro ao remover paciente: {e}")

    def alterar_paciente(self):
        print("\n--- ALTERAÇÃO DE PACIENTE ---")

        cpf_atual = input("CPF atual do paciente: ").strip()
        novo_nome = input("Novo nome: ").strip()
        novo_cpf = input("Novo CPF (somente números): ").strip()
        novo_telefone = input(
            "Novo telefone (DDD + número): "
        ).strip()


        while True:
            data_nascimento = input(
                "Nova data de nascimento (DD/MM/AAAA): "
            ).strip()

            try:
                data_convertida = datetime.strptime(
                    data_nascimento, "%d/%m/%Y"
                ).date()
                break
            except ValueError:
                print("Data inválida! Use o formato DD/MM/AAAA.")

        try:
            self.__controlador.alterar_dados_paciente(
                cpf_atual,
                novo_nome,
                novo_cpf,
                novo_telefone,
                nova_data_nascimento=data_convertida
            )
            print("Dados do paciente alterados com sucesso!")
        except ValueError as e:
            print(f"Erro ao alterar paciente: {e}")

    def listar_pacientes(self):
        pacientes = self.__controlador.mostrar_pacientes()

        print("\n--- LISTA DE PACIENTES ---")

        if not pacientes:
            print("Nenhum paciente cadastrado.")
            return

        for paciente in pacientes:
            print(paciente)

    