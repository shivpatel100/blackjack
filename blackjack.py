import random

# Define card values
suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
values = {
    '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
    '10': 10, 'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11
}

# Card and Deck classes
class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f'{self.rank} of {self.suit}'

    def value(self):
        return values[self.rank]

class Deck:
    def __init__(self):
        self.cards = [Card(rank, suit) for suit in suits for rank in ranks]
        random.shuffle(self.cards)

    def deal(self):
        return self.cards.pop()

# Calculate total hand value, handle Aces
def calculate_hand_value(hand):
    value = sum(card.value() for card in hand)
    num_aces = sum(1 for card in hand if card.rank == 'Ace')
    while value > 21 and num_aces:
        value -= 10
        num_aces -= 1
    return value

# Print hand
def show_hand(hand, hide_first=False):
    if hide_first:
        print("Hidden card")
        for card in hand[1:]:
            print(card)
    else:
        for card in hand:
            print(card)

# Main game function
def play_blackjack():
    print("Welcome to Blackjack!\n")
    deck = Deck()

    player_hand = [deck.deal(), deck.deal()]
    dealer_hand = [deck.deal(), deck.deal()]

    # Show initial hands
    print("Dealer's hand:")
    show_hand(dealer_hand, hide_first=True)

    print("\nYour hand:")
    show_hand(player_hand)
    print("Your total:", calculate_hand_value(player_hand))

    # Player turn
    while calculate_hand_value(player_hand) < 21:
        move = input("\nDo you want to [H]it or [S]tand? ").strip().lower()
        if move == 'h':
            player_hand.append(deck.deal())
            print("\nYour hand:")
            show_hand(player_hand)
            total = calculate_hand_value(player_hand)
            print("Your total:", total)
            if total > 21:
                print("You busted! Dealer wins.")
                return
        elif move == 's':
            break
        else:
            print("Invalid input. Please choose H or S.")

    # Dealer turn
    print("\nDealer's hand:")
    show_hand(dealer_hand)
    while calculate_hand_value(dealer_hand) < 17:
        print("Dealer hits...")
        dealer_hand.append(deck.deal())
        show_hand(dealer_hand)

    player_total = calculate_hand_value(player_hand)
    dealer_total = calculate_hand_value(dealer_hand)

    print(f"\nYour total: {player_total}")
    print(f"Dealer's total: {dealer_total}")

    # Determine outcome
    if dealer_total > 21 or player_total > dealer_total:
        print("You win!")
    elif player_total < dealer_total:
        print("Dealer wins.")
    else:
        print("It's a tie!")

# Run the game
if __name__ == "__main__":
    play_blackjack()