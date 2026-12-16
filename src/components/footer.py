import flet as ft
from config import BG, TEXT_MUTED, PURPLE

def Footer():
    return ft.BottomAppBar(
                bgcolor=BG,
                height=50,
                padding=0,
                elevation=8,
                shadow_color=PURPLE,

                content=ft.Container(
                    height=50,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Row(
                        controls=[
                            ft.Text(
                                "Created by ",
                                size=13,
                                color=TEXT_MUTED,
                                weight=ft.FontWeight.W_500,
                            ),
                                    ft.Text(
                                "Mehdi Damerchi",
                                size=13,
                                color=PURPLE,
                                weight=ft.FontWeight.BOLD,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=1
                    )
                ),
            )