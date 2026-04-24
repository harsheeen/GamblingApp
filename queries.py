# --- SCHEMA (run once) ---

CREATE_GAMBLER_TABLE = """
CREATE TABLE IF NOT EXISTS gambler (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    initial_stake DOUBLE,
    current_stake DOUBLE,
    win_limit DOUBLE,
    loss_limit DOUBLE
)
"""

CREATE_BETS_TABLE = """
CREATE TABLE IF NOT EXISTS bets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    gambler_id INT,
    bet_amount DOUBLE,
    outcome VARCHAR(10),
    stake_after DOUBLE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (gambler_id) REFERENCES gambler(id)
)
"""


# --- UC1 (Profile) ---
CREATE_GAMBLER = """
INSERT INTO gambler (name, initial_stake, current_stake, win_limit, loss_limit)
VALUES (%s,%s,%s,%s,%s)
"""

GET_GAMBLER = "SELECT * FROM gambler WHERE id=%s"


# --- UC2 (Stake) ---
UPDATE_STAKE = "UPDATE gambler SET current_stake=%s WHERE id=%s"


# --- UC3 + UC5 (Bet + Win/Loss log) ---
INSERT_BET = """
INSERT INTO bets (gambler_id, bet_amount, outcome, stake_after)
VALUES (%s,%s,%s,%s)
"""

GET_ALL_GAMBLERS = "SELECT id, name, current_stake FROM gambler"