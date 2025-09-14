import flet as ft

def main (page:ft.Page):
        
    def greet(e):
        name = name_textField.value
        age = age_textField.value
        major = major_textField.value
        output_text.value = f"Name: {name} \nAge:{age}\nMajor: {major}"
        page.update()

    page.window_center()
    page.verticle_aligment=ft.MainAxisAlignment.SPACE_EVENLY
    page.horizontal_alignment=ft.CrossAxisAlignment.CENTER

    #input#
    name_textField = ft.TextField(
        label ="Name",
        width=300
        )
    age_textField = ft.TextField(
        label ="Age",
        width=300
        )
    major_textField =  ft.TextField(
        label ="Major",
        width=300
        )

    submit_button =ft.ElevatedButton(
        text="SUBMIT",
        on_click=greet
    )
    output_text = ft.Text()


    
    page.add(
        name_textField,
        age_textField,
        major_textField,
        submit_button,
        output_text,
    )

ft.app(main)
