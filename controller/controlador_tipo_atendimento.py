from view.tela_tipo_atendimento import TelaTipoAtendimento
from model.tipo_atendimento import TipoAtendimento
from dao.dao_tipo_atendimento import TipoAtendimentoDAO
class ControladorTipoAtendimento:
    def __init__(self):
        self.__dao_tipos_atendimento = TipoAtendimentoDAO()
        self.__tela = TelaTipoAtendimento(self)
    
    def abrir_tela(self):
        self.__tela.menu_tipo_atendimento()

    def adicionar_tipo_atendimento(self, nome, descricao, valor):
        
        if self.buscar_tipo_atendimento(nome):
            raise ValueError("Esse tipo de atendimento com esse nome já foi cadastrado.")
        
        novo_tipo = TipoAtendimento(self.__pegar_maior_cod(), nome, descricao, valor)
        self.__dao_tipos_atendimento.add(novo_tipo)
        return True

    def buscar_tipo_atendimento(self, nome):
        if isinstance(nome, str):
            for tipo in self.__dao_tipos_atendimento.get_all():
                if tipo.nome.strip().casefold() == nome.strip().casefold():
                    return tipo
            return None
        else:
            return None

    def buscar_tipo_atendimento_por_codigo(self, codigo):
        if not isinstance(codigo, int) or codigo <= 0:
            return None
        return self.__dao_tipos_atendimento.get(codigo)
                  
    def remover_tipo_atendimento(self, nome):
        
        if nome is None :
            raise ValueError("")
        
        tipo = self.buscar_tipo_atendimento(nome)
        if tipo is None:
            raise ValueError("Não existe esse Tipo de Atendimento.")
       
        self.__dao_tipos_atendimento.remove(tipo.codigo)
        return True

    def alterar_tipo_atendimento(self, nome_atual, novo_nome, nova_descricao, novo_valor):
        
        tipo_atual = self.buscar_tipo_atendimento(nome_atual)
        
        if tipo_atual is None:
            raise ValueError("Não existe esse tipo de Atendimento.")
        if (novo_nome.strip().casefold() != tipo_atual.nome.strip().casefold()and self.buscar_tipo_atendimento(novo_nome) is not None):
            raise ValueError(f"O Tipo de Atendimento {novo_nome} já está cadastrado.")
        
        tipo_novo = TipoAtendimento(tipo_atual.codigo,novo_nome,nova_descricao,novo_valor)
  
        self.__dao_tipos_atendimento.update(tipo_atual.codigo,tipo_novo)
        return True

    def listar_tipo_atendimento(self):
        return list(self.__dao_tipos_atendimento.get_all())

    def __pegar_maior_cod(self):
            cod = 0
            for clinica in self.__dao_tipos_atendimento.get_all():
                if clinica.codigo > cod:
                    cod = clinica.codigo
            return cod + 1
   

       
