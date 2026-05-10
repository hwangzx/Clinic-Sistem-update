class Quantidade:

    def __init__(self, idPaciente: int, quantidade: int):
        self.__idPaciente = idPaciente
        self.__quantidade = quantidade

    @property
    def idPaciente(self):
        return self.__idPaciente

    @property
    def quantidade(self):
        return self.__quantidade

    def __eq__(self, other):
        return self.__idPaciente == other.idPaciente

    def addPaciente(self, quantidade: int):
        self.__quantidade += quantidade

    def removerPaciente(self, quantidade: int):
        self.__quantidade -= quantidade

    def total(self):
        return {
            "idPaciente": self.__idPaciente,
            "quantidade": self.__quantidade
        }