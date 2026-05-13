from src.model.DAO.base_db import BaseDB

class Cadastro_DAO:

    def __init__(self):
        self.__conn = BaseDB("cadastro.json")

    def addCadastro(self, data: dict):
        try:
            self.__conn.save(data)
            return "Cadastro feito com sucesso !"
        except Exception as e:
            raise ValueError("Erro no momento de cadastrar no banco de dados", e)

    def lerCadastro(self):
        return self.__conn.read_list()

    def deletarCadastro(self, idCadastro):
        nova_lista = [cadastro for cadastro in self.lerCadastro() if cadastro ["id"] != idCadastro]
        if len (nova_lista) == len(self.lerCadastro()):
            raise ValueError ("Nenhum cadastro encontrado com esse ID")

        self.__conn.save_list(nova_lista)
        print("Cadastro deletado com sucesso !")

    def buscarPorID(self, id):
        try:
            cadastroEncontrado = [cadastro for cadastro in self.lerCadastro() if cadastro["id"] == id][0]
            return cadastroEncontrado
        except IndexError as e:
            raise ValueError("Cadastro não existe no sistema", e)