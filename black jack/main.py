import random
from art import logo

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def final_score_calculator(player_cards):
    """Calculates the final score of a player"""
    return sum(player_cards)
def winner_evaluator(playerU_cards, playerC_cards):
    """Evaluates the winner of the game"""

    if sum(playerC_cards) == sum(playerU_cards):
        print(f"Your final hand: {playerU_cards}, current score: {final_score_calculator(playerU_cards)}")
        print(f"Computer's final hand: {playerC_cards}, current score: {final_score_calculator(playerC_cards)}")
        print("It's Draw")
    elif sum(playerU_cards) == 21:
        print(f"Your final hand: {playerU_cards}, current score: {final_score_calculator(playerU_cards)}")
        print(f"Computer's final hand: {playerC_cards}, current score: {final_score_calculator(playerC_cards)}")
        print("You Win")
    elif sum(playerC_cards) > sum(playerU_cards):
        print(f"Your final hand: {playerU_cards}, current score: {final_score_calculator(playerU_cards)}")
        print(f"Computer's final hand: {playerC_cards}, current score: {final_score_calculator(playerC_cards)}")
        print("You lose 😭")
    else:
        print(f"Your final hand: {playerU_cards}, current score: {final_score_calculator(playerU_cards)}")
        print(f"Computer's final hand: {playerC_cards}, current score: {final_score_calculator(playerC_cards)}")
        print("You Win")



def blackjack():
    game_on = True
    while game_on:
        print(logo)
        play_game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
        if play_game == "y":
            computer_cards = []
            computer_cards.append(random.choice(cards))
            computer_cards.append(random.choice(cards))
            user_cards = []
            user_cards.append(random.choice(cards))
            user_cards.append(random.choice(cards))
            print(f"Your cards: {user_cards}")
            print(f"Computer's first card: {computer_cards[0]}")
            if sum(computer_cards) == 21:
                print(f"Your final hand: {user_cards}, current score: {final_score_calculator(user_cards)}")
                print(f"Computer's final hand: {computer_cards}, current score: {final_score_calculator(computer_cards)}")
                print("You lose 😭")
                blackjack()
            while sum(user_cards) < 21:
                add_cards = input("Type 'y' to get another card, type 'n' to pass: ").lower()
                if add_cards == "y":
                    user_cards.append(random.choice(cards))
                    print(f"Your cards: {user_cards}, current score: {final_score_calculator(user_cards)}")
                    if final_score_calculator(user_cards) > 21:
                        print(f"Your final hand: {user_cards}, current score: {final_score_calculator(user_cards)}")
                        print(f"Computer's final hand: {computer_cards}, current score: {final_score_calculator(computer_cards)}")
                        print("You went over. You lose 😭")
                        blackjack()
                else:
                    winner_evaluator(playerU_cards=user_cards, playerC_cards=computer_cards)
                    blackjack()
        else:
            game_on = False


blackjack()