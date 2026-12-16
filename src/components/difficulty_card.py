import flet as ft
from config import TEXT_MUTED, TEXT_DARK

def DifficultyCard(level, is_selected, on_select):
    level_name = level[0]
    text_color = 'black'
    level = level[1]
    card = ft.Container(
                        content=ft.Column(
                            controls=[
                                ft.Container(
                                    content=ft.Icon(
                                        level['icon'],
                                        color=level['icon_color'],
                                        size=60
                                    ),
                                    alignment=ft.Alignment.CENTER
                                ),
                                ft.Container(
                                    content=ft.Text(
                                                level_name.upper(),
                                                color=TEXT_DARK,
                                                size=20,
                                                weight=ft.FontWeight.BOLD,
                                            ),
                                    alignment=ft.Alignment.CENTER
                                ),
                                ft.Container(
                                    content=ft.Text(
                                                level["description"],
                                                color=TEXT_DARK,
                                                size=20,
                                            ),
                                    alignment=ft.Alignment.CENTER
                                ),
                                ft.Container(
                                    content=ft.Row(
                                        
                                        controls=[
                                            ft.Row(
                                                controls=[
                                                    ft.Container(
                                                        content=ft.Icon(
                                                            ft.Icons.CASINO,
                                                            color=ft.Colors.AMBER
                                                        ),
                                                    ),
                                                    ft.Container(
                                                        content=ft.Text(
                                                            str(level['range'][0]) + '-' + str(level['range'][1]),
                                                            weight=ft.FontWeight.BOLD,
                                                            color=TEXT_DARK
                                                        ),
                                                    ),
                                                ]
                                            ),
                                            ft.Row(
                                                controls=[
                                                    ft.Container(
                                                        content=ft.Icon(
                                                            ft.Icons.FAVORITE,
                                                            color=ft.Colors.RED_900
                                                        ),
                                                    ),
                                                    ft.Container(
                                                        content=ft.Text(
                                                            str(level['range'][0]) + '-' + str(level['range'][1]),
                                                            weight=ft.FontWeight.BOLD,
                                                            color=TEXT_DARK
                                                        ),
                                                    ),
                                                ],
                                                
                                            ),
                                        ],
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                    ),
                                    padding=ft.Padding.only(top=10),
                                    alignment=ft.Alignment.CENTER,
                                )
                            ],
                            spacing=0,
                        ),
                        shadow=ft.BoxShadow(
                            color=level["color"],
                            blur_radius=35,
                            spread_radius=1,
                            offset=ft.Offset(0,0),
                            blur_style=ft.BlurStyle.INNER
                        ),
                        padding=20,
                        border_radius=15,
                        alignment=ft.Alignment.CENTER,
                        ink=True,
                        on_click=on_select,
                        offset=ft.Offset(0, -0.05) if is_selected else ft.Offset(0, 0),
                        animate_offset=ft.Animation(250, ft.AnimationCurve.EASE_OUT),
                    )
    card = ft.Column(
        controls=[
            card,

            ft.Icon(
                ft.Icons.ARROW_DROP_UP,
                color=level["color"],
                size=50,
                visible=is_selected,
                shadows=ft.BoxShadow(
                    color=level["color"],
                    blur_radius=30,
                    spread_radius=1,
                    offset=ft.Offset(0,0),
                )
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0,
        col={
            ft.ResponsiveRowBreakpoint.XS: 12,
            ft.ResponsiveRowBreakpoint.MD: 12,
            ft.ResponsiveRowBreakpoint.LG: 4,
        },
    )
    return card