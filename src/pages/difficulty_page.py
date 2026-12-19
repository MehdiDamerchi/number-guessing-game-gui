import flet as ft
from components.button import create_game_button
from components.level_section import Card
from config import PURPLE, PINK, TEXT_PRIMARY, EASY



def DifficultyPage(page: ft.Page, navigate, m_level=EASY): 
    selected_difficulty = m_level

    def on_difficulty_change(level_name):
        nonlocal selected_difficulty
        selected_difficulty = level_name

    def continue_btn_onclick(e):
        navigate("/game", level=selected_difficulty)

    def back_btn_onclick(e):
        navigate("/")


    continue_button = create_game_button(
        text="CONTINUE",
        icon=ft.Icons.PLAY_ARROW,
        text_color=TEXT_PRIMARY,
        color=PURPLE,
        on_click=continue_btn_onclick
        )
    back_button = ft.Container(
                    content=ft.OutlinedButton(
                                icon=ft.Icon(
                                    ft.Icons.ARROW_BACK,
                                    color=PINK
                                ),
                                on_click=back_btn_onclick,
                                style=ft.ButtonStyle(
                                    side=ft.BorderSide(
                                        width=1.5,
                                        color=PINK,
                                    ),
                                ),
                            ),
                )

    Logo = ft.Text(
            "SELECT DIFFICULTY",
            size=42,
            color=PINK,
            weight=ft.FontWeight.BOLD,
            style=ft.TextStyle(
                shadow=ft.BoxShadow(
                    blur_radius=30,
                    color=PINK,
                    offset=ft.Offset(0, 0),
                ),
            ),
        )

    card_section = Card(on_level_change=on_difficulty_change)
    page_content = ft.Container(
        expand=True,
        content=ft.Column(
                    controls=[
                        ft.Container(
                            content=ft.Row(controls=[back_button]),
                            padding=ft.Padding.only(top=20, left=20)
                        ),
                        ft.Container(
                            content=ft.Column(
                                controls=[
                                    ft.Column(
                                        controls=[
                                            Logo,
                                            ft.Text(
                                                "Choose your challenge",
                                                size=22,
                                            ),
                                        ],
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        
                                    ),
                                    ft.Container(expand=True),
                                    ft.Column(
                                        controls=[
                                            ft.Column(
                                                controls=[
                                                    ft.Row(
                                                        controls=[
                                                            ft.Container(expand=True),
                                                            card_section,
                                                            ft.Container(expand=True),
                                                        ],
                                                        spacing=0,
                                                        expand=True
                                                    ),
                                                ],
                                                expand=True
                                            ),
                                        ],
                                        expand=4
                                    ),
                                    ft.Row(
                                        controls=[
                                            continue_button,
                                        ],
                                        alignment=ft.CrossAxisAlignment.CENTER,
                                        spacing=25,
                                        margin=ft.Margin.only(top=10)
                                    ),
                                    ft.Container(expand=True),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            expand=True
                        )
                    ],
                ),
            )
    


    def update_layout(e=None):
        is_mobile = page.width < 600
        Logo.size = 28 if is_mobile else 40
        card_section.expand = 10 if is_mobile else 4
        page_content.update()

    return page_content, update_layout