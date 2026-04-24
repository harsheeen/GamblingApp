from repository import Repository
from services import validator, stake_manager, win_loss

class GameEngine:

    def __init__(self,repo):
        self.repo = repo
        self.gambler_id = None
        self.gambler = None
        self.active = False
        self.wins = 0
        self.losses = 0

    # --- UC1: Create Profile ---
    def create_profile(self, name, stake):
        if not validator.validate_stake(stake):
            print("Invalid stake")
            return

        win_limit = stake * 2
        loss_limit = stake / 2

        data = (name, stake, stake, win_limit, loss_limit)
        self.repo.create_gambler(data)

        # assuming latest inserted ID = 1 (simplified)
        self.gambler_id = 1

        self.gambler = {
            "name": name,
            "stake": stake,
            "win_limit": win_limit,
            "loss_limit": loss_limit
        }

        print("Profile created successfully.")

    # --- UC4: Start Session ---
    def start_session(self):
        if not self.gambler:
            print("Create profile first!")
            return

        self.active = True
        print("Session started.")

    # --- UC3 + UC5: Place Bet ---
    def place_bet(self, bet):
        if not self.active:
            print("Start session first!")
            return

        if not validator.validate_bet(bet, self.gambler["stake"]):
            print("Invalid bet")
            return

        # Random outcome
        outcome = win_loss.get_outcome()
        change = win_loss.calculate_change(bet, outcome)

        # Update stake
        self.gambler["stake"] += change

        # Update stats
        if outcome == "WIN":
            self.wins += 1
        else:
            self.losses += 1

        # Update DB stake
        self.repo.update_stake(self.gambler["stake"], self.gambler_id)

        # Insert bet record
        self.repo.insert_bet((
            self.gambler_id,
            bet,
            outcome,
            self.gambler["stake"]
        ))

        print(f"Outcome: {outcome}")
        print(f"New Stake: {self.gambler['stake']}")

        # --- UC2: Check limits ---
        if stake_manager.check_limits(self.gambler):
            print("Limit reached. Session ending.")
            self.active = False

    # --- UC2: Show Status ---
    def show_status(self):
        if not self.gambler:
            print("No profile found.")
            return

        print("\n--- STATUS ---")
        print("Name:", self.gambler["name"])
        print("Stake:", self.gambler["stake"])
        print("Wins:", self.wins)
        print("Losses:", self.losses)

    # --- UC4: End Session ---
    def end_session(self):
        if not self.active:
            print("Session not active.")
            return

        self.active = False

        print("\n--- SESSION ENDED ---")
        print("Final Stake:", self.gambler["stake"])
        print("Wins:", self.wins)
        print("Losses:", self.losses)

    def load_profiles(self):
        gamblers = self.repo.get_all_gamblers()

        if not gamblers:
            print("No profiles found.")
            return

        print("\n--- Existing Profiles ---")
        for g in gamblers:
            print(f"ID: {g[0]}, Name: {g[1]}, Stake: {g[2]}")

        gid = int(input("Enter gambler ID to load: "))

    # fetch full gambler
        data = self.repo.get_gambler(gid)

        if data:
            self.gambler_id = gid
            self.gambler = {
                "name": data[1],
                "stake": data[3],
                "win_limit": data[4],
                "loss_limit": data[5]
            }
            print("Profile loaded.")
        else:
            print("Invalid ID")