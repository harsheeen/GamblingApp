from db.connection import get_connection

def get_gambler_stats(gambler_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*), SUM(amount)
        FROM stake_transactions
        WHERE gambler_id=%s
    """, (gambler_id,))

    result = cursor.fetchone()
    cursor.close()
    conn.close()

    return {
        "total_transactions": result[0],
        "total_amount": result[1]
    }