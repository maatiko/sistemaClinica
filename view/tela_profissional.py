class TelaProfissional:
    def __init__(self, controlador_profissional):
        self.__controlador = controlador_profissional

    def menu_profissionais(self):
        while True:
            print("\n--- MENU DE PROFISSIONAIS ---")
            print("1. Cadastrar Profissional")
            print("2. Remover Profissional")
            print("3. Alterar Dados do Profissional")
            print("4. Listar Profissionais")
            print("0. Voltar")

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self.cadastrar_profissional()
            elif opcao == "2":
                self.remover_profissional()
            elif opcao == "3":
                self.alterar_profissional()
            elif opcao == "4":
                self.listar_profissionais()
            elif opcao == "0":
                break
            else:
                print("Opção inválida! Tente novamente.")


    def cadastrar_profissional(self):
        print("\n--- CADASTRO DE PROFISSIONAL ---")

        nome = input("Nome: ").strip()
        cpf = input("CPF (somente números): ").strip()
        telefone = input("Telefone (DDD + número): ").strip()
        especialidade = input("Especialidade: ").strip()
        registro = input("Registro profissional: ").strip()

        try:
            self.__controlador.adicionar_profissional(
                nome, cpf, telefone, especialidade, registro
            )
            print("Profissional cadastrado com sucesso!")
        except ValueError as e:
            print(f"Erro ao cadastrar profissional: {e}")

    def remover_profissional(self):
        print("\n--- REMOÇÃO DE PROFISSIONAL ---")
        cpf = input("CPF do profissional: ").strip()

        try:
            self.__controlador.remover_profissional(cpf)
            print("Profissional removido com sucesso!")
        except ValueError as e:
            print(f"Erro ao remover profissional: {e}")

    def alterar_profissional(self):
        print("\n--- ALTERAÇÃO DE PROFISSIONAL ---")

        cpf_atual = input("CPF atual do profissional: ").strip()
        novo_nome = input("Novo nome: ").strip()
        novo_cpf = input("Novo CPF (somente números): ").strip()
        novo_telefone = input(
            "Novo telefone (DDD + número): "
        ).strip()
        nova_especialidade = input("Nova especialidade: ").strip()
        novo_registro = input("Novo registro profissional: ").strip()

        try:
            self.__controlador.alterar_dados_profissional(
                cpf_atual,
                novo_nome,
                novo_cpf,
                novo_telefone,
                nova_especialidade=nova_especialidade,
                novo_registro=novo_registro
            )
            print("Dados do profissional alterados com sucesso!")
        except ValueError as e:
            print(f"Erro ao alterar profissional: {e}")

    def listar_profissionais(self):
        profissionais = self.__controlador.mostrar_profissionais()

        print("\n--- LISTA DE PROFISSIONAIS ---")

        if not profissionais:
            print("Nenhum profissional cadastrado.")
            return

        for profissional in profissionais:
            print(profissional)