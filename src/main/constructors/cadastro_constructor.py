from src.views.cadastro_View import CadastroView
from src.controller.cadastro_controller import CadastroController


def cadastro_constructor(page):

    view_cadastro = CadastroView(page)

    CadastroController(page, view_cadastro)

    return view_cadastro