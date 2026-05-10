class Medico:

    def __init__(self, idMedico: int = None, nome: str = None):
        self.__idMedico = idMedico
        self.__nome = nome

    @property
    def idMedico(self):
        return self.__idMedico

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, nome):
        self.__nome = nome

    def __eq__(self, other):
        return self.__idMedico == other.idMedico

    def medico(self):
        return {
            'idMedico': self.__idMedico,
            'nome': self.__nome
        }

    @staticmethod
    def dict_to_object(data):
        return Medico(
            data['idMedico'],
            data['nome']
        )