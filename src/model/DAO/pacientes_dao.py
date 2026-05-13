from src.model.DAO.base_db import BaseDB

class Paciente_DAO:

    def __init__(self):
        self.__conn = BaseDB("paciente.json")

    def addPacientes(self, data: dict):
        try:
            self.__conn.save(data)
            return "Paciente salvo com sucesso !"
        except Exception as e:
            raise ValueError("Erro no momento de salvar paciente no banco de dados", e)

    def lerPacientes(self):
        return self.__conn.read_list()

    def deletarPaciente(self, idPaciente):
        nova_lista = [paciente for paciente in self.lerPacientes() if paciente ["id"] != idPaciente]
        if len (nova_lista) == len(self.lerPacientes()):
            raise ValueError ("Nenhum paciente encontrado com esse ID")

        self.__conn.save_list(nova_lista)
        print("Deletado com sucesso !")

    def buscarPorID(self, id):
        try:
            pacienteEncontrado = [paciente for paciente in self.lerPacientes() if paciente["id"] == id][0]
            return pacienteEncontrado
        except IndexError as e:
            raise ValueError("Paciente não existe no sistema", e)