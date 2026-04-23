from db.connection import get_connection
from rich import print

SCHEMA_STATEMENTS = [

"""CREATE TABLE IF NOT EXISTS gamblers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    initial_stake DECIMAL(12,2) NOT NULL,
    current_stake DECIMAL(12,2) NOT NULL,
    win_threshold DECIMAL(12,2) NOT NULL,
    loss_threshold DECIMAL(12,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)""",

"""CREATE TABLE IF NOT EXISTS betting_preferences (
    gambler_id INT PRIMARY KEY,
    min_bet DECIMAL(12,2) NOT NULL,
    max_bet DECIMAL(12,2) NOT NULL,
    FOREIGN KEY (gambler_id) REFERENCES gamblers(id) ON DELETE CASCADE
)""",

"""CREATE TABLE IF NOT EXISTS sessions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    gambler_id INT NOT NULL,
    status ENUM('ACTIVE','CLOSED') NOT NULL,
    starting_stake DECIMAL(12,2),
    current_stake DECIMAL(12,2),
    max_games INT,
    games_played INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (gambler_id) REFERENCES gamblers(id)
)""",

"""CREATE TABLE IF NOT EXISTS bets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    session_id INT,
    gambler_id INT,
    bet_amount DECIMAL(12,2),
    stake_before DECIMAL(12,2),
    win_probability DECIMAL(5,4),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)""",

"""CREATE TABLE IF NOT EXISTS game_records (
    bet_id INT PRIMARY KEY,
    outcome ENUM('WIN','LOSS','PUSH'),
    net_change DECIMAL(12,2),
    stake_after DECIMAL(12,2)
)""",

"""CREATE TABLE IF NOT EXISTS stake_transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    gambler_id INT,
    session_id INT,
    type VARCHAR(30),
    amount DECIMAL(12,2),
    stake_before DECIMAL(12,2),
    stake_after DECIMAL(12,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)"""
]

def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    for stmt in SCHEMA_STATEMENTS:
        cursor.execute(stmt)

    conn.commit()
    cursor.close()
    conn.close()

    print("[green]Database initialized[/green]")