from .dao import DAO
from model.pagamento import Pagamento

class PagamentoDAO(DAO):
    def __init__(self):
        super().__init__("data\\pagamentos.pkl")

    def add(self, pagamento: Pagamento):
        if isinstance(pagamento, Pagamento) and pagamento is not None:
            if pagamento.id_pagamento is None:
                ids_existentes = [
                    item.id_pagamento
                    for item in self.get_all()
                    if item.id_pagamento is not None
                ]
                pagamento.id_pagamento = max(ids_existentes, default=0) + 1

            if super().get(pagamento.id_pagamento) is not None:
                raise ValueError(
                    f"Já existe um pagamento com o ID {pagamento.id_pagamento}."
                )

            super().add(pagamento.id_pagamento, pagamento)
        else:
            raise TypeError()

    def get(self, id_pagamento):
        if isinstance(id_pagamento, bool) or not isinstance(id_pagamento, int):
            raise ValueError()
        return super().get(id_pagamento)

    def get_all(self):
        return super().get_all()

    def remove(self, id_pagamento):
        if isinstance(id_pagamento, bool) or not isinstance(id_pagamento, int):
            raise ValueError()
        pagamento = super().get(id_pagamento)
        if pagamento is None:
            raise ValueError()
        super().remove(id_pagamento)

    def update(self, id_pagamento, pagamento: Pagamento):
        if isinstance(id_pagamento, bool) or not isinstance(id_pagamento, int):
            raise ValueError()
        if isinstance(pagamento, Pagamento) and pagamento is not None:
            if pagamento.id_pagamento != id_pagamento:
                raise ValueError("O ID do pagamento não corresponde à chave informada.")
            super().update(id_pagamento, pagamento)
        else:
            raise ValueError()
