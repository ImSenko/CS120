import flet as ft

def main(page: ft.Page):
    message = ft.Text("Hello world!")

    page.add(message)
ft.app(main)