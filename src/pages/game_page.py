import flet as ft

from config import PINK, TEXT_PRIMARY, TEXT_SECONDARY, PURPLE, ROSE, DIFFICULTIES, PLAYING, EASY
from components.game_section import GameSection
from components.quit_dialog import ShowQuitDialog
from game.game_logic import create_secret_number


def GamePage(page :ft.Page, navigate, level=None):
    level_name = level or EASY
    level = DIFFICULTIES[level_name]
    range_start, range_end = level['range']
    game_state = {
        "secret_number": create_secret_number(range_start, range_end),
        "range": (range_start, range_end),
        "max_attempts": level['attempts'],
        "guesses": [],
        "level": level_name,
        "score": 0,
        "status": PLAYING,   
    }

    def quit_btn_onclick():
        ShowQuitDialog(page, navigate, game_state)

    quit_button = ft.Container(
                    content=ft.OutlinedButton(
                                "Quit",
                                on_click=quit_btn_onclick,
                                style=ft.ButtonStyle(
                                    side=ft.BorderSide(
                                        width=1.5,
                                        color=PINK,
                                    ),
                                    color=PINK
                                ),
                            ),
                            
                )
    Logo = ft.Text(
                "NUMBER GUESSING",
                size=22,
                color=PURPLE,
                weight=ft.FontWeight.BOLD,
                style=ft.TextStyle(
                    shadow=ft.BoxShadow(
                        blur_radius=30,
                        color=PURPLE,
                        offset=ft.Offset(0, 0),
                    ),
                ),
            )
    

    guesses = []
    attempts = []
    attempts_row = ft.Row(
                        controls=[
                            i for i in attempts
                        ]
                    )

    def update_attempts():
        attempts_row.controls.clear()

        for i in range(level['attempts']):
            if i < len(guesses):
                attempts_row.controls.append(
                    ft.Icon(ft.Icons.HEART_BROKEN_OUTLINED, color=PINK)
                )
            else:
                attempts_row.controls.append(
                    ft.Icon(ft.Icons.FAVORITE, color=ROSE)
                )
        attempts_row.controls.reverse()

    def on_guesses_changed(updated_guesses):
        nonlocal guesses
        guesses = updated_guesses
        update_attempts()

    update_attempts()

    card_section = GameSection(page, level, on_guesses_changed, navigate, game_state)
    page_content = ft.Container(
        expand=True,
        content=ft.Column(
                    controls=[
                        ft.Container(
                            content=ft.Row(
                                controls=[
                                    quit_button,
                                    ft.Column(
                                        controls=[
                                            Logo,
                                        ],
                                        spacing=0,
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                                    ),
                                    ft.Column(
                                        controls=[
                                            ft.Text(
                                                level['base_score'],
                                                color=TEXT_PRIMARY,
                                                weight=ft.FontWeight.BOLD,
                                            ),
                                            ft.Text(
                                                "Score",
                                                color=TEXT_SECONDARY,
                                                weight=ft.FontWeight.BOLD,
                                            ),
                                        ],
                                        spacing=0,
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                                    )
                                ],  
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            padding=ft.Padding.only(top=20, left=20, right=20)
                        ),
                        ft.Container(
                            content=ft.Row(
                                controls=[
                                    ft.Row(
                                        controls=[
                                            ft.Text(
                                                "Attempts:",
                                                size=20,
                                                color=TEXT_PRIMARY,
                                                weight=ft.FontWeight.BOLD,
                                            ),
                                            attempts_row
                                        ],
                                    ),
                                    ft.Row(
                                        controls=[
                                            ft.Text(
                                                "Level: ",
                                                color=TEXT_PRIMARY,
                                                size=20,
                                                weight=ft.FontWeight.BOLD,
                                            ),
                                            ft.Text(
                                                level_name,
                                                color=level['color'],
                                                size=20,
                                                weight=ft.FontWeight.BOLD,
                                            ),
                                        ],
                                        spacing=0,
                                    )
                                ],  
                                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            padding=ft.Padding.only(top=20, left=20, right=20)
                        ),
                        ft.Container(
                            content=ft.Column(
                                controls=[
                                    ft.Container(
                                        content=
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
                                        margin=ft.Margin.only(top=20),
                                        expand=True
                                    ),
                                    # ft.Row(
                                    #     controls=[
                                    #         continue_button,
                                    #     ],
                                    #     alignment=ft.CrossAxisAlignment.CENTER,
                                    #     spacing=25,
                                    #     margin=ft.Margin.only(top=10)
                                    # ),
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
        Logo.size = 20 if is_mobile else 30
        card_section.expand = 10 if is_mobile else 7
        page_content.update()

    return page_content, update_layout