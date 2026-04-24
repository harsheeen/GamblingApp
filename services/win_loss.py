import random

def get_outcome():
    """
    Randomly returns WIN or LOSS (50-50 chance)
    """
    return random.choice(["WIN", "LOSS"])


def calculate_change(bet, outcome):
    """
    Returns stake change based on outcome
    WIN  -> +bet
    LOSS -> -bet
    """
    if outcome == "WIN":
        return bet
    else:
        return -bet