from .dao import DAO
from model.atendimento import Atendimento

class AtendimentoDAO(DAO):
    def __init__(self):
        super().__init__("data\\atendimentos.pkl")

    def add(self,atend:Atendimento):
            if(isinstance(atend,Atendimento) and atend is not None):
                if (
                    isinstance(atend.id_atendimento, bool)
                    or not isinstance(atend.id_atendimento, int)
                    or atend.id_atendimento <= 0
                ):
                    raise ValueError("O ID do atendimento deve ser um inteiro positivo.")
                if super().get(atend.id_atendimento) is not None:
                    raise ValueError(f"Já existe um atendimento com ID {atend.id_atendimento}.")
                super().add(atend.id_atendimento,atend)
            else:
                raise TypeError()


    def get(self, codigo):
            if isinstance(codigo, int) and not isinstance(codigo, bool) and codigo > 0:
                return super().get(codigo)
            else:
                raise ValueError()
            
    def get_all(self):
        return super().get_all()
    
    def remove(self, codigo):
            if isinstance(codigo, int) and not isinstance(codigo, bool) and codigo > 0:
                atendimento = super().get(codigo)
                if atendimento is None:
                    raise ValueError()
                super().remove(codigo)
            else:
                raise ValueError()

    
    def update(self, id, atendimento):
        if (
            isinstance(id, int)
            and not isinstance(id, bool)
            and id > 0
            and isinstance(atendimento, Atendimento)
            and atendimento is not None
        ):
            if atendimento.id_atendimento != id:
                raise ValueError("O ID do objeto não corresponde à chave informada.")
            super().update(id, atendimento)
        else:
            raise ValueError()
      
