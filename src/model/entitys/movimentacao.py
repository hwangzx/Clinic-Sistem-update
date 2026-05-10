from datetime import datetime as dt

class Movimentacao:

    def __init__(self, idMedico: int, dataMovimeto: dt = dt.today()):
        self.__idMedico = idMedico
        self.__dataMovimeto = dataMovimeto
        self.__idPaciente = None
        self.__n_sala = None
        self.__quantidade = None

    def entrarQuantidade(self, idPaciente, quantidade, n_sala):
        self.__idPaciente = idPaciente
        self.__quantidade = quantidade
        self.__n_sala = n_sala

    def movimento(self):
        return {
            "dataMovimeto": self.__dataMovimeto,
            "idMedico": self.__idMedico,
            "idPaciente": self.__idPaciente,
            "n_sala": self.__n_sala,
            "quantidade": self.__quantidade
        }