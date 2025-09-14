import flet as ft

def main(page: ft.Page):
    ### Functions
    def submit(e):
        days_avalible = 'Days Avalible\n'
        days_list = [monday_checkbox, tuesday_checkbox, wendsday_checkbox, thursday_checkbox, friday_checkbox]
        for day in days_list:
            if day.value == True:
                days_avalible += f'{day.label}\n'
        output_text.value = f'{days_avalible}'
        page.update()

    def clear(e):
        monday_checkbox = False
        tuesday_checkbox = False
        wendsday_checkbox = False
        thursday_checkbox = False
        friday_checkbox = False
        output_text = " "
        page.update()

    ### Page Setup
    page.title="Check Box"
    page.window.width=480
    page.window.height=800
    page.theme_mode="light"
    page.window.center()
    page.vertical_alignment=ft.MainAxisAlignment.SPACE_EVENLY
    page.horizontal_alignment=ft.CrossAxisAlignment.CENTER


    ### Header
    header_text=ft.Text(
        "Checkbox Example",
        color="red",
        size=30
    )

    checkbox_text = ft.Text('Choose Avalible Days')
    monday_checkbox = ft.Checkbox(label = 'Monday', value = False)
    tuesday_checkbox = ft.Checkbox(label = 'Tuesday', value = False)
    wendsday_checkbox = ft.Checkbox(label = 'Wendsday', value = False)
    thursday_checkbox = ft.Checkbox(label = 'Thursday', value = False)
    friday_checkbox = ft.Checkbox(label = 'Friday', value = False)
    
    checkbox_column = ft.Column(
        controls = [
            checkbox_text,
            monday_checkbox,
            tuesday_checkbox,
            wendsday_checkbox,
            thursday_checkbox,
            friday_checkbox
        ]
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
        checkbox_column,
        button_row,
        output_text
    )
    
ft.app(main)