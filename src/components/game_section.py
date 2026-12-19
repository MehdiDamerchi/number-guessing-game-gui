import flet as ft

from config import LOW_HINTS_TEXT, HIGH_HINTS_TEXT, PLAYING, LOSE, HIGH, LOW, WIN
from config import SURFACE, SUCCESS, TEXT_SECONDARY, WARNING, TEXT_PRIMARY, CARD, PURPLE, ROSE, CYAN, PINK
from components.keypad import Keypad
from components.flash_error import flash_error
from game.game_logic import validate_guess, evaluate_guess, calculate_score

def goto_result_page(navigate, game_state):
    navigate("/result", game_status=game_state)

def GameSection(page: ft.Page, level, on_guesses_changed, navigate, game_state):
    range_start, range_end = level['range']

    range_board = ft.Text(
                    f"{range_start} to {range_end}",
                    size=15,
                    weight=ft.FontWeight.BOLD
                )
    think_text = ft.Text(
                    f"I'm thinking of a number between {range_start} to {range_end}",
                    size=15,
                    color=TEXT_SECONDARY,
                    weight=ft.FontWeight.W_500,
                )
    number_input = ft.TextField(
            hint_text="Enter your guess...",
            read_only=True,
            text_align=ft.TextAlign.CENTER,
            text_size=28,
            hint_style=ft.TextStyle(
                color=TEXT_SECONDARY,
                size=18,
            ),
            color=TEXT_PRIMARY,
            bgcolor=CARD,
            border_color=PURPLE,
            focused_border_color="#C084FC",
            border_width=2,
            border_radius=15,
            expand=True,
        )
    
    guessed_card = []
    guessed_cards_row:ft.Row = ft.Row(
                            controls=[
                                ft.Text(
                                    "You didn't guess.. ",
                                    size=15,
                                    color=PURPLE,
                                    weight=ft.FontWeight.BOLD
                                )
                            ],
                            wrap=True,
                            spacing=10,
                            run_spacing=10,
                        )

    def change_range(hint):
        nonlocal range_start, range_end
        if hint == LOW:
            range_start = int(number_input.value)
        elif hint == HIGH:
            range_end = int(number_input.value)
            
        range_board. value = f"{range_start} to {range_end}"
        think_text.value = f"I'm thinking of a number between {range_start} to {range_end}"

    

    def add_guessed_card(new_guessed_card):
            if len(guessed_card) == 0:
                guessed_cards_row.controls = []


            guess = int(new_guessed_card)
            if guess == game_state["secret_number"]:
                color = SUCCESS
                icon = ft.Icons.CHECK_CIRCLE
            elif guess < game_state["secret_number"]:
                color = CYAN
                icon = ft.Icons.ARROW_UPWARD
            else:
                color = PINK
                icon = ft.Icons.ARROW_DOWNWARD
                
            temp = ft.Container(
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
            guessed_card.append(new_guessed_card)
            guessed_cards_row.controls.append(temp)

            on_guesses_changed(guessed_card.copy())

    def add_number(number):
        if game_state['status'] != PLAYING:
            return
        if number_input.value == "0":
            number_input.value = ""
        number_input.value = (number_input.value or "") + str(number)

    def show_hint(hint):
        nonlocal game_state

        if hint == HIGH:
            main_hint.value = HIGH_HINTS_TEXT["main"]
            secondary_hint.value = HIGH_HINTS_TEXT["secondary"]
        elif hint == LOW:
            main_hint.value = LOW_HINTS_TEXT["main"]
            secondary_hint.value = LOW_HINTS_TEXT["secondary"]
        else:
            if hint == WIN:
                game_state['status'] = WIN
            elif hint == LOSE:
                game_state['status'] = LOSE

            game_score = calculate_score(len(guessed_card), game_state['status'], game_state['max_attempts'], level['base_score'])
            game_state['score'] = game_score
            goto_result_page(navigate, game_state)

        main_hint.color = WARNING
        secondary_hint.color = WARNING

    def process_guess(e):
        if game_state['status'] != PLAYING:
            goto_result_page(navigate, game_state)
            return
        
        is_valid, error = validate_guess(number_input.value, range_start, range_end, guessed_card)
        if not is_valid:
            if error == "out_of_range":
                page.run_task(
                    flash_error,
                    range_board,
                    range_start,
                    range_end,
                    2,
                    f"{range_start} to {range_end}",
                    ROSE
                )
                number_input.value = ""
            elif error == "duplicate":
                page.run_task(
                    flash_error,
                    range_board,
                    range_start,
                    range_end,
                    2,
                    f"You already entered {number_input.value}",
                    ROSE
                )
                number_input.value = ""
            return

        hint = evaluate_guess(game_state['secret_number'], number_input.value)
        add_guessed_card(number_input.value)
        game_state["guesses"].append(number_input.value)

        change_range(hint)

        if hint != WIN and game_state["max_attempts"] <= len(guessed_card):
            hint = LOSE

        show_hint(hint)


        number_input.value = ""
   
    def remove_number(e):
        number_input.value = (number_input.value or "")[:-1]

    main_hint = ft.Text(
                    'Enter your first guess',
                    size=30,
                    weight=ft.FontWeight.BOLD,
                    
                )
    secondary_hint = ft.Text(
                        '',
                        weight=ft.FontWeight.W_500,  
                    )

    keypad = ft.Container(
                        content=ft.Column(
                            controls=[
                                ft.Container(
                                    content=number_input,
                                ),
                                ft.Container(
                                    content=range_board
                                ),
                                Keypad(CARD, TEXT_PRIMARY, add_number=add_number, process_guess=process_guess, remove_number=remove_number),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        border_radius=20,
                        expand=True,
                        padding=20,
                        alignment=ft.Alignment.CENTER
                    )
    status = ft.Container(
                        content=ft.Column(
                            controls=[
                                ft.Text(
                                    "Find the secret number",
                                    size=20,
                                    color=TEXT_PRIMARY,
                                    weight=ft.FontWeight.BOLD,
                                ),
                                think_text,
                                ft.Container(
                                    content=ft.Text(
                                        '?',
                                        size=30,
                                        weight=ft.FontWeight.BOLD
                                    ),
                                    alignment=ft.Alignment.CENTER,
                                    padding=ft.Padding.symmetric(vertical=10),
                                ),
                                ft.Container(
                                    content=ft.Column(
                                        controls=[
                                            main_hint,
                                            secondary_hint
                                        ],
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    ),
                                    alignment=ft.Alignment.CENTER,
                                    padding=ft.Padding.symmetric(vertical=20),
                                    width=float("inf"),
                                    bgcolor=CARD,
                                    border_radius=20
                                ),
                                ft.Container(
                                    content=ft.Column(
                                        controls=[
                                            
                                            ft.Container(
                                                content=ft.Text(
                                                            'RECENT GUESSES',
                                                            size=15,
                                                            weight=ft.FontWeight.BOLD
                                                        ),
                                            ),
                                            ft.Container(
                                                content=guessed_cards_row,
                                                expand=True,
                                                border_radius=20,
                                                width=float("inf"),
                                                alignment=ft.Alignment.TOP_CENTER,
                                            )
                                        ],
                                    ),
                                    alignment=ft.Alignment.CENTER,
                                    padding=ft.Padding.symmetric(vertical=20),
                                    expand=True,
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        border_radius=20,
                        expand=True,
                        padding=20,
                        alignment=ft.Alignment.CENTER
                    )
    
    card = ft.Container(
        content=ft.Row(
            controls=[
                status, 
                keypad,
            ],
            expand=True,
            
        ),
        padding=0,
        expand=True,
    )
    return card

    
