from .dao import DAO
from model.pagamento_dinheiro import PagamentoDinheiro

class PagamentoDinheiroDAO(DAO):
    def __init__(self):
        super().__init__("data\\tipo_antendimentos.pkl")

    def add(self,pag_d:PagamentoDinheiro):
            if(isinstance(pag_d,PagamentoDinheiro) and pag_d is not None):
                super().add(pag_d.cpf,pag_d)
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
      