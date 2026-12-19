
import flet as ft
import asyncio

async def floating_animation(button, dir=True, offset= 0.03):
    while True:
        if dir:
            button.offset = ft.Offset(-offset, 0)
            button.update()
            await asyncio.sleep(1)

            button.offset = ft.Offset( offset, 0)
            button.update()
            await asyncio.sleep(1)
        else:
            button.offset = ft.Offset( offset, 0)
            button.update()
            await asyncio.sleep(1)

            button.offset = ft.Offset(-offset, 0)
            button.update()
            await asyncio.sleep(1)
def create_game_button(
    text,
    icon,
    on_click,
    text_color='white',
    color="#762DE2",
    width=240,
    height=60,
    text_size=20
):
    button = ft.Container(
        content=ft.Button(
                    width=width,
                    height=height,
                    bgcolor=color,
                    color=text_color,
                    content=text,
                    icon=icon,
                    style=ft.ButtonStyle(
                        shape=ft.BeveledRectangleBorder(radius=17),
                        text_style=ft.TextStyle(size=text_size),
                        padding=ft.Padding.symmetric(vertical=20, horizontal=40),
                        alignment=ft.Alignment.CENTER,
                        icon_size=30
                    ),
                    on_click=on_click
                ),
                shadow=ft.BoxShadow(
                    blur_radius=20,
                    color=color,
                    offset=ft.Offset(0, 0),
                ),
                animate_offset=ft.Animation(
                    duration=1000,
                    curve=ft.AnimationCurve.EASE_IN_OUT,
                ),
                offset=ft.Offset(0, 0),
    )
    return button
