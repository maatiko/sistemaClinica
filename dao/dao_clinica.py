from .dao import DAO
from model.clinica import Clinica

class ClinicaDAO(DAO):
    def __init__(self):
        super().__init__("data\\clinicas.pkl")

    def add(self,clinica:Clinica):
            if(isinstance(clinica,Clinica) and clinica is not None):
                super().add(clinica.codigo,clinica)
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
                clinica = super().get(cod)
                if clinica is None:
                    raise ValueError()
                super().remove(cod)
            else:
                raise ValueError()

    
    def update(self, cod, clinica):
        if isinstance(cod,int) and cod is not None and isinstance(clinica,Clinica) and clinica is not None:
            super().update(cod, clinica)
        else:
            raise ValueError()
      