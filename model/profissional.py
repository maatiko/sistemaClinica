from model.pessoa import Pessoa

class Profissional(Pessoa):

    def __init__(self, nome, cpf, telefone,especialidade,registro):
        super().__init__(nome, cpf, telefone)
        self.__especialidade = especialidade
        self.__registro = registro
    
    @property
    def especialidade(self):
        return self.__especialidade
    
    @especialidade.setter
    def especialidade(self, nova_especialidade):
        if not isinstance(nova_especialidade,str) and len(nova_especialidade) < 2:
            raise ValueError("A especialidade precisa existir ou ser maior que 2 caracteres") 
        self.__especialidade = nova_especialidade
      

    @property
    def registro(self):
        return self.__registro
    
    @registro.setter
    def registro(self, novo_registro):
        if not isinstance(novo_registro,str) or len(novo_registro.strip()) < 2:
            raise ValueError("O registro precisa existir ou ser maior que 2 caracteres")
        self.__registro = novo_registro.strip()
    
    def verificar_tipo(self):
        return "Profissional"

    def __str__(self):
           return f"Dr(a). {self.nome} | CRM/Registro: {self.registro} | Especialidade: {self.especialidade}"