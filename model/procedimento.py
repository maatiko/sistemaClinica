from math import isfinite


class Procedimento:
    def __init__(self,codigo, descricao,custo:float,profissional):
        self.__codigo = codigo
        self.__descricao = descricao
        self.__custo = custo
        self.__profissional = profissional
   
    @property
    def codigo(self):
        return self.__codigo
    
    @codigo.setter
    def codigo(self, novo_codigo):
        if isinstance(novo_codigo, int) and not isinstance(novo_codigo, bool) and novo_codigo > 0:
            self.__codigo = novo_codigo
        else:
            raise ValueError("O código do procedimento deve ser um inteiro positivo.")

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, nova_descricao):
        if isinstance(nova_descricao, str) and nova_descricao.strip():
            self.__descricao = nova_descricao
        else:
            raise ValueError("A descrição do procedimento é obrigatória.")

    @property
    def custo(self):
        return self.__custo

    @custo.setter
    def custo(self, novo_custo):
        if (
            isinstance(novo_custo, (int, float))
            and not isinstance(novo_custo, bool)
            and isfinite(novo_custo)
            and novo_custo > 0
        ):
            self.__custo = float(novo_custo)
        else:
            raise ValueError("O custo do procedimento deve ser numérico e maior que zero.")

    @property
    def profissional(self):
        return self.__profissional

    @profissional.setter
    def profissional(self, novo_profissional):
        if novo_profissional is None:
            raise ValueError("Profissional inválido.")
        self.__profissional = novo_profissional

    def __str__(self):
        return f"Procedimento: {self.__descricao} | Custo: R$ {self.__custo:.2f} | Profissional: {self.__profissional.nome}"
