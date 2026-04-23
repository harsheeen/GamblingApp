from db.schema import initialize_database
from services.gambler_profile_service import create_gambler
from services.session_service import create_session

def run():
    from db.connection import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT DATABASE()")
    print("APP DB:", cursor.fetchone())

    cursor.execute("SHOW TABLES")
    print("TABLES:", cursor.fetchall())
    initialize_database()

    print("\n--- Create Gambler ---")
    username = input("Enter username: ")
    stake = float(input("Enter starting stake: "))
    highest_threshold=float(input("enter the highest bet the user can make: "))
    lowest_threshold=float(input("enter the lowest bet the user can make: "))

    gambler_id = create_gambler(username, stake)
    print(f"Gambler created with ID: {gambler_id}")

    print("\n--- Create Session ---")
    create_session(gambler_id)
    print("Session created successfully")

if __name__ == "__main__":
    run()