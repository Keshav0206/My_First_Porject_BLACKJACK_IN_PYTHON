import random
import time

deck_1 = (
    "♦️A",
    "♦️2",
    "♦️3",
    "♦️4",
    "♦️5",
    "♦️6",
    "♦️7",
    "♦️8",
    "♦️9",
    "♦️10",
    "♦️J",
    "♦️Q",
    "♦️K",
    "♥️A",
    "♥️2",
    "♥️3",
    "♥️4",
    "♥️5",
    "♥️6",
    "♥️7",
    "♥️8",
    "♥️9",
    "♥️10",
    "♥️J",
    "♥️Q",
    "♥️K",
    "♠️A",
    "♠️2",
    "♠️3",
    "♠️4",
    "♠️5",
    "♠️6",
    "♠️7",
    "♠️8",
    "♠️9",
    "♠️10",
    "♠️J",
    "♠️Q",
    "♠️K",
    "♣️A",
    "♣️2",
    "♣️3",
    "♣️4",
    "♣️5",
    "♣️6",
    "♣️7",
    "♣️8",
    "♣️9",
    "♣️10",
    "♣️J",
    "♣️Q",
    "♣️K",
)

shoe = list(deck_1 + deck_1 + deck_1 + deck_1 + deck_1 + deck_1)
rem_cards = len(shoe)
random.shuffle(shoe)


def get_value(someone):
    value = 0
    ranks = {
        "A": 11,
        "2": 2,
        "3": 3,
        "4": 4,
        "5": 5,
        "6": 6,
        "7": 7,
        "8": 8,
        "9": 9,
        "10": 10,
        "J": 10,
        "Q": 10,
        "K": 10,
    }
    aces = 0

    for i in someone:
        rank = i[2:]
        value += ranks[rank]
        if rank == "A":
            aces += 1

    while value > 21 and aces > 0:
        value -= 10
        aces -= 1

    return value


def choices():
    print("1. Hit")
    print("2. Stand")
    print("3. Double")
    print("4. Surrender")


def print_hand(one_player, one_dealer):
    value_player = get_value(one_player)
    value_dealer = get_value(one_dealer)
    print(f"Your Cards: ")
    print("  ".join(one_player))
    print(f"Your Total: {value_player}")
    print()
    print(f"Dealer shows: ")
    print("  ".join(one_dealer))
    print(f"Dealer's Total: {value_dealer}")


def print_hand_d1(one_player, one_dealer):
    value_player = get_value(one_player)
    print(f"Your Cards:")
    print("  ".join(one_player))
    print(f"Your Total: {value_player}")
    print()
    print(f"Dealer shows:\n{one_dealer[0]}   ? ")


def hit(someone, i=1):
    for _ in range(i):
        hit_card = random.choice(shoe)
        shoe.remove(hit_card)
        someone.append(hit_card)
    return get_value(someone)


def re_shuffle(deck):
    deck.clear()
    deck.extend(deck_1 + deck_1 + deck_1 + deck_1 + deck_1 + deck_1)
    random.shuffle(deck)


def check_winner(s1, o1):
    s1_value = get_value(s1)
    o1_value = get_value(o1)

    if o1_value > s1_value:
        print("Dealer wins")
        return False
    elif o1_value == s1_value:
        print("Its a Tie")
        return False
    else:
        print("You win")
        return True


def payout(balance, bet, i):
    if i == "BJ":
        balance = balance + bet + (bet * 1.5)
    elif i == "tie":
        balance += bet
    elif i == "win":
        balance += bet * 2
    else:
        pass
    return balance, False


def main():
    balance = 1000
    balance = float(balance)
    is_running = True

    while is_running:
        player = list()
        player_split = list()
        dealer = list()
        valid_bet = False
        is_playing = True

        rem_cards = len(shoe)
        print(f"Number of remaming cards are :{rem_cards}")
        if rem_cards < 10:
            re_shuffle(shoe)
            rem_cards = len(shoe)

        print(f"Your Balance is: {balance:.2f}")

        while not valid_bet:

            bet = input("How much would you like to bet?: ")

            if not bet.isdigit():
                print("Invalid input")
                bet_again = input("Do you wish to bet again? (y/n): ").lower()
                if bet_again == "n":
                    is_running = False
                    break

            else:
                bet = float(bet)

                if bet > balance:
                    print("Insufficient funds")
                    bet_again = input("Do you wish to bet again? (y/n): ").lower()
                    if bet_again == "n":
                        is_running = False
                        break

                elif bet == 0:
                    print("Bet cant be zero")
                    bet_again = input("Do you wish to bet again? (y/n): ").lower()
                    if bet_again == "n":
                        is_running = False
                        break

                else:
                    balance -= bet
                    valid_bet = True
        if not is_running:
            break

        value_player = hit(player, 2)
        value_dealer = hit(dealer, 2)
        print_hand_d1(player, dealer)

        if dealer[0][2:] == "A":
            ins = input("Do you want insurance? (y/n): ")
            if ins == "y":
                ins_bet = bet / 2
                if balance >= ins_bet:
                    balance -= ins_bet
                    if value_dealer == 21 and len(dealer) == 2:
                        ins_pay = ins_bet * 2
                        print(f"You won {ins_pay}")
                        balance += ins_bet + payout
                    else:
                        print("You lost the insurance")
                else:
                    print("Insufficient funds for insurance")

        if value_player == 21 and len(player) == 2:
            if dealer[0][2:] == "A":
                print_hand(player, dealer)

                if value_dealer == 21 and len(dealer) == 2:
                    print("Both Have a blackjack")
                    print("Its a tie")
                    balance, is_playing = payout(balance, bet, "tie")

                else:
                    print("You got a natural blackjack")
                    print(f"You won {bet*1.5}")
                    balance, is_playing = payout(balance, bet, "BJ")

            else:
                print("You got a natural blackjack")
                print(f"You won {bet*1.5}")
                balance, is_playing = payout(balance, bet, "BJ")

        while is_playing:
            value_player = get_value(player)
            response = "0"
            if value_player == 21:
                response = "2"
            while response == "0":
                choices()
                response = input("What would you like to do?: (1-4) ")

                if not response.isdigit() or int(response) < 1 or int(response) > 4:
                    print("Invalid response")

            if response == "1":
                value_player = hit(player)
                print_hand_d1(player, dealer)

                if value_player > 21:
                    print("You Busted")
                    print("You Lose")
                    is_playing = False
                elif value_player == 21:
                    response = "2"
                else:
                    continue
            elif response == "2":
                print_hand(player, dealer)
                time.sleep(3)

                while value_dealer < 17:
                    value_dealer = hit(dealer)
                    print_hand(player, dealer)

                if value_dealer > 21:
                    print("Dealer Busted")
                    print(f"You Won {bet}")
                    balance, is_playing = payout(balance, bet, "win")
                elif value_dealer >= 17:

                    if check_winner(s1=player, o1=dealer):
                        balance, is_playing = payout(balance, bet, "win")
                        print(f"You won {bet}")
                    else:
                        is_playing = False
            elif response == "3":
                if balance < bet:
                    print("Insufficient funds to double")
                    continue

                balance -= bet
                bet *= 2
                value_player = hit(player)
                print_hand_d1(player, dealer)

                if value_player > 21:
                    print("You lose")
                    is_playing = False

                else:
                    while value_dealer < 17:
                        value_dealer = hit(dealer)
                        print_hand(player, dealer)

                    if value_dealer > 21:
                        print("Dealer Busted")
                        print(f"You Won {bet}")
                        balance, is_playing = payout(balance, bet, "win")
                    elif 16 < value_dealer < 22:
                        if check_winner(s1=player, o1=dealer):
                            balance, is_playing = payout(balance, bet, "win")
                            print(f"You won {bet}")
                        else:
                            is_playing = False

            elif response == "4":
                print("Dealer Wins")
                print(f"You got {bet / 2} back")
                balance += bet / 2
                is_playing = False

        stil_wanna_play = input("Do you wanna play again?: (y/n): ").lower()
        if stil_wanna_play == "y":
            continue
        else:
            is_running = False
    print("Have a nice day")


if __name__ == "__main__":
    main()
