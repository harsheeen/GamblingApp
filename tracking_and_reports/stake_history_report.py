from db.connection import get_connection

def get_stake_history(gambler_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT * FROM stake_transactions
        WHERE gambler_id=%s
        ORDER BY created_at DESC
    """, (gambler_id,))

    data = cursor.fetchall()
    cursor.close()
    conn.close()

    return data