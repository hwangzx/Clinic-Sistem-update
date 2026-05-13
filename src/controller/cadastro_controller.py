from src.model.entitys.cadastro import Cadastro
from src.model.DAO.cadastro_dao import Cadastro_DAO
from src.infraestrutura.services.geradorID import Gerador_ID
from src.views.cadastro_View import CadastroView
from flet import *

class CadastroController:

    def __init__(self, page, tela: CadastroView):
        self.dao = Cadastro_DAO()
        self.page = page
        self.tela = tela
        tela.btn_Cadastro_Paciente.on_click = self.handleAddCadastro
        self.listar_cadastro()

    def listar_cadastro(self) -> None:
        self.tela.lista_cadastro = self.dao.lerCadastro()
        self.tela.tabelaPaciente.rows.clear()

        for cadastro in self.dao.lerCadastro():
            linha=DataRow(
                cells=[
                    DataCell(Text(cadastro["id"])),
                    DataCell(Text(cadastro["nome"])),
                    DataCell(Text(cadastro["email"])),
                    DataCell(Text(cadastro["cpf"])),
                    DataCell(Text(cadastro["data_nascimento"])),
                    DataCell(Text(cadastro["sexo"])),
                ]
            )
            self.tela.tabelaPaciente.rows.append(linha)
        self.page.update()

    def buscarCadastroID(self, id: int):
        try:
            return self.dao.buscarPorID(id)
        except Exception as e:
            return e

    def handleAddCadastro(self):
        p = Cadastro(Gerador_ID("cadastro.json", "id").id_gerado,
            self.tela.nomePaciente.value,
            self.tela.emailPaciente.value,
            self.tela.sexoPaciente.value,
            self.tela.cpfPaciente.value,
            self.tela.data_de_nascimentoPaciente.value
        )

        try:
            self.dao.addCadastro(p.cadastroDict())

            self.tela.nomePaciente.value = ""
            self.tela.emailPaciente.value = ""
            self.tela.cpfPaciente.value = ""
            self.tela.data_de_nascimentoPaciente.value = ""
            self.tela.sexoPaciente.value = ""

            self.tela.nomePaciente.update()
            self.tela.emailPaciente.update()
            self.tela.cpfPaciente.update()
            self.tela.data_de_nascimentoPaciente.update()
            self.tela.sexoPaciente.update()

            self.listar_cadastro()

        except Exception as e:
            print(e)
