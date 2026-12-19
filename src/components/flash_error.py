import flet as ft 
import asyncio
from config import ROSE, TEXT_PRIMARY
async def flash_error(control :ft.Text, range_start, range_end, duration=2, new_text=None, animate_color=ROSE):
    control.animate_scale = ft.Animation(
        180,
        ft.AnimationCurve.BOUNCE_OUT
    )
    control.animate_offset = ft.Animation(
        70,
        ft.AnimationCurve.EASE_IN_OUT
    )
    if new_text != None:
        control.value = new_text
    control.color = animate_color
    control.scale = 1.15
    control.offset = ft.Offset(0.04, 0)
    control.update()

    for x in [-0.04, 0.04, -0.025, 0.025, 0]:
        await asyncio.sleep(0.07)
        control.offset = ft.Offset(x, 0)
        control.update()

    await asyncio.sleep(duration)

    control.scale = 1
    control.offset = ft.Offset(0, 0)
    control.color = TEXT_PRIMARY
    control.value = f"{range_start} to {range_end}" 
    control.update()

