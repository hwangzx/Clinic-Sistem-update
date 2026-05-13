from src.model.DAO.base_db import BaseDB

class Quantidade(BaseDB):

    def __init__(self):
        super().__init__("quantidade.json")

    def lerQuantidade(self):
        return self.read_list()

    def add_novo_paciente_quantidade(self, data):
        self.save(data)
        print("Add com sucesso o paciente ao total !")

    def somar_paciente_quantidade(self, idPaciente, quantidade: int):
        linha, paciente = [(index, paciente) for index, paciente in enumerate(self.lerQuantidade()) if paciente ["id"] == idPaciente][0]
        paciente["quantidade"] += quantidade
        novaLista = self.lerQuantidade()
        novaLista[linha] = paciente

        self.save_list(novaLista)

    def decrementar_paciente_estoque(self, idPaciente, quantidade: int):
        linha, paciente = [(index, paciente) for index, paciente in enumerate(self.lerQuantidade()) if paciente ["id"] == idPaciente][0]
        paciente["quantidade"] -= quantidade
        novaLista = self.lerQuantidade()
        novaLista[linha] = paciente

        self.save_list(novaLista)

    def buscar_por_idPaciente_quantidade(self, id):
        try:
            pacienteEncontrado = [paciente for paciente in self.lerQuantidade() if paciente["id"] == id][0]
            return pacienteEncontrado
        except IndexError as e:
            raise ValueError("Paciente não existe no sistema", e)