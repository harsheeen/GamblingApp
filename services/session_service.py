from db.connection import get_connection

def create_session(gambler_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO sessions (gambler_id, status, starting_stake, current_stake, max_games)
        VALUES (%s,'ACTIVE',0,0,100)
    """, (gambler_id,))

    conn.commit()
    cursor.close()