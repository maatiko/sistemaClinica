from .dao import DAO
from model.tipo_atendimento import TipoAtendimento 

class TipoAtendimentoDAO(DAO):
    def __init__(self):
        super().__init__("data\\tipo_antendimentos.pkl")

    def add(self,tipo:TipoAtendimento):
            if(isinstance(tipo,TipoAtendimento) and tipo is not None):
                super().add(tipo.codigo,tipo)
            else:
                raise TypeError()


    def get(self, cod):
            if isinstance(cod,int) and cod is not None:
                return super().get(cod)
            else:
                raise ValueError()
            
    def get_all(self):
        return super().get_all()
    
    def remove(self, cod):
            if isinstance(cod,int) and cod is not None:
                paciente = super().get(cod)
                if paciente is None:
                    raise ValueError()
                super().remove(cod)
            else:
                raise ValueError()

    
    def update(self, codigo, tipo):
        if isinstance(codigo,int) and codigo is not None and isinstance(tipo,TipoAtendimento) and tipo is not None:
            super().update(codigo, tipo)
        else:
            raise ValueError()
      