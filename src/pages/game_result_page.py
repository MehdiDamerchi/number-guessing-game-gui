import flet as ft

from config import LOSE, WIN, EASY
from config import PURPLE, PINK, TEXT_PRIMARY, TEXT_SECONDARY, SUCCESS, DANGER, CARD, CYAN, SURFACE
from components.button import create_game_button


def GameResultPage(page: ft.Page, navigate, game_status=None):

    if game_status is None:
        navigate('/difficulty', m_level=EASY)
        # game_status = {
        #     "secret_number": 9,
        #     "range": (0, 10),
        #     "max_attempts": 3,
        #     "guesses": ["1", "721", "18", "9"],
        #     "level": EASY,
        #     "score": 50,
        #     "status": WIN,
        # }

    is_victory = game_status["status"] == WIN
    is_lost = game_status["status"] == LOSE

    secret_number = game_status["secret_number"]
    guesses = game_status["guesses"]

    accent_color = SUCCESS if is_victory else DANGER

    title = (
        "VICTORY"
        if is_victory
        else "GAME OVER"
        if is_lost
        else "RUN ENDED"
    )

    subtitle = (
        "You cracked the secret number!"
        if is_victory
        else "The secret number won this round!"
        if is_lost
        else "The secret number stays a mystery!"
    )

    result_icon = (
        ft.Icons.EMOJI_EVENTS
        if is_victory
        else ft.Icons.SENTIMENT_DISSATISFIED
        if is_lost
        else ft.Icons.EXIT_TO_APP
    )

    def new_game_btn_onclick(e):
        navigate("/difficulty", m_level=EASY)

    def home_btn_onclick(e):
        navigate("/")

    home_button = create_game_button(
        text="MAIN MENU",
        icon=ft.Icons.HOME,
        text_color=TEXT_PRIMARY,
        color=PURPLE,
        on_click=home_btn_onclick,
    )

    retry_button = create_game_button(
        text="PLAY AGAIN",
        icon=ft.Icons.REPLAY,
        text_color=TEXT_PRIMARY,
        color=PINK,
        on_click=new_game_btn_onclick,
    )

    Logo = ft.Container(
        content=ft.Icon(
            result_icon,
            size=90,
            color=accent_color,
        ),
        shadow=ft.BoxShadow(
            blur_radius=50,
            color=accent_color,
            offset=ft.Offset(0, 0),
        ),
    )

    result_title = ft.Text(
        title,
        size=42,
        color=accent_color,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER,
        style=ft.TextStyle(
            shadow=ft.BoxShadow(
                blur_radius=30,
                color=accent_color,
                offset=ft.Offset(0, 0),
            ),
        ),
    )

    result_subtitle = ft.Text(
        subtitle,
        size=18,
        color=TEXT_PRIMARY,
        text_align=ft.TextAlign.CENTER,
    )

    def create_stat(title, value, color):

        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        title,
                        size=12,
                        color=TEXT_SECONDARY,
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Text(
                        value,
                        size=24,
                        color=color,
                        weight=ft.FontWeight.BOLD,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=5,
            ),
            bgcolor=SURFACE,
            padding=10,
            border_radius=15,
            expand=True,
            alignment=ft.Alignment.CENTER,
        )

    result_info_card = ft.Container(
        content=ft.Row(
            controls=[
                # Secret Number Section
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                "SECRET NUMBER",
                                size=12,
                                color=TEXT_SECONDARY,
                                weight=ft.FontWeight.BOLD,
                                text_align=ft.TextAlign.CENTER,
                            ),
                            ft.Text(
                                str(secret_number),
                                size=45,
                                color=TEXT_PRIMARY,
                                weight=ft.FontWeight.BOLD,
                            ),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=10,
                    ),
                    bgcolor=SURFACE,
                    border_radius=18,
                    padding=15,
                    expand=True,
                    alignment=ft.Alignment.CENTER,
                ),

                # Stats Section
                ft.Column(
                    controls=[
                        create_stat(
                            "ATTEMPTS",
                            f'{len(guesses)}/{game_status["max_attempts"]}',
                            TEXT_PRIMARY,
                        ),
                        create_stat(
                            "SCORE",
                            str(game_status["score"]),
                            ft.Colors.YELLOW,
                        ),
                    ],
                    spacing=12,
                    expand=True,
                ),
            ],
            spacing=15,
            vertical_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
        bgcolor=CARD,
        padding=20,
        border_radius=25,
        width=450,
        height=200,
    )

    def create_guess_item(guess):

        guess = int(guess)

        if guess == secret_number:
            color = SUCCESS
            icon = ft.Icons.CHECK_CIRCLE

        elif guess < secret_number:
            color = CYAN
            icon = ft.Icons.ARROW_UPWARD

        else:
            color = PINK
            icon = ft.Icons.ARROW_DOWNWARD

        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Text(
                        str(guess),
                        size=24,
                        weight=ft.FontWeight.BOLD,
                        color=TEXT_PRIMARY,
                    ),
                    ft.Icon(
                        icon,
                        size=18,
                        color=color,
                    ),
                ],
                width=60,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=5,
            ),
            bgcolor=SURFACE,
            border=ft.Border.all(
                1,
                color=color,
            ),
            border_radius=15,
            padding=10,
        )

    guesses_section = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "YOUR GUESSES",
                    size=16,
                    color=TEXT_SECONDARY,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Row(
                    controls=[
                        create_guess_item(guess)
                        for guess in guesses
                    ] if guesses else [
                        ft.Text(
                            "You Quit..",
                            color=TEXT_SECONDARY,
                            size=14,
                            italic=True,
                        )
                    ],
                    wrap=True,
                    run_spacing=10,
                    spacing=10,
                    alignment=ft.MainAxisAlignment.CENTER,
                    # scroll=ft.ScrollMode.AUTO,
                ),
            ],
            spacing=15,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=CARD,
        padding=20,
        border_radius=20,
        # width=450,
    )
    
    difficulty_text = ft.Text(
        f'DIFFICULTY: {game_status["level"].upper()}',
        size=14,
        color=TEXT_SECONDARY,
        weight=ft.FontWeight.BOLD,
    )
    
    page_content = ft.Container(
        content=ft.Column(
            controls=[
                ft.Container(expand=True),

                ft.Column(
                    controls=[
                        Logo,
                        result_title,
                        result_subtitle,
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=15,
                ),

                ft.Container(expand=True),

                ft.Column(
                    controls=[
                        result_info_card,
                        guesses_section,
                        difficulty_text,
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=20,
                ),

                ft.Container(expand=True),

                ft.Row(
                    controls=[
                        home_button,
                        retry_button,
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=25,
                ),

                ft.Container(expand=True),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
            scroll=ft.ScrollMode.AUTO,
        ),
    )

    def update_layout(e=None):

        is_mobile = page.width < 600

        result_title.size = 30 if is_mobile else 42
        result_subtitle.size = 15 if is_mobile else 18
        Logo.content.size = 65 if is_mobile else 90

        result_info_card.width = 300 if is_mobile else 450
        result_info_card.height = 180 if is_mobile else 200

        guesses_section.width = 300 if is_mobile else 1150

        page_content.update()

    return page_content, update_layout