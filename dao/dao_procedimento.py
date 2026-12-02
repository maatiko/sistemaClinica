from .dao import DAO
from model.procedimento import Procedimento

class ProcedimentoDAO(DAO):
    def __init__(self):
        super().__init__("data\\tipo_procedimentos.pkl")

    def add(self,proc:Procedimento):
            if(isinstance(proc,Procedimento) and proc is not None):
                super().add(proc.cpf,proc)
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

    
    def update(self, codigo, proc):
        if isinstance(codigo,int) and codigo is not None and isinstance(proc,Procedimento) and proc is not None:
            super().update(codigo, proc)
        else:
            raise ValueError()
      