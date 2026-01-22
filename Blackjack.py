import random

# ---------- CARD ----------

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def value(self):
        if self.rank == "A":
            return 11
        elif self.rank in ["J", "Q", "K"]:
            return 10
        else:
            return int(self.rank)

    def __str__(self):
        return f"{self.rank} of {self.suit}"


# ---------- DECK ----------

class Deck:
    def __init__(self):
        self.cards = []
        suits = ["spades", "clubs", "hearts", "diamonds"]
        ranks = ["A", "2", "3", "4", "5", "6", "7", "8",
                 "9", "10", "J", "Q", "K"]

        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(suit, rank))

    def shuffle(self):
        random.shuffle(self.cards)

    def deal_card(self):
        return self.cards.pop()


# ---------- HAND ----------

class Hand:
    def __init__(self):
        self.cards = []
        self.total = 0
        self.aces = 0

    def add_card(self, card):
        self.cards.append(card)
        self.total += card.value()

        if card.rank == "A":
            self.aces += 1

        self.adjust_for_ace()

    def adjust_for_ace(self):
        while self.total > 21 and self.aces:
            self.total -= 10
            self.aces -= 1

    def __str__(self):
        return ", ".join(str(card) for card in self.cards)


# ---------- GAME ----------

class BlackjackGame:
    def __init__(self):
        self.deck = Deck()
        self.deck.shuffle()

        self.player_hand = Hand()
        self.dealer_hand = Hand()

    def initial_deal(self):
        for _ in range(2):
            self.player_hand.add_card(self.deck.deal_card())
            self.dealer_hand.add_card(self.deck.deal_card())

    def show_hands(self, reveal_dealer=False):
        print("\nPlayer Hand:", self.player_hand)
        print("Player Total:", self.player_hand.total)

        if reveal_dealer:
            print("\nDealer Hand:", self.dealer_hand)
            print("Dealer Total:", self.dealer_hand.total)
        else:
            print("\nDealer Hand:", self.dealer_hand.cards[0], ", Hidden")

    def player_turn(self):
        while self.player_hand.total < 21:
            choice = input("\nHit or Stand? (h/s): ").lower()
            if choice == "h":
                self.player_hand.add_card(self.deck.deal_card())
                self.show_hands()
            else:
                break

    def dealer_turn(self):
        while self.dealer_hand.total < 17:
            self.dealer_hand.add_card(self.deck.deal_card())

    def determine_winner(self):
        player = self.player_hand.total
        dealer = self.dealer_hand.total

        print("\n--- Final Result ---")
        self.show_hands(reveal_dealer=True)

        if player > 21:
            print("Player busts. Dealer wins.")
        elif dealer > 21:
            print("Dealer busts. Player wins.")
        elif player > dealer:
            print("Player wins.")
        elif player < dealer:
            print("Dealer wins.")
        else:
            print("Push (Tie).")

    def play(self):
        self.initial_deal()
        self.show_hands()
        self.player_turn()

        if self.player_hand.total <= 21:
            self.dealer_turn()

        self.determine_winner()


# ---------- RUN GAME ----------

game = BlackjackGame()
game.play()
