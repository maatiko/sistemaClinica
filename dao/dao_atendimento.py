from .dao import DAO
from model.atendimento import Atendimento

class AtendimentoDAO(DAO):
    def __init__(self):
        super().__init__("data\\clinicas.pkl")

    def add(self,atend:Atendimento):
            if(isinstance(atend,Atendimento) and atend is not None):
                super().add(atend.cpf,atend)
            else:
                raise TypeError()


    def get(self, cpf):
            if isinstance(cpf,str) and cpf is not None:
                return super().get(cpf)
            else:
                raise ValueError()
            
    def get_all(self):
        return super().get_all()
    
    def remove(self, cpf):
            if isinstance(cpf,str) and cpf is not None:
                paciente = super().get(cpf)
                if paciente is None:
                    raise ValueError()
                super().remove(cpf)
            else:
                raise ValueError()

    
    def update(self, cpf, paciente):
        if isinstance(cpf,str) and cpf is not None and isinstance(paciente,Atendimento) and paciente is not None:
            super().update(cpf, paciente)
        else:
            raise ValueError()
      