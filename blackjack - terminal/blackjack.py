import random

print("Welcome to Blackjack!")

def play_round():

    start = 0
    card1 = 0
    card2 = 0 

    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    ranks = [("2", 2), ("3", 3), ("4", 4), ("5", 5), ("6", 6), ("7", 7), ("8", 8), ("9", 9), ("10", 10), ("Jack", 10), ("Queen", 10), ("King", 10), ("Ace", 11)]


    suit = random.choice(suits)
    rank, value = random.choice(ranks)
    card1 = (suit, rank, value)

    suit = random.choice(suits)
    rank, value = random.choice(ranks)
    card2 = (suit, rank, value)

    total = (card1, card2)

    while sum(card[2] for card in total) < 21:
        print()
        print("you start with:")
        print(f"{card1[1]} of {card1[0]} with a value of {card1[2]}")
        print(f"{card2[1]} of {card2[0]} with a value of {card2[2]}")
        print()
        print(f"your total is: {sum(card[2] for card in total)}")

        q1 = input("would you like to take or stay? (t/s): ")
        if q1 == "t":
            suit = random.choice(suits)
            rank, value = random.choice(ranks)
            card3 = (suit, rank, value)
            total += (card3,)
            print()
            print(f"you drew a {card3[1]} of {card3[0]} with a value of {card3[2]}")
            print(f"your new total is: {sum(card[2] for card in total)}")
        elif q1 == "s":
            print()
            print(f"your total is: {sum(card[2] for card in total)}")
            q1 = ""
            break
        else:
            print("please enter a valid input")
            continue

    ai_start = 0
    ai_card1 = 0
    ai_card2 = 0 

    ai_suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    ai_ranks = [("2", 2), ("3", 3), ("4", 4), ("5", 5), ("6", 6), ("7", 7), ("8", 8), ("9", 9), ("10", 10), ("Jack", 10), ("Queen", 10), ("King", 10), ("Ace", 11)]


    ai_suit = random.choice(ai_suits)
    ai_rank, ai_value = random.choice(ai_ranks)
    ai_card1 = (ai_suit, ai_rank, ai_value)

    ai_suit = random.choice(ai_suits)
    ai_rank, ai_value = random.choice(ai_ranks)
    ai_card2 = (ai_suit, ai_rank, ai_value)

    ai_total = (ai_card1, ai_card2)

    while sum(ai_card[2] for ai_card in ai_total) < 17:
        ai_suit = random.choice(ai_suits)
        ai_rank, ai_value = random.choice(ai_ranks)
        ai_card3 = (ai_suit, ai_rank, ai_value)
        ai_total += (ai_card3,)
        print()
        print(f"the dealer drew a {ai_card3[1]} of {ai_card3[0]} with a value of {ai_card3[2]}")
        print(f"the dealer's new total is: {sum(ai_card[2] for ai_card in ai_total)}")


    if sum(card[2] for card in total) > 21:
        print("you lost! your total is over 21")

    elif sum(ai_card[2] for ai_card in ai_total) > 21:
        print("you won! the dealer's total is over 21")

    elif sum(card[2] for card in total) > sum(ai_card[2] for ai_card in ai_total) and sum(card[2] for card in total) <= 21:
        print("you won! your total is higher than the dealer's")

    elif sum(card[2] for card in total) < sum(ai_card[2] for ai_card in ai_total) and sum(ai_card[2] for ai_card in ai_total) <= 21:
        print("you lost! the dealer's total is higher than yours")

    elif sum(card[2] for card in total) == sum(ai_card[2] for ai_card in ai_total) > 21:
        print("you both lost! both totals are over 21")

    elif sum(card[2] for card in total) <= 21 and sum(ai_card[2] for ai_card in ai_total) <= 21:
        print("it's a tie! both totals are equal")

    else:
        print("something went wrong")

while True:
    play_round()
    again = input("play again? (y/n): ")
    if again != "y":
        break