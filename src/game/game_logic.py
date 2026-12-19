import random
from config import WIN, LOSE, QUIT, LOW, HIGH, LOSE_SCORE, QUIT_SCORE


def validate_guess(new_guess, range_start, range_end, guessed_card):
    if len(new_guess) == 0:
        return False, None
    if not range_start <= int(new_guess) <= range_end:
        return False, "out_of_range"
    if new_guess in guessed_card:
        return False, "duplicate"

    return True, None


def evaluate_guess(secret_number, new_guees):
    guessed = int(new_guees)
    if guessed > secret_number:
        return HIGH
    if guessed < secret_number:
        return LOW 

    return WIN

def create_secret_number(bottom, top):
    return random.randint(bottom, top)


def calculate_score(attempts_number, game_status, max_attempts, base_score):
    if game_status == LOSE:
        return LOSE_SCORE
    elif game_status == QUIT:
        return QUIT_SCORE
    elif game_status == WIN:

        efficiency = 0.5 + 0.5 * (
            (max_attempts - attempts_number) / (max_attempts - 1)
        )

        return round(base_score * efficiency)
    
    return 0