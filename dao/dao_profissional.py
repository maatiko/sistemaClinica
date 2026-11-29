from .dao import DAO
from model.profissional import Profissional

class ProfissionalDAO(DAO):
    def __init__(self):
        super().__init__("data\\profissionais.pkl")

    def add(self,prof:Profissional):
            if(isinstance(prof,Profissional) and prof is not None):
                super().add(prof.cpf,prof)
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

    def update(self, cpf, prof):
        if isinstance(cpf,str) and cpf is not None and isinstance(prof,Profissional) and prof is not None:
            super().update(cpf, prof)
        else:
            raise ValueError()
      