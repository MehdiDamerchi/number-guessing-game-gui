import flet as ft
from config import BG
from navigation.router import setup_navigation


def main(page: ft.Page):
    page.title = "Number Guessing"
    page.bgcolor = BG
    page.dark_theme = ft.Theme(
        color_scheme_seed=BG,
    )
    page.theme = ft.Theme(
        scrollbar_theme=ft.ScrollbarTheme(
            thumb_visibility=True,
            track_visibility=True,
            thickness=8,
            radius=10,
        )
    )
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0




    setup_navigation(page)

    


ft.run(main)


