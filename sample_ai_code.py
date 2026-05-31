import random


# =========================
# CARD CONSTANTS
# =========================

EMPEROR = "Emperor"
SLAVE = "Slave"
CITIZEN = "Citizen"


# =========================
# PLAYER CLASS
# =========================

class Player:
    def __init__(self, name, cards):
        self.name = name
        self.cards = cards

    def show_cards(self):
        print(f"\n{self.name}'s Cards:")

        for index, card in enumerate(self.cards):
            print(f"{index}: {card}")

    def play_card(self, index):
        return self.cards.pop(index)


# =========================
# GAME CLASS
# =========================

class ECardGame:
    def __init__(self):
        self.player1 = None
        self.player2 = None

    def setup_game(self):
        """
        Create players and assign cards.
        """

        emperor_deck = [EMPEROR] + [CITIZEN] * 4
        slave_deck = [SLAVE] + [CITIZEN] * 4

        random.shuffle(emperor_deck)
        random.shuffle(slave_deck)

        self.player1 = Player("Player 1", emperor_deck)
        self.player2 = Player("Player 2", slave_deck)

    def determine_winner(self, card1, card2):
        """
        Decide winner based on game rules.
        """

        # Same card
        if card1 == card2:
            return "draw"

        # Emperor beats Citizen
        if card1 == EMPEROR and card2 == CITIZEN:
            return "player1"

        if card2 == EMPEROR and card1 == CITIZEN:
            return "player2"

        # Citizen beats Slave
        if card1 == CITIZEN and card2 == SLAVE:
            return "player1"

        if card2 == CITIZEN and card1 == SLAVE:
            return "player2"

        # Slave beats Emperor
        if card1 == SLAVE and card2 == EMPEROR:
            return "player1"

        if card2 == SLAVE and card1 == EMPEROR:
            return "player2"

        return "draw"

    def play(self):
        """
        Main game loop.
        """

        print("=== E-CARD GAME START ===")

        while len(self.player1.cards) > 0 and len(self.player2.cards) > 0:

            # Show available cards
            self.player1.show_cards()

            # Player 1 input
            p1_choice = int(input("\nPlayer 1 choose card index: "))
            p1_card = self.player1.play_card(p1_choice)

            print("\n" * 50)  # Hide cards from next player

            self.player2.show_cards()

            # Player 2 input
            p2_choice = int(input("\nPlayer 2 choose card index: "))
            p2_card = self.player2.play_card(p2_choice)

            # Reveal cards
            print(f"\nPlayer 1 played: {p1_card}")
            print(f"Player 2 played: {p2_card}")

            # Determine result
            result = self.determine_winner(p1_card, p2_card)

            if result == "player1":
                print("\nPlayer 1 Wins!")
                return

            elif result == "player2":
                print("\nPlayer 2 Wins!")
                return

            else:
                print("\nDraw Round!")

        print("\nGame Over")


# =========================
# MAIN ENTRY POINT
# =========================

if __name__ == "__main__":
    game = ECardGame()
    game.setup_game()
    game.play()

