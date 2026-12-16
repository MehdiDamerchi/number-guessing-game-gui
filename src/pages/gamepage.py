import flet as ft

from config import PINK

def GamePage(page, navigate, level=None):
    def back_btn_onclick(e):
        navigate("/difficulty")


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
                level,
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
                                        ],
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    ),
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

        page_content.update()

    return page_content, update_layout