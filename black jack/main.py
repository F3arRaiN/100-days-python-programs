import random
from art import logo

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def final_score_calculator(player_cards):
    """Calculates the final score of a player"""
    return sum(player_cards)


def winner_evaluator(playerU_cards, playerC_cards):
    """Evaluates the winner of the game"""
    u_score = final_score_calculator(playerU_cards)
    c_score = final_score_calculator(playerC_cards)

    print(f"Your final hand: {playerU_cards}, current score: {u_score}")
    print(f"Computer's final hand: {playerC_cards}, current score: {c_score}")

    if c_score == u_score:
        print("It's a Draw")
    elif u_score == 21:
        print("You Win")
    elif c_score > u_score:
        print("You lose 😭")
    else:
        print("You Win")


def blackjack():
    game_on = True
    while game_on:
        print(logo)
        play_game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
        if play_game == "y":
            computer_cards = [random.choice(cards), random.choice(cards)]
            user_cards = [random.choice(cards), random.choice(cards)]

            print(f"Your cards: {user_cards}")
            print(f"Computer's first card: {computer_cards[0]}")

            if sum(computer_cards) == 21:
                print(f"Your final hand: {user_cards}, current score: {final_score_calculator(user_cards)}")
                print(
                    f"Computer's final hand: {computer_cards}, current score: {final_score_calculator(computer_cards)}")
                print("You lose 😭")
                continue  

            while sum(user_cards) < 21:
                add_cards = input("Type 'y' to get another card, type 'n' to pass: ").lower()
                if add_cards == "y":
                    user_cards.append(random.choice(cards))
                    print(f"Your cards: {user_cards}, current score: {final_score_calculator(user_cards)}")
                    if final_score_calculator(user_cards) > 21:
                        print(f"Your final hand: {user_cards}, current score: {final_score_calculator(user_cards)}")
                        print(
                            f"Computer's final hand: {computer_cards}, current score: {final_score_calculator(computer_cards)}")
                        print("You went over. You lose 😭")
                        break  
                else:
                    winner_evaluator(playerU_cards=user_cards, playerC_cards=computer_cards)
                    break  
        else:
            game_on = False
            return 0


blackjack()
