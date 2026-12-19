import flet as ft

from components.difficulty_card import DifficultyCard
from config import DIFFICULTIES, EASY



def ResultCard(on_level_change):
    selected_level = EASY

    cards = {}
    for level in DIFFICULTIES.items():
        cards[level[0]] = DifficultyCard(
                    level,
                    is_selected=(selected_level == level[0]),
                    on_select=lambda e, name=level[0]: select_level(name)
                )

        
    def select_level(level_name):
        nonlocal selected_level
        selected_level = level_name
        on_level_change(level_name)

        for name, card in cards.items():
            arr: ft.Icon = card.controls[-1]
            card = card.controls[0]
            card.shadow.color = DIFFICULTIES[name]['selected_color'] if name == selected_level else DIFFICULTIES[name]['color']
            card.offset = (
                ft.Offset(0, -0.05)
                if name == selected_level
                else ft.Offset(0, 0)
            )
            arr.visible = name == selected_level

    select_level(selected_level)

    card = ft.Container(
        border_radius=20,
        padding=20,
        content=ft.ResponsiveRow(
            controls=[
                i for i in cards.values()
            ],
            expand=True,
        ),
    )
    return card

    
