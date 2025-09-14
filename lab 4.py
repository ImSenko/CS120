import flet as ft

def main(page: ft.Page):
    ### Functions
    def submit(e):
        name = f"Name: {name_textField.value}\n"
        age = f"Age: {age_textField.value}\n"
        major = f"Major: {major_dropdown.value}\n"
        year = f"Year: {year_radio.value}\n"
        output_text.value = f"{age}{major}{year}"
        page.update()

    def clear(e):
        name_textField.value = ""
        age_textField.value = ""
        major_dropdown.value = "Choose your color:"
        year_radio.value = False
        output_text.value = ""
        page.update()

    ### Page Setup
    page.title="Student Form"
    page.window.width=800
    page.window.height=800
    page.theme_mode="light"
    page.window.center()
    page.vertical_alignment=ft.MainAxisAlignment.SPACE_EVENLY
    page.horizontal_alignment=ft.CrossAxisAlignment.CENTER

    ### Header
    header_text=ft.Text(
        "Student Form",
        color="BLUE",
        size=30
    )

    ### Input
    # TextField
    name_text = ft.Text("Name")    
    name_textField = ft.TextField(width=300)
    name_row = ft.Row(
        controls=[name_text, name_textField],
        alignment=ft.MainAxisAlignment.CENTER
    )

    age_text = ft.Text("Age")    
    age_textField = ft.TextField(width=300)
    age_row = ft.Row(
        controls=[age_text, age_textField],
        alignment=ft.MainAxisAlignment.CENTER
    )

    # Dropdown
    major_dropdown=ft.Dropdown(
        hint_text="Select your Major:",
        width=300,
        options=[
            ft.dropdown.Option("Computer Science"),
            ft.dropdown.Option("Cyber Security"),
            ft.dropdown.Option("Computer Tech"),
            ft.dropdown.Option("Other")
        ]
    )

    # Radio
    year_radio_text=ft.Text(
        "Select your year:"
    )

    year_radio = ft.RadioGroup(content=ft.Column([
        ft.Radio(value="Freshman", label="Freshman"),
        ft.Radio(value="Sophomore", label="Sophomore"),
        ft.Radio(value="Junior", label="Junior"),
        ft.Radio(value="Senior", label="Senior"),
    ]))

    year_column=ft.Column(
        controls=[year_radio_text, year_radio]
    )

    year_row=ft.Row(
        spacing=80,
        controls=[major_dropdown, year_column],
        alignment=ft.MainAxisAlignment.CENTER
    )

    ### Button
    submit_button = ft.ElevatedButton(
        text="SUBMIT",
        on_click=submit
    )

    clear_button = ft.ElevatedButton(
        text="CLEAR",
        on_click=clear
    )

    button_row = ft.Row(
        controls=[submit_button, clear_button],
        alignment=ft.MainAxisAlignment.CENTER
    )
    ### Output
    output_text = ft.Text()

    ### Page Layout
    page.add(
        header_text,
        name_row,
        age_row,
        year_row,
        button_row,
        output_text
    )
    
ft.app(main)