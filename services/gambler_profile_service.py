from db.connection import get_connection

def create_gambler(username, stake):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO gamblers (username, initial_stake, current_stake, win_threshold, loss_threshold)
        VALUES (%s,%s,%s,%s,%s)
    """, (username, stake, stake, stake * 2, stake * 0.5))

    conn.commit()

    gambler_id = cursor.lastrowid
    cursor.close()

    return gambler_id