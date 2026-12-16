import flet as ft
from config import BG
from components.footer import Footer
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



    page.bottom_appbar = Footer()

    setup_navigation(page)

    


ft.run(main)


# def main(page: ft.Page):
#     page.title = "Game Hub"
#     page.bgcolor = BG
#     page.dark_theme = ft.Theme(
#         color_scheme_seed=BG,
#     )
#     page.theme = ft.Theme(
#         scrollbar_theme=ft.ScrollbarTheme(
#             thumb_visibility=True,
#             track_visibility=True,
#             thickness=8,
#             radius=10,
#         )
#     )
    
#     page.theme_mode = ft.ThemeMode.DARK
#     page.padding = 0
#     # home, update_layout = HomePage(page)
#     home, update_layout = StartMenuPage(page)

#     # app_state = {
#     #     "selected_level": "easy"
#     # }

#     # setup_navigation(page, app_state)


#     page.add(home)
#     page.bottom_appbar = Footer()

#     def handle_resize(e):
#         update_layout(page.width)
#         page.update()
#     page.on_resize = handle_resize
#     update_layout(page.width)

# ft.run(main)




