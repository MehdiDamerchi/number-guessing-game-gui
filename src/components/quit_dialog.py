import flet as ft

from config import (
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    PURPLE,
    PINK,
    CYAN,
    CARD,
    SURFACE,
    QUIT,
    QUIT_SCORE
)


def ShowQuitDialog(page, navigate, game_status):
    def close_dialog(e=None):
        quit_dialog.open = False
        page.update()

    def confirm_quit(e=None):
        game_status['status'] = QUIT
        game_status['score'] = QUIT_SCORE
        quit_dialog.open = False
        page.update()
        navigate("/result", game_status=game_status)

    quit_dialog = ft.AlertDialog(
        modal=True,
        bgcolor=CARD,
        shape=ft.RoundedRectangleBorder(radius=25),
        title=ft.Column(
            controls=[
                ft.Container(
                    content=ft.Icon(
                        ft.Icons.EXIT_TO_APP_ROUNDED,
                        size=35,
                        color=PINK,
                    ),
                    bgcolor=SURFACE,
                    padding=15,
                    border_radius=50,
                    border=ft.Border.all(
                        1,
                        color=PINK,
                    ),
                ),
                ft.Text(
                    "QUIT GAME?",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color=PINK,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
        ),
        content=ft.Text(
            "Are you sure you want to quit?\nYour current progress will be lost.",
            size=14,
            color=TEXT_SECONDARY,
            text_align=ft.TextAlign.CENTER,
        ),
        actions=[
            ft.OutlinedButton(
                "CONTINUE",
                icon=ft.Icons.PLAY_ARROW_ROUNDED,
                on_click=close_dialog,
                style=ft.ButtonStyle(
                    color=CYAN,
                    side=ft.BorderSide(
                        width=1.5,
                        color=CYAN,
                    ),
                    shape=ft.RoundedRectangleBorder(radius=12),
                ),
            ),
            ft.Button(
                content=ft.Row(
                    controls=[
                        ft.Icon(ft.Icons.EXIT_TO_APP_ROUNDED),
                        ft.Text("QUIT"),
                    ],
                    spacing=8,
                    tight=True,
                ),
                on_click=confirm_quit,
                style=ft.ButtonStyle(
                    bgcolor=PINK,
                    color=TEXT_PRIMARY,
                    shape=ft.RoundedRectangleBorder(radius=12),
                ),
            )
        ],
        actions_alignment=ft.MainAxisAlignment.CENTER,
    )

    page.overlay.append(quit_dialog)
    quit_dialog.open = True
    page.update()