import flet as ft
from components.button import create_game_button, floating_animation
from config import PURPLE, TEXT_PRIMARY, PINK, DANGER




def HomePage(page :ft.Page, navigate):    
    def start_btn_onclick(e):
        page.navigate("/difficulty")
    def settings_btn_onclick():
        print('Settings')
    def exit_btn_onclick():
        print('Exit')

    start_button = create_game_button(
        text="START GAME",
        icon=ft.Icons.PLAY_ARROW,
        text_color=TEXT_PRIMARY,
        color=PURPLE,
        on_click=start_btn_onclick
    )
    settings_button = create_game_button(
        text="SETTINGS",
        icon=ft.Icons.SETTINGS,
        text_color=TEXT_PRIMARY,
        color=PINK,
        on_click=settings_btn_onclick
    )
    exit_button = create_game_button(
        text="EXIT",
        icon=ft.Icons.EXIT_TO_APP,
        text_color=TEXT_PRIMARY,
        color=DANGER,
        on_click=exit_btn_onclick
    )
    Logo = ft.Text(
            "NUMBER GUESSING",
            size=42,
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
    
    page_content = ft.Container(
        expand=True,
        padding=ft.Padding.symmetric(vertical=100),
        content=ft.Column(
                    controls=[
                        ft.Column(
                            controls=[
                                Logo,
                                ft.Text(
                                    "Think Fast. Guess Right.",
                                    size=22,
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            
                        ),
                        ft.Container(expand=True),
                        ft.Column(
                            controls=[
                                start_button,
                                settings_button,
                                exit_button
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=25,
                        ),
                        ft.Container(expand=True),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            )
    
    page.run_task(floating_animation, start_button, True, 0.02)
    page.run_task(floating_animation, settings_button, False, 0.02)
    page.run_task(floating_animation, exit_button, True, 0.02)

    def update_layout(e=None):
        is_mobile = page.width < 600
        Logo.size = 28 if is_mobile else 40
        page_content.update()

    return page_content, update_layout