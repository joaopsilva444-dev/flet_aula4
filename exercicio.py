import flet as ft

def main(page: ft.Page):
    def mostrar_mensagem(e):
        page.add(ft.Text("Acima de todo odio e rancor que sinto pelo mundo e acima de todo amor que sinto por cada ser humano vivo, eu me odeio, Tive a existência mais fútil de todas E tive medo de existir com as minhas individualidades Mas amanhã o Sol nasce de novo, comigo aqui ou não Os pássaros vão cantar de manhã E no fim do dia o sol vai se pôr como sempre Então não se apeguem tanto a isso As coisas começam e acabam, vivem e morrem E existir é aceitar o início, mas aceitar ainda mais O fim..."))

    page.add(
        ft.Text("Eai, Meu nome é Kalledy!"),

        ft.Image(
            src="images/kalledy.jpg",
            height=200
        ),
        ft.Button(
            content="Nunca mais vou ser Clt...",
            on_click=mostrar_mensagem,
            bgcolor="yellow",
            color="white"
        )
    )
ft.app(main)