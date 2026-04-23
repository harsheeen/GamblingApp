import random
from db.connection import get_connection

def place_bet(gambler_id, session_id, amount):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT current_stake FROM gamblers WHERE id=%s", (gambler_id,))
    row = cursor.fetchone()

    if not row:
        raise Exception("Gambler not found")

    if amount > row["current_stake"]:
        raise Exception("Insufficient funds")

    stake_before = row["current_stake"]

    # simulate outcome
    win = random.random() < 0.5
    net = amount if win else -amount

    stake_after = stake_before + net

    # update gambler
    cursor.execute(
        "UPDATE gamblers SET current_stake=%s WHERE id=%s",
        (stake_after, gambler_id)
    )

    # insert bet
    cursor.execute("""
        INSERT INTO bets (session_id, gambler_id, bet_amount, stake_before, win_probability)
        VALUES (%s,%s,%s,%s,%s)
    """, (session_id, gambler_id, amount, stake_before, 0.5))

    bet_id = cursor.lastrowid

    # game record
    cursor.execute("""
        INSERT INTO game_records (bet_id, outcome, net_change, stake_after)
        VALUES (%s,%s,%s,%s)
    """, (bet_id, "WIN" if win else "LOSS", net, stake_after))

    # transaction log
    cursor.execute("""
        INSERT INTO stake_transactions
        (gambler_id, session_id, type, amount, stake_before, stake_after)
        VALUES (%s,%s,%s,%s,%s,%s)
    """, (gambler_id, session_id, "BET_WIN" if win else "BET_LOSS", amount, stake_before, stake_after))

    conn.commit()
    cursor.close()
    conn.close()

    return win, stake_after