def start(repo):
    from services.game_engine import GameEngine
    engine = GameEngine(repo)


    while True:
        print("\n1.Create Profile\n2.Start\n3.Bet\n4.Status\n5.Load Profile\n0.Exit")
        choice = int(input("Choice: "))

        if choice == 1:
            name = input("Name: ")
            stake = float(input("Stake: "))
            engine.create_profile(name, stake)

        elif choice == 2:
            engine.start_session()

        elif choice == 3:
            bet = float(input("Bet: "))
            engine.place_bet(bet)

        elif choice == 4:
            engine.show_status()

        elif choice == 0:
            break
            
        elif choice == 5:
            engine.load_profiles()
