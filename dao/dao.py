from abc import ABC,abstractmethod
import pickle

class DAO(ABC):
    def __init__(self,datasource=""):
        self.__datasource = datasource
        self.__cache = {}
        try:
            self.__load()
        except FileNotFoundError:
            self.__dump()

    def __dump(self):
        pickle.dump(self.__cache,open(self.__datasource,'wb'))

    def __load(self):
        with open(self.__datasource, "rb") as arquivo:
            self.__cache = pickle.load(arquivo)

    def add(self,key,obj):
        self.__cache[key] = obj
        self.__dump()

    def get(self, key):
        try:
            return self.__cache[key]
        except KeyError:
            pass

    def remove(self,key):
        try:
            self.__cache.pop(key)
            self.__dump()
        except KeyError:
            pass

    def update(self, key, obj):
        if key not in self.__cache:
            raise KeyError(f"Não existe objeto com a chave {key}")
        self.__cache[key] = obj
        self.__dump()

    def get_all(self):
        return self.__cache.values()