from .dao import DAO
from model.tipo_atendimento import TipoAtendimento 

class TipoAtendimentoDAO(DAO):
    def __init__(self):
        super().__init__("data\\tipo_antendimentos.pkl")

    def add(self,tipo:TipoAtendimento):
            if(isinstance(tipo,TipoAtendimento) and tipo is not None):
                super().add(tipo.cpf,tipo)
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
        if isinstance(cpf,str) and cpf is not None and isinstance(paciente,Paciente) and paciente is not None:
            super().update(cpf, paciente)
        else:
            raise ValueError()
      