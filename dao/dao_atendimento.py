from .dao import DAO
from model.atendimento import Atendimento

class AtendimentoDAO(DAO):
    def __init__(self):
        super().__init__("data\\atendimentos.pkl")

    def add(self,atend:Atendimento):
            if(isinstance(atend,Atendimento) and atend is not None):
                super().add(atend.id_atendimento,atend)
            else:
                raise TypeError()


    def get(self, codigo):
            if isinstance(codigo,int) and codigo is not None:
                return super().get(codigo)
            else:
                raise ValueError()
            
    def get_all(self):
        return super().get_all()
    
    def remove(self, codigo):
            if isinstance(codigo,int) and codigo is not None:
                paciente = super().get(codigo)
                if paciente is None:
                    raise ValueError()
                super().remove(codigo)
            else:
                raise ValueError()

    
    def update(self, id, atendimento):
        if isinstance(id,int) and id is not None and isinstance(atendimento,Atendimento) and atendimento is not None:
            super().update(id, atendimento)
        else:
            raise ValueError()
      