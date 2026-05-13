class Cadastro:

    def __init__(self, idPaciente: int, nome: str, email: str,sexo: str, cpf: str, data_nascimento:str):
        self.__idPaciente = idPaciente
        self.__nome = nome
        self.__email = email
        self.__sexo = sexo
        self.__cpf = cpf
        self.__data_nascimento = data_nascimento

    @property
    def idPaciente(self):
        return self.__idPaciente

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, nome):
        self.__nome = nome

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, email):
        self.__email = email

    @property
    def sexo(self):
        return self.__sexo

    @property
    def cpf(self):
        return self.__cpf

    @property
    def data_nascimento(self):
        return  self.__data_nascimento

    def __eq__(self, other):
        return self.__idPaciente == other.idPaciente

    def cadastroDict(self):
        return {
            "id":self.__idPaciente,
            "nome": self.__nome,
            "email": self.__email,
            "sexo": self.__sexo,
            "cpf": self.__cpf,
            "data_nascimento": self.__data_nascimento
        }

    @staticmethod
    def dict_to_object(data):
        return Cadastro(
            data["id"],
            data["nome"],
            data["email"],
            data["sexo"],
            data["cpf"],
            data["data_nascimento"]
        )