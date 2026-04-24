import queries


class Repository:

    def __init__(self, conn):
        self.conn = conn

    # --- SCHEMA ---
    def init_tables(self):
        cursor = self.conn.cursor()

        cursor.execute(queries.CREATE_GAMBLER_TABLE)
        cursor.execute(queries.CREATE_BETS_TABLE)

        self.conn.commit()

    # --- UC1: Create gambler ---
    def create_gambler(self, data):
        cursor = self.conn.cursor()
        cursor.execute(queries.CREATE_GAMBLER, data)
        self.conn.commit()

        return cursor.lastrowid  

    # --- UC1: Get gambler ---
    def get_gambler(self, gid):
        cursor = self.conn.cursor()
        cursor.execute(queries.GET_GAMBLER, (gid,))
        return cursor.fetchone()

    # --- UC2: Update stake ---
    def update_stake(self, stake, gid):
        cursor = self.conn.cursor()
        cursor.execute(queries.UPDATE_STAKE, (stake, gid))
        self.conn.commit()

    # --- UC3/UC5: Insert bet ---
    def insert_bet(self, data):
        cursor = self.conn.cursor()
        cursor.execute(queries.INSERT_BET, data)
        self.conn.commit()
    
    def get_all_gamblers(self):
        cursor = self.conn.cursor()
        cursor.execute(queries.GET_ALL_GAMBLERS)
        return cursor.fetchall()