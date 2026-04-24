def update_stake(gambler, amount):
    gambler.current_stake += amount

def check_limits(gambler):
    return (
        gambler["stake"] >= gambler["win_limit"] or
        gambler["stake"] <= gambler["loss_limit"]
    )