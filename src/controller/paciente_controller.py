from src.model.entitys.paciente import Paciente
from src.model.DAO.pacientes_dao import Paciente_DAO
from src.infraestrutura.services.geradorID import Gerador_ID
from src.views.paciente_view import PacienteView


class PacienteController:

    def __init__(self, page, tela: PacienteView):
        self.dao = Paciente_DAO()
        self.page = page
        self.tela = tela
        self.tela.btn_cadastrar.on_click = self.handle_add_paciente
        self.listar_pacientes()

    def listar_pacientes(self) -> None:
        self.tela.lista_pacientes = self.dao.lerPacientes()

        lista_container = []
        for paciente in self.tela.lista_pacientes:
            card = self.tela.criar_card_paciente(paciente)
            delete_button = card.content.controls[1].controls[1]
            delete_button.on_click = lambda e, paciente_id=paciente["id"]: self.handle_delete_paciente(paciente_id)
            lista_container.append(card)

        self.tela.controls[0].content.controls[3].content.controls = lista_container
        self.page.update()

    def buscar_paciente_id(self, id: int):
        try:
            return self.dao.buscarPorID(id)
        except Exception as e:
            return e

    def handle_add_paciente(self):
        p = Paciente(
            Gerador_ID("paciente.json", "id").id_gerado,
            self.tela.input_nome.value,
            self.tela.input_data_nascimento.value,
            self.tela.input_telefone.value
        )

        try:
            self.dao.addPacientes(p.to_dict())
            self.tela.input_nome.value = ""
            self.tela.input_data_nascimento.value = ""
            self.tela.input_telefone.value = ""
            self.tela.input_nome.update()
            self.tela.input_data_nascimento.update()
            self.tela.input_telefone.update()
            self.listar_pacientes()
        except Exception as e:
            print(e)

    def handle_delete_paciente(self, id_paciente: int):
        try:
            self.dao.deletarPaciente(id_paciente)
            self.listar_pacientes()
        except Exception as e:
            print(e)
