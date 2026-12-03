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
        
        nome_normalizado = nome.strip().casefold()
        nome_duplicado = any(
            tipo.nome.strip().casefold() == nome_normalizado
            for tipo in self.listar_tipo_atendimento()
        )
        if nome_duplicado:
            raise ValueError("Esse tipo de atendimento com esse nome já foi cadastrado.")
        
        novo_tipo = TipoAtendimento(self.__pegar_maior_cod(), nome, descricao, valor)
        self.__dao_tipos_atendimento.add(novo_tipo)
        return True

    def buscar_tipo_atendimento_por_codigo(self, codigo):
        if isinstance(codigo, bool) or not isinstance(codigo, int) or codigo <= 0:
            return None
        return self.__dao_tipos_atendimento.get(codigo)
                  
    def remover_tipo_atendimento(self, codigo):
        tipo = self.buscar_tipo_atendimento_por_codigo(codigo)
        if tipo is None:
            raise ValueError(f"Tipo de atendimento com código '{codigo}' não encontrado.")
       
        self.__dao_tipos_atendimento.remove(tipo.codigo)
        return True

    def alterar_tipo_atendimento(self, codigo, novo_nome, nova_descricao, novo_valor):
        
        tipo_atual = self.buscar_tipo_atendimento_por_codigo(codigo)
        
        if tipo_atual is None:
            raise ValueError(f"Tipo de atendimento com código '{codigo}' não encontrado.")
        nome_normalizado = novo_nome.strip().casefold()
        nome_duplicado = any(
            tipo.codigo != tipo_atual.codigo
            and tipo.nome.strip().casefold() == nome_normalizado
            for tipo in self.listar_tipo_atendimento()
        )
        if nome_normalizado != tipo_atual.nome.strip().casefold() and nome_duplicado:
            raise ValueError(f"O Tipo de Atendimento {novo_nome} já está cadastrado.")
        
        tipo_novo = TipoAtendimento(tipo_atual.codigo,novo_nome,nova_descricao,novo_valor)
  
        self.__dao_tipos_atendimento.update(tipo_atual.codigo,tipo_novo)
        return True

    def listar_tipo_atendimento(self):
        return list(self.__dao_tipos_atendimento.get_all())

    def __pegar_maior_cod(self):
        maior_codigo = max(
            (tipo.codigo for tipo in self.__dao_tipos_atendimento.get_all()),
            default=0,
        )
        return maior_codigo + 1
   

       
