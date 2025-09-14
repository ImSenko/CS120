import flet as ft

def main(page: ft.Page):
    ####Page Setup####
    page.title = "Project 1"
    page.window.width = 800
    page.window.height = 800
    page.theme_mode = "light"
    page.window.center()
    page.vertical_alignment = ft.MainAxisAlignment.SPACE_EVENLY
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    ####Form Header####
    header_text = ft.Text(
        "Enter the Length of Each Side of a Triangle:",
        color="BLUE",
        size=30
    )

    ####Output####
    output_text = ft.Text()

    ####Triangle Definitions####
    def type():
        try:
            Side1 = float(Side1_textfield.value)
            Side2 = float(Side2_textfield.value)
            Side3 = float(Side3_textfield.value)

            if Side1 <= 0 or Side2 <= 0 or Side3 <= 0:
                return "Lengths must be positive numbers."

            if Side1 == Side2 == Side3:
                return "Equilateral"
            elif Side1 == Side2 or Side2 == Side3 or Side1 == Side3:
                return "Isosceles"
            else:
                # Check if it can form a triangle
                if (Side1 != Side2 != Side3) or (Side1 != Side3 != Side2) or (Side2 != Side3 != Side1):
                    return "Scalene"
                else:
                    return "Not a real triangle"

        except ValueError:
            return 'Error: Input real numbers only.'

    ####Side 1####
    Side1_text = ft.Text("Side 1:")
    Side1_textfield = ft.TextField(width=300)
    Side1_row = ft.Row(
        controls=[Side1_text, Side1_textfield],
        alignment=ft.MainAxisAlignment.CENTER
    )

    ####Side 2####
    Side2_text = ft.Text("Side 2:")
    Side2_textfield = ft.TextField(width=300)
    Side2_row = ft.Row(
        controls=[Side2_text, Side2_textfield],
        alignment=ft.MainAxisAlignment.CENTER
    )

    ####Side 3####
    Side3_text = ft.Text("Side 3:")
    Side3_textfield = ft.TextField(width=300)
    Side3_row = ft.Row(
        controls=[Side3_text, Side3_textfield],
        alignment=ft.MainAxisAlignment.CENTER
    )

    ####Submit####
    def submit(e):
        output_text.value = type()
        page.update()

    ####Buttons####
    ####Submit Button####
    submit_button = ft.ElevatedButton(
        text="Triangle Type",
        on_click=submit
    )

    ####Clear####
    def clear(e):
        Side1_textfield.value = ""
        Side2_textfield.value = ""
        Side3_textfield.value = ""
        output_text.value = ""
        page.update()

    ####Clear Button####
    clear_button = ft.ElevatedButton(
        text="CLEAR",
        on_click=clear
    )

    button_row = ft.Row(
        controls=[submit_button, clear_button],
        alignment=ft.MainAxisAlignment.CENTER
    )

    ####Page Layout####
    page.add(
        header_text,
        Side1_row,
        Side2_row,
        Side3_row,
        button_row,
        output_text
    )

ft.app(main)