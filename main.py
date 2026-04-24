from db.connection import get_connection
from repository import Repository
import ui


def main():
    conn = None
    try:
        conn = get_connection()
        print("DB connected")

        repo = Repository(conn)   # ✅ FIX HERE
        repo.init_tables()

        ui.start(repo)            # ✅ pass repo forward

    except Exception as e:
        print("Error:", e)

    finally:
        if conn:
            conn.close()
            print("DB closed")


if __name__ == "__main__":
    main()