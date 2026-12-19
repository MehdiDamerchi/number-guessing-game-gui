import flet as ft 

from config import SUCCESS, CYAN, ROSE

def Keypad(bg_color, text_color, add_number, process_guess, remove_number):    
    def create_number_button(number, bg_color, text_color):
        return ft.Container(
            content=ft.Button(
                str(number),
                expand=True,
                style=ft.ButtonStyle(
                    text_style=ft.TextStyle(
                        size=20,
                        weight=ft.FontWeight.BOLD
                    ),
                    bgcolor=bg_color,
                    color=text_color,
                    shape=ft.RoundedRectangleBorder(radius=12),
                    padding=ft.Padding.symmetric(vertical=40),
                ),
                on_click=lambda e: add_number(number),
            ),
            expand=True,
            border_radius=12,
            shadow=ft.BoxShadow(
                blur_radius=5,
                spread_radius=0,
                color=CYAN,
                offset=ft.Offset(0, 0),
            ),
        )

    keypad = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        create_number_button(n, bg_color, text_color)
                        for n in [1, 2, 3]
                    ],
                    spacing=10,
                ),
                ft.Row(
                    controls=[
                        create_number_button(n, bg_color, text_color)
                        for n in [4, 5, 6]
                    ],
                    spacing=10,
                ),
                ft.Row(
                    controls=[
                        create_number_button(n, bg_color, text_color)
                        for n in [7, 8, 9]
                    ],
                    spacing=10,
                ),
                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Button(
                                icon=ft.Icons.DONE,
                                expand=True,
                                on_click=process_guess,
                                style=ft.ButtonStyle(
                                    icon_size=30,
                                    icon_color=SUCCESS,
                                    padding=ft.Padding.symmetric(vertical=40),
                                    shape=ft.RoundedRectangleBorder(radius=12),
                                ),
                            ),
                            expand=True,
                            border_radius=12,
                            shadow=ft.BoxShadow(
                                blur_radius=5,
                                spread_radius=0,
                                color=SUCCESS,
                                offset=ft.Offset(0, 0),
                            ),
                        ),
                        create_number_button(0, bg_color, text_color),
                        ft.Container(
                            content=ft.Button(
                                icon=ft.Icons.BACKSPACE_OUTLINED,
                                expand=True,
                                on_click=remove_number,
                                style=ft.ButtonStyle(
                                    icon_size=30,
                                    icon_color=text_color,
                                    padding=ft.Padding.symmetric(vertical=40),
                                    shape=ft.RoundedRectangleBorder(radius=12),
                                ),
                            ),
                            expand=True,
                            border_radius=12,
                            shadow=ft.BoxShadow(
                                blur_radius=5,
                                spread_radius=0,
                                color=ROSE,
                                offset=ft.Offset(0, 0),
                            ),
                        ),
                    ],
                    spacing=10,
                ),
            ],
            spacing=10,
        ),
        margin=ft.Margin.only(top=20)
    
    )
    
    return keypad