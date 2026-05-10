from src.model.erros.erro_value import ErroValue, ErroNomeNegativo

class Nome:

    def __init__(self, nome: str):
        self.__nome = nome

    def validarNome(self):
        if isinstance(self.__nome, str):
            if self.__nome == str:
                return self.__nome
            else:
                raise ErroNomeNegativo("Digite um nome válido")
        else:
            raise ErroValue("Você não digitou um nome válido")