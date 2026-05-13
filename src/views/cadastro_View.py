from flet import *

configBtn = {
    ResponsiveRowBreakpoint.XS: 10,
    ResponsiveRowBreakpoint.SM: 6,
    ResponsiveRowBreakpoint.LG: 3
}

class CadastroView(View):

    def __init__(self, page):
        super().__init__()
        self.route = "/"
        self.expand = True

        page.title = "Sistema Clínica Simples"
        page.window.height = 1100
        page.window.width = 850
        page.bgcolor = "#E6F4F5"
        page.padding = 0
        page.spacing = 0

        btn1 = ElevatedButton(
            "Dashboard",
            icon=Icons.DASHBOARD,
            color="Black",
            bgcolor="#FFFFFF",
            height=55,
            width=212
        )

        btn2 = ElevatedButton(
            "Pacientes",
            icon=Icons.PEOPLE,
            color="Black",
            bgcolor="#FFFFFF",
            height=55,
            width=212
        )

        btn3 = ElevatedButton(
            "Agendamentos",
            icon=Icons.CALENDAR_TODAY_OUTLINED,
            color="Black",
            bgcolor="#FFFFFF",
            height=55,
            width=212
        )

        sidebar = Container(
            bgcolor="#FFFFFF",
            padding=20,
            width=250,
            shadow=BoxShadow(blur_radius=30, color="Grey"),
            content=Column(
                expand=True,
                controls=[
                    Row([
                        Icon(Icons.LOCAL_HOSPITAL, color="Black"),
                        Text(
                            "Medical Clinic",
                            color="Black",
                            size=20,
                            weight=FontWeight.BOLD
                        )
                    ]),
                    Container(height=20),
                    btn1,
                    btn2,
                    btn3
                ]
            )
        )

        pesquisa = TextField(
            icon=Icons.SEARCH,
            label="Pesquisar",
            label_style=TextStyle(color="Black"),
            color="Black",
            bgcolor="#E6F4F5",
            width=363,
            height=56,
            border_radius=10
        )

        caixa_superior = Container(
            bgcolor="#FFFFFF",
            padding=20,
            content=Row(
                controls=[pesquisa],
                alignment=MainAxisAlignment.SPACE_BETWEEN
            )
        )

        def card(texto, valor, cor):
            return Container(
                content=Column([
                    Text(
                        texto,
                        color="Black",
                        size=18,
                        weight=FontWeight.BOLD
                    ),
                    Text(
                        valor,
                        size=11,
                        color="Black"
                    )
                ]),
                bgcolor=cor,
                padding=15,
                border_radius=10,
                width=200,
                height=200,
            )

        cards = Row(
            spacing=10,
            controls=[
                card("Total de\nPacientes:", "", "#D1EAEA"),
                card("Próxima\nConsultas:", "", "#D1EAEA"),
                card("Total de\nAgendamentos:", "", "#F2D1C2"),
                card("Total Fila de\nEspera:", "", "#F2D1C2"),
            ]
        )

        fila_espera = Container(
            bgcolor="White",
            padding=15,
            border_radius=15,
            width=200,
            height=230,
            content=Column([
                Row([
                    Text(
                        "Fila de Espera",
                        color="Black",
                        weight=FontWeight.BOLD
                    ),
                    Icon(Icons.MORE_HORIZ)
                ], spacing=50),

                Container(
                    bgcolor="#E6F4F5",
                    padding=10,
                    border_radius=10,
                    content=Row([
                        Icon(Icons.PERSON),
                        Text(
                            "Alguém",
                            color="Black",
                            size=11
                        )
                    ])
                ),

                ElevatedButton(
                    "Mais",
                    color="Black",
                    bgcolor="#639BA3"
                )
            ])
        )

        self.nomePaciente = TextField(
            label="Nome",
            label_style=TextStyle(color="Black"),
            color="Black",
            expand=True
        )

        self.data_de_nascimentoPaciente = TextField(
            label="Data de Nascimento",
            label_style=TextStyle(color="Black"),
            color="Black",
            width=250
        )

        self.sexoPaciente = Dropdown(
            label="Sexo",
            label_style=TextStyle(color="Black"),
            color="Black",
            width=150,
            options=[
                dropdown.Option("Masculino"),
                dropdown.Option("Feminino")
            ]
        )

        self.emailPaciente = TextField(
            label="Email",
            label_style=TextStyle(color="Black"),
            color="Black",
            expand=True
        )

        self.cpfPaciente = TextField(
            label="CPF",
            label_style=TextStyle(color="Black"),
            color="Black",
            width=200
        )

        self.btn_Cadastro_Paciente = ElevatedButton(
            "Salvar",
            bgcolor="#639BA3",
            color="Black"
        )

        btn_cancelar = ElevatedButton(
            "Cancelar",
            bgcolor="#FFFFFF",
            color="Black"
        )

        formulario = Container(
            bgcolor="White",
            padding=20,
            border_radius=15,
            height=220,
            content=Column([
                Text(
                    "Cadastro Rápido",
                    weight=FontWeight.BOLD,
                    color="Black",
                    size=18
                ),

                Row([
                    self.nomePaciente,
                    self.data_de_nascimentoPaciente,
                    self.sexoPaciente
                ]),

                Row([
                    self.emailPaciente,
                    self.cpfPaciente,
                    btn_cancelar,
                    self.btn_Cadastro_Paciente
                ])
            ])
        )

        self.tabelaPaciente = DataTable(
            columns=[
                DataColumn(label=Text("ID")),
                DataColumn(label=Text("Nome")),
                DataColumn(label=Text("Email")),
                DataColumn(label=Text("CPF")),
                DataColumn(label=Text("Sexo")),
                DataColumn(label=Text("Data de Nascimento"))
            ],
            rows=[]
        )

        tabela_container = Container(
            bgcolor="White",
            padding=20,
            border_radius=15,
            content=Column([
                Text(
                    "Pacientes Cadastrados",
                    size=20,
                    weight=FontWeight.BOLD,
                    color="Black"
                ),
                self.tabelaPaciente
            ])
        )

        conteudo_meio = Row(
            alignment=MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                Container(
                    content=cards,
                    bgcolor="White",
                    padding=15,
                    border_radius=15
                ),
                fila_espera
            ]
        )

        coluna_principal = Column(
            expand=True,
            spacing=20,
            controls=[
                Text(
                    "Dashboard",
                    size=28,
                    color="Black",
                    weight=FontWeight.BOLD
                ),

                conteudo_meio,
                formulario,
                tabela_container
            ]
        )

        conteudo_direita = Column(
            expand=True,
            spacing=20,
            controls=[
                caixa_superior,
                Container(
                    padding=15,
                    content=coluna_principal
                )
            ]
        )

        layout = Row(
            expand=True,
            spacing=0,
            controls=[
                sidebar,
                conteudo_direita
            ]
        )

        self.controls.append(layout)