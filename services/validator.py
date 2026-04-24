def validate_stake(stake):
    return stake > 0

def validate_bet(bet, stake):
    return 0 < bet <= stake

def validate_probability(p):
    return 0 <= p <= 1