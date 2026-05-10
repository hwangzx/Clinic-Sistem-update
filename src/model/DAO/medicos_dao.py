from src.model.DAO.base_db import BaseBD

class Medico_DAO:

    def __init__(self):
        self.__conn = BaseBD("medico.json")

    def addMedico(self, data: dict):
        try:
            self.__conn.save(data)
            return "Medico salvo com sucesso !"
        except Exception as e:
             raise ValueError("Erro no momento de salvar medico no banco de dados", e)

    def lerMedico(self):
        return self.__conn.readList()

    def deletarMedico(self, idMedico):
        nova_lista = [medico for medico in self.lerMedico() if medico["id"] != idMedico]
        if len(nova_lista) == len(self.lerMedico()):
            raise ValueError("Nenhum médico encontrado !")

        self.__conn.saveList(nova_lista)
        print("Deletado com sucesso !")

    def buscarPorID(self, id):
        try:
            medicoEncontrado = [medico for medico in self.lerMedico() if medico["id"] == id][0]
            return medicoEncontrado
        except:
            raise ValueError("Médico não existe no sistema")