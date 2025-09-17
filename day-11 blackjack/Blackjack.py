import random

# Card values (Ace is 11 but can also count as 1 later)
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

# Function to calculate the sum of cards in hand
def sum_cards(hand):
    total = sum(hand)
    aces = hand.count(11)  # Count how many Aces are in the hand

    # If total is over 21 and we have Aces, treat them as 1 instead of 11
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total

# Function to deal one random card
def deal_card(hand):
    hand.append(random.choice(cards))

# Function to display the final result
def result(player_hand, dealer_hand):
    player_score = sum_cards(player_hand)
    dealer_score = sum_cards(dealer_hand)

    print(f"\nYour final hand: {player_hand}, final score: {player_score}")
    print(f"Dealer's final hand: {dealer_hand}, final score: {dealer_score}")

    # Check win/lose conditions
    if player_score > 21:
        print("You went over 21. You lose! 😢")
    elif dealer_score > 21:
        print("Dealer went over 21. You win! 🎉")
    elif player_score == dealer_score:
        print("It's a draw! 🤝")
    elif player_score == 21 and len(player_hand) == 2:
        print("Blackjack! You win! 🃏🎉")
    elif dealer_score == 21 and len(dealer_hand) == 2:
        print("Dealer has Blackjack! You lose 😢")
    elif player_score > dealer_score:
        print("You win! 🎉")
    else:
        print("Dealer wins. 😢")

# Function to run one game
def game():
    player_hand = []
    dealer_hand = []

    # Initial deal (2 cards each)
    for _ in range(2):
        deal_card(player_hand)
        deal_card(dealer_hand)

    print(f"Your cards: {player_hand}, current score: {sum_cards(player_hand)}")
    print(f"Dealer's first card: [{dealer_hand[0]}]")

    # Player's turn
    while True:
        choice = input("Type 'y' to get another card, type 'n' to pass: ").lower()

        if choice == "y":
            deal_card(player_hand)
            print(f"Your cards: {player_hand}, current score: {sum_cards(player_hand)}")
            if sum_cards(player_hand) > 21:  # If player busts → stop immediately
                break
        elif choice == "n":
            break
        else:
            print("Invalid input, please type 'y' or 'n'.")

    # Dealer's turn (dealer hits until at least 17)
    while sum_cards(dealer_hand) < 17:
        deal_card(dealer_hand)

    # Show results
    result(player_hand, dealer_hand)

# Main game loop
def main():
    print("""
.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|  /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ / 
|  \/ A| /  \ |    | |_) | | (_| | (__|   <| | (_| | (__|   < 
'------| \  / |    |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_
       |  \/ A|                        _/ |                  
       '------'                       |__/   21
    """)

    while True:
        play = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
        if play == "y":
            game()
        elif play == "n":
            print("Thanks for playing! 👋")
            break
        else:
            print("Invalid input, please type 'y' or 'n'.")

# Run the program
main()
