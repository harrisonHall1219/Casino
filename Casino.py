import random
import os
import time
import sys
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
    return " "

def overcharge(balance,mode):
    global end
    if mode.upper() == "HARD":
        if balance < 0:
            clear_screen()
            print("You're all outta cash, looks like we gotta get you outta here. boss' orders. sorry kid.")
            time.sleep(2)
            end = True
balance = 500
seed = random.randint(0, 10000)
random.seed(seed)
level = 0
totalxp = 0
strength = 0
playerDamage = [0, 0, 0, 1, 1, 1, 1, 3, 3, 3, 5, 5, 10]
# playerDamage = [30]
oppDamage = [0, 0, 0, 1, 1, 1, 1, 3, 3, 3, 5, 5, 10]
attacks = [0,1,2,3,4]
choice = "A"
totalHp = 20
xpLow = 20
xpHigh = 30
cast = 0
ryan = False
linus = False
yen = False
basher = False
guess = "a"
bet = "a"
steal = False
end = False
totalDonation = 0
mode = "easy"
losses = 0
# mode= input("Would you like to play on easy or hard mode?")
while True:
    clear_screen()
    overcharge(balance,mode)
    if end:
        sys.exit(0)
    game = input("What game would you like today? We have Blackjack, Poker, Slots, Roulette, Horse Races, or the Bar: ")
    # BlackJack
    if game.upper() == "BLACKJACK" or game.upper() == "B":
        while True:
            clear_screen()
            total = 0
            score = 0
            dealer_total = 0
            dealer_score = 0
            dealer4card=0
            dealer4suit=0
            answer = ""
            confirm = "NO"
            bet = ""
            while bet.isalpha() and confirm.upper() == "NO" or bet == "":
                bet = input("How much do you wanna bet? You have $" + str(balance) + "\n")
                if bet.isnumeric():
                    bet = int(bet)
                    if bet > balance:
                        confirm = input(
                            "If you bet more than you own, we will take your house if you lose. You still want to?")
                        if confirm != "yes":
                            "your loss"
                            bet = "a"
                            continue
                        else:
                            "alright bro"
                    break
                else:
                    if bet.upper() == "ALL":
                        bet = abs(balance)
                        break
                    if bet == "among us":
                        print("hehe")
                        os.system('color 20')
                        bet = balance
                        break
                    elif bet == "seed":
                        print(seed)
                        time.sleep(3)
                    else:
                        print("Enter a real bet.")
                        continue
            balance -= bet
            clear_screen()
            seed = random.randint(0, 10000)
            # seed = 7546
            random.seed(seed)
            suits = ["♥Hearts♥","♤Spades♤","♧Clubs♧","♦Diamonds♦"]
            hearts = [2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace"]
            spades = [2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace"]
            clubs = [2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace"]
            diamonds = [2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace"]
            deck = [hearts,spades,clubs,diamonds]
            num_cards = 2
            dealer_num_cards = 2
            cards_random = 0
            suits_random = 0
            print("Dealer: ")
            while dealer_num_cards != 0:
                suits_random = random.randint(0, 3)
                if len(deck[suits_random]) == 0:
                    suits_random += 1
                else:
                    cards_random = random.randint(0, (len(deck[suits_random])-1))
                    if dealer_num_cards == 2:
                        print(deck[suits_random][cards_random], "of", suits[suits_random])
                        dealer1card = deck[suits_random][cards_random]
                        dealer1suit = suits[suits_random]
                    else:
                        clear_screen()
                        print("Dealer:")
                        print(dealer1card,"of",dealer1suit)
                        print("?")
                        dealer2card = deck[suits_random][cards_random]
                        dealer2suit = suits[suits_random]
                    dealer_score = (deck[suits_random][cards_random])
                    dealer_num_cards -= 1
                    if type(deck[suits_random][cards_random]) == str:
                        dealer_score = 10
                    if deck[suits_random][cards_random] == "Ace":
                        eleven = 21-(11+dealer_total)
                        one = 21-(11+dealer_score)
                        if eleven >= 0:
                            dealer_score = 11
                        else:
                            dealer_score = 1
                    del deck[suits_random][cards_random]
                    print(dealer_total)
                dealer_total += dealer_score
            print("\nYou:")
            while num_cards != 0:
                suits_random = random.randint(0, 3)
                if len(deck[suits_random]) == 0:
                    suits_random += 1
                else:
                    cards_random = random.randint(0, (len(deck[suits_random])-1))
                    print(deck[suits_random][cards_random], "of", suits[suits_random])
                    time.sleep(0.5)
                    if num_cards == 2:
                        player1card = deck[suits_random][cards_random]
                        player1suit = suits[suits_random]
                    else:
                        player2card = deck[suits_random][cards_random]
                        player2suit = suits[suits_random]
                    num_cards -= 1
                    score = deck[suits_random][cards_random]
                    if type(deck[suits_random][cards_random]) == str:
                        score = 10
                    if deck[suits_random][cards_random] == "Ace":
                        eleven = 21-(11+total)
                        if 0 <= eleven:
                            score = 11
                        else:
                            score = 1
                    del deck[suits_random][cards_random]
                total += int(score)
            if total == 21:
                bet *= 2.5
                int(bet)
                print("DANG! thats a blackjack my brother! You win! You earned", bet)
                balance += bet
                time.sleep(2)
                break
            print(total)
            hit_number = 0
            dealer_hit = 0
            while total <= 21 and answer != "double down":
                answer = input("Hit or stand or Double Down?")
                if answer == "Hit" or answer == "hit":
                    hit_number += 1
                    clear_screen()
                    print("Dealer:")
                    print(dealer1card, "of", dealer1suit, "\n" + "?")
                    print(dealer_total-dealer_score, "\n")
                    print("You:")
                    print(player1card, "of", player1suit, "\n" + str(player2card), "of", player2suit)
                    suits_random = random.randint(0, 3)
                    if len(deck[suits_random]) == 0:
                        suits_random += 1
                    else:
                        cards_random = random.randint(0, (len(deck[suits_random]) - 1))
                        if 8 < cards_random < 12:
                            cards_random = 9
                        score = deck[suits_random][cards_random]
                        if type(deck[suits_random][cards_random])==str:
                            score=10
                        if deck[suits_random][cards_random] == "Ace":
                            eleven = 21 - (11 + total)
                            if 0 <= eleven:
                                score = 11
                            else:
                                score = 1
                    if hit_number == 1:
                        player3card = deck[suits_random][cards_random]
                        player3suit = suits[suits_random]
                    elif hit_number == 2:
                        player4card = deck[suits_random][cards_random]
                        player4suit = suits[suits_random]
                    elif hit_number == 3:
                        player5card = deck[suits_random][cards_random]
                        player5suit = suits[suits_random]
                    else:
                        player6card = deck[suits_random][cards_random]
                        player6suit = suits[suits_random]
                    if hit_number >= 1:
                        print(player3card, "of", player3suit)
                    if hit_number >= 2:
                        print(player4card, "of", player4suit)
                    if hit_number >= 3:
                        print(player5card, "of", player5suit)
                    if hit_number >= 4:
                        print(player6card, "of", player6suit)
                    del deck[suits_random][cards_random]
                    total += score
                    print(total)
                else:
                    if answer == "double down":
                        balance -= bet
                        bet *= 2
                        hit_number += 1
                        suits_random = random.randint(0, 3)
                        if len(deck[suits_random]) == 0:
                            suits_random += 1
                        else:
                            cards_random = random.randint(0, (len(deck[suits_random]) - 1))
                            if 8 < cards_random < 12:
                                cards_random = 9
                            score = deck[suits_random][cards_random]
                            if type(deck[suits_random][cards_random]) == str:
                                score = 10
                            if deck[suits_random][cards_random] == "Ace":
                                eleven = 21 - (11 + total)
                                if 0 <= eleven:
                                    score = 11
                                else:
                                    score = 1
                        if hit_number == 1:
                            player3card = deck[suits_random][cards_random]
                            player3suit = suits[suits_random]
                        elif hit_number == 2:
                            player4card = deck[suits_random][cards_random]
                            player4suit = suits[suits_random]
                        elif hit_number == 3:
                            player5card = deck[suits_random][cards_random]
                            player5suit = suits[suits_random]
                        else:
                            player6card = deck[suits_random][cards_random]
                            player6suit = suits[suits_random]
                        del deck[suits_random][cards_random]
                        total += score
                    print("aight")
                    clear_screen()
                    while dealer_total < 17:
                        dealer_hit += 1
                        clear_screen()
                        print("Dealer:")
                        print(dealer1card, "of", dealer1suit, "\n" + str(dealer2card), "of", dealer2suit)
                        if dealer_hit == 0:
                            time.sleep(0.5)
                        if len(deck[suits_random]) == 0:
                            suits_random += 1
                        else:
                            cards_random = random.randint(0, (len(deck[suits_random]) - 1))
                            if dealer_hit == 1:
                                dealer3card = deck[suits_random][cards_random]
                                dealer3suit = suits[suits_random]
                            elif dealer_hit == 2:
                                dealer4card = deck[suits_random][cards_random]
                                dealer4suit = suits[suits_random]
                            elif dealer_hit == 3:
                                dealer5card = deck[suits_random][cards_random]
                                dealer5suit = suits[suits_random]
                            else:
                                dealer6card = deck[suits_random][cards_random]
                                dealer6suit = suits[suits_random]
                            if dealer_hit >= 1:
                                print(dealer3card, "of", dealer3suit)
                            if dealer_hit >= 2:
                                print(dealer4card, "of", dealer4suit)
                            if dealer_hit >= 3:
                                print(dealer5card, "of", dealer5suit)
                            if dealer_hit >= 4:
                                print(dealer6card, "of", dealer6suit)
                                time.sleep(0.5)
                            dealer_score = (deck[suits_random][cards_random])
                            if type(deck[suits_random][cards_random]) == str:
                                dealer_score = 10
                            if deck[suits_random][cards_random] == "Ace":
                                eleven = 21 - (11 + dealer_total)
                                if 0 <= eleven:
                                    dealer_score = 11
                                else:
                                    dealer_score = 1
                        del deck[suits_random][cards_random]
                        dealer_total += dealer_score
                        print(dealer_total,"\n")
                        time.sleep(1)
                    clear_screen()
                    print("Dealer:")
                    print(dealer1card, "of", dealer1suit, "\n" + str(dealer2card), "of", dealer2suit)
                    if dealer_hit >= 1:
                        print(dealer3card, "of", dealer3suit)
                    if dealer_hit >= 2:
                        print(dealer4card, "of", dealer4suit)
                    if dealer_hit >= 3:
                        print(dealer5card, "of", dealer5suit)
                    if dealer_hit >= 4:
                        print(dealer6card, "of", dealer6suit)
                    print(dealer_total,"\n")
                    print("You:")
                    print(player1card,"of",player1suit,"\n"+str(player2card),"of",player2suit,)
                    if hit_number >= 1:
                        print(player3card, "of", player3suit)
                    if hit_number >= 2:
                        print(player4card, "of", player4suit)
                    if hit_number >= 3:
                        print(player5card, "of", player5suit)
                    if hit_number >= 4:
                        print(player6card, "of", player6suit)
                    print(total)
                    time.sleep(1)
                    if (dealer_total < total) or dealer_total > 21 >= total:
                        bet *= 2
                        print("You Win!!!!!!!!!","You earned $"+str(bet))
                        balance += bet
                        time.sleep(1)
                        break
                    elif dealer_total > total:
                        print("nah you lose")
                        time.sleep(1)
                        losses += bet
                        break
                    elif dealer_total == total:
                        print("thats a push, you get your money back")
                        balance += bet
                        time.sleep(1)
                        break
            if total > 21:
                print("You busted, sorry kid.")
                time.sleep(1)
                losses += bet
            overcharge(balance, mode)
            if end:
                sys.exit(0)
            cont = input('Play again?')
            if cont.upper() == "NO":
                break


    # Poker
    if game.upper() == "POKER" or game.upper() == "P":
        while True:
            small_blind = 50
            big_blind = 100
            blinds = [small_blind,big_blind]
            bet = "A"
            dealer4card=0
            dealer4suit=0
            dealer2card=0
            dealer2suit=0
            dealer5card = 0
            dealer5suit = 0
            answer = ""
            clear_screen()
            seed = random.randint(0, 10000)
            # seed = 7546
            random.seed(seed)
            suits = ["♥Hearts♥","♤Spades♤","♧Clubs♧","♦Diamonds♦"]
            hearts = [2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace"]
            spades = [2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace"]
            clubs = [2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace"]
            diamonds = [2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace"]
            regular = [2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace"]
            deck = [hearts,spades,clubs,diamonds]
            num_cards=2
            dealer_num_cards=0
            cards_random=0
            suits_random=0
            print("You:")
            while num_cards != 0:
                suits_random = random.randint(0, 3)
                if len(deck[suits_random]) == 0:
                    suits_random += 1
                else:
                    cards_random = random.randint(0, (len(deck[suits_random]) - 1))
                    print(deck[suits_random][cards_random], "of", suits[suits_random])
                    time.sleep(0.5)
                    if num_cards == 2:
                        player1card = deck[suits_random][cards_random]
                        player1suit = suits[suits_random]
                    else:
                        player2card = deck[suits_random][cards_random]
                        player2suit = suits[suits_random]
                    num_cards -= 1
                    del deck[suits_random][cards_random]
            print("\nPlayer 2:")
            print("?")
            num_cards = 2
            while num_cards != 0:
                suits_random = random.randint(0, 3)
                if len(deck[suits_random]) == 0:
                    suits_random += 1
                else:
                    cards_random = random.randint(0, (len(deck[suits_random]) - 1))
                    # print(deck[suits_random][cards_random], "of", suits[suits_random])
                    time.sleep(0.5)
                    if num_cards == 2:
                        opp1card = deck[suits_random][cards_random]
                        opp1suit = suits[suits_random]
                    else:
                        opp2card = deck[suits_random][cards_random]
                        opp2suit = suits[suits_random]
                    num_cards -= 1
                    del deck[suits_random][cards_random]
            your_blind = random.randint(0,1)
            while True:
                if blinds[your_blind] == big_blind:
                    print("You are the Big Blind, you must bet more than",big_blind)
                else:
                    print("You are the Small Blind, you must bet more than",small_blind)
                bet = input("How much do you wanna bet? You have $" + str(balance) + "\n")
                if bet.upper() == "RYAN" and ryan:
                    clear_screen()
                    print("Yeah, its me. I've heard you're trying to set something up. I've been waiting for someone to bring me back in.")
                    print("If you want to pull this off, you're going to need Linus. Try asking for \"Linus\" at the roulette wheel when they ask what number you want. He should be there.")
                    input("Got it?")
                    linus = True
                    bet = 0
                    break
                elif bet.upper() == "ALL":
                    bet = abs(balance)
                    break
                elif bet.isnumeric():
                    bet = int(bet)
                    if bet >= blinds[your_blind]:
                        break
                    else:
                        bet = "a"
                        continue
                elif bet.upper() == "NO":
                    bet = "NO"
                    break
                else:
                    print("Enter a real bet.")
            if bet == "NO":
                bet = "A"
                break
            if bet > balance:
                confirm = input("If you bet more than you own, we will take your house if you lose. You still want to?")
                if confirm != "yes":
                    "your loss"
                if confirm == "yes":
                    "alright bro"
                if confirm == "among us":
                    os.system('color 20')
                if confirm == "seed":
                    print(seed)
                    time.sleep(3)
            balance -= bet
            clear_screen()
            dealer_hit = -1
            done = 0
            while True:
                clear_screen()
                print("You:")
                print(player1card, "of", player1suit, "\n" + str(player2card), "of", player2suit, "\n")
                print("Player 2:")
                print("?")
                print("Dealer:")
                while done < 4:
                    while dealer_hit <= 5:
                        dealer_hit += 1
                        suits_random = random.randint(0, 3)
                        if len(deck[suits_random]) == 0:
                            suits_random += 1
                        else:
                            cards_random = random.randint(0, (len(deck[suits_random]) - 1))
                            if dealer_hit == 0:
                                dealer1card = deck[suits_random][cards_random]
                                del deck[suits_random][cards_random]
                                dealer1suit = suits[suits_random]
                                print(dealer1card, "of", dealer1suit)
                            if dealer_hit == 1:
                                dealer2card = deck[suits_random][cards_random]
                                dealer2suit = suits[suits_random]
                                del deck[suits_random][cards_random]
                                print(dealer2card, "of", dealer2suit)
                                time.sleep(0.5)
                            elif dealer_hit == 2:
                                dealer3card = deck[suits_random][cards_random]
                                dealer3suit = suits[suits_random]
                                del deck[suits_random][cards_random]
                                print(dealer3card, "of", dealer3suit)
                                time.sleep(0.5)
                                if dealer_hit == 2:
                                    break
                            elif dealer_hit == 3:
                                dealer4card = deck[suits_random][cards_random]
                                dealer4suit = suits[suits_random]
                                del deck[suits_random][cards_random]
                                print(dealer1card, "of", dealer1suit)
                                print(dealer2card, "of", dealer2suit)
                                print(dealer3card, "of", dealer3suit)
                                print(dealer4card, "of", dealer4suit)
                                time.sleep(0.5)
                                if dealer_hit == 3:
                                    break
                            elif dealer_hit == 4:
                                dealer5card = deck[suits_random][cards_random]
                                dealer5suit = suits[suits_random]
                                del deck[suits_random][cards_random]
                                print(dealer1card, "of", dealer1suit)
                                print(dealer2card, "of", dealer2suit)
                                print(dealer3card, "of", dealer3suit)
                                print(dealer4card, "of", dealer4suit)
                                print(dealer5card, "of", dealer5suit)
                                time.sleep(0.5)
                        time.sleep(1)
                    done += 1
                    if done == 3:
                        break
                    raise_ = input(f"Would you like to raise your bet of {bet}? You have ${balance}. If not, type 'check'\nIf you would like to fold, type 'Fold'. \n")
                    if raise_.isnumeric():
                        raise_ = int(raise_)
                        bet += raise_
                        balance -= raise_
                        break
                    elif raise_.upper() == 'CHECK' or raise_.upper() == "C":
                        raise_ = 0
                        bet += raise_
                        balance -= raise_
                        break
                    elif raise_.upper() == "FOLD" or raise_.upper() == 'F':
                        raise_ = 'FOLD'
                        break
                    elif raise_.upper() == "ALL":
                        raise_ = balance
                        balance -= raise_
                        break
                    else:
                        print("Enter a real bet.")
                if raise_ == 'FOLD':
                    break
                if done == 3:
                    break
            # player1card = 2
            # player2card = 3
            # opp1card = "King"
            # opp2card = "Queen"
            # dealer1card = 5
            # dealer2card = "Ace"
            # dealer3card = 4
            # dealer4card = 10
            # dealer5card = "Jack"

            clear_screen()
            if raise_ == "FOLD":
                print("Reveal!")
                print("You:", "*" * 15, "Player 2:")
                print(player1card, "of", player1suit, "*" * 5, opp1card, "of", opp1suit, "\n" + str(player2card), "of",player2suit, "*" * 5, opp2card, "of", opp2suit, )
                print(f"{'You Folded..':>5}")
                time.sleep(3)
                break
            print("Dealer:")
            print(dealer1card,"of",dealer1suit,dealer2card,"of",dealer2suit,dealer3card,"of",dealer3suit,dealer4card,"of",dealer4suit,dealer5card,"of",dealer5suit,"\n"*2)
            print(f'{"You:":*<25} {"Player 2:"}')
            print(f'{player1card} of {player1suit :<15} { opp1card} of {opp1suit}\n{player2card} of {player2suit :<15} { opp2card} of {opp2suit}')
            time.sleep(0.5)
            for x in range(2):
                if x == 1:
                    player1card = opp1card
                    player1suit = opp1suit
                    player2card = opp2card
                    player2suit = opp2suit
                    turn = "Player 2"
                else:
                    turn = "You"
                total_cards = [dealer1card, dealer2card, dealer3card, dealer4card, dealer5card, player1card,player2card, opp1card, opp2card]
                for i, card in enumerate(total_cards):
                    if card == "Ace":
                        total_cards[i] = 14
                    if card == "King":
                        total_cards[i] = 13
                    if card == "Queen":
                        total_cards[i] = 12
                    if card == "Jack":
                        total_cards[i] = 11
                if x == 0:
                    high1 = total_cards[-4]
                    high2 = total_cards[-3]
                    opphigh1 = total_cards[-2]
                    opphigh2 = total_cards[-1]
                # print(turn)
                # print(total_cards)
                all_suits = [dealer1suit,dealer2suit,dealer3suit,dealer4suit,dealer5suit,player2suit,player1suit]
                all_cards = total_cards[:-2]
                all_pairs = []
                suits_all = []
                highs = [high1,high2,opphigh1,opphigh2]
                oppHigh = max(opphigh1, opphigh2)
                high = max(high1, high2)
                lowHigh = min(high1,high2)
                lowOppHigh = min(opphigh1, opphigh2)
                if high > 10:
                    if high == 11:
                        highCard = "Jack"
                    if high == 12:
                        highCard = "Queen"
                    if high == 13:
                        highCard = "King"
                    if high == 14:
                        highCard = "Ace"
                else:
                    highCard = high
                if oppHigh > 10:
                    if oppHigh == 11:
                        oppHighCard = "Jack"
                    if oppHigh == 12:
                        oppHighCard = "Queen"
                    if oppHigh == 13:
                        oppHighCard = "King"
                    if oppHigh == 14:
                        oppHighCard = "Ace"
                else:
                    oppHighCard = oppHigh

                for x in all_cards:
                    # Counts if there is a pair
                    pair = all_cards.count(x)
                    # Makes a list of how often each card appears
                    all_pairs.append(pair)
                # Finds the largest quantity of one card
                all_pairs.sort(reverse=True)
                pairs = all_pairs[0]
                # Finds second highest
                two_pairs = 0
                for x in all_pairs:
                    if x >= 2:
                        two_pairs += 0.5
                # Straights
                straight = 0
                counter = 1
                all_cards.sort(reverse=True)
                # print(all_cards)
                for x in range(2):
                    for s in range(len(all_cards)):
                        if straight == 4:
                            break
                        straight = 0
                        counter = 1
                        while counter < 6:
                            if straight == 4:
                                break
                            if all_cards[s] - counter in all_cards:
                                straight += 1
                                # print(all_cards[s], all_cards[s] - counter, all_cards[s] - counter in all_cards, "Straight:", straight)
                            elif straight < 4:
                                straight = 0
                            counter += 1
                    for y in range(len(all_cards)):
                        if all_cards[y] == 1:
                            all_cards[y] = 14
                        if all_cards[y] == 14:
                            all_cards[y] = 1

                for y in all_suits:
                    suitMatch = all_suits.count(y)
                    suits_all.append(suitMatch)
                    suit_match = max(suits_all)
                if straight == 4 and suit_match >= 5:
                    if turn == "You":
                        yourHand = "Straight Flush!!"
                        score = 9
                    else:
                        oppHand = "Straight Flush!!"
                        oppScore = 9
                elif pairs == 4:
                    if turn == "You":
                        yourHand = "4 of a Kind!"
                        score = 8
                    else:
                        oppHand = "4 of a Kind!"
                        oppScore = 8
                elif two_pairs >= 2 and pairs >= 3:
                    if turn == "You":
                        yourHand = "Full House!"
                        score = 7
                    else:
                        oppHand = "Full House!"
                        oppScore = 7
                elif suit_match >= 5:
                    if turn == "You":
                        yourHand = "Flush!"
                        score = 6
                    else:
                        oppHand = "Flush"
                        oppScore = 6
                elif straight >= 4:
                    if turn == "You":
                        yourHand = "Straight!"
                        score = 5
                    else:
                        oppHand = "Straight!"
                        oppScore = 5
                elif pairs == 3:
                    if turn == "You":
                        yourHand = "3 of a Kind!"
                        score = 4
                    else:
                        oppHand = "3 of a Kind!"
                        oppScore = 4
                elif two_pairs >= 2 and pairs != 1:
                    if turn == "You":
                        yourHand = "Two Pair!"
                        score = 3
                    else:
                        oppHand = "Two Pair!"
                        oppScore = 3
                elif pairs == 2:
                    if turn == "You":
                        yourHand = "Pair!"
                        score = 2
                    else:
                        oppHand = "Pair!"
                        oppScore = 2
                else:
                    if turn == "You":
                        yourHand = "High Card " + str(highCard)
                        score = 1
                    else:
                        oppHand = "High Card " + str(oppHighCard)
                        oppScore = 1
            print("Reveal! \n")
            print("You:", end = "         ")
            print("Player 2:")
            print(f"{yourHand:<10}", f"{oppHand:>10}")
            if score == oppScore:
                if high > oppHigh:
                    print(f"{'You Win!':>5}")
                    balance += bet * 2
                elif high == oppHigh:
                    if lowHigh > lowOppHigh:
                        print(f"{'You Win!':>5}")
                        balance += bet * 2
                    elif lowHigh == lowOppHigh:
                        print(high1,high2)
                        print(opphigh1,opphigh2)
                        print(lowHigh,lowOppHigh)
                        print(f"{'Its a Tie!':>5}")
                        balance += bet
                    else:
                        print(f"{'You lose!':>5}")
                        losses += bet
                else:
                    print(f"{'You lose!':>5}")
            elif score > oppScore:
                print("You win!")
                balance += bet*2
            else:
                print(f"{'You lose!':>5}")
            time.sleep(2)
            losses += bet
            overcharge(balance, mode)
            if end:
                sys.exit(0)
            cont = input('Play again?')
            if cont.upper() == "NO":
                break


    # Slots
    if game.upper() == "SLOTS"or game.upper() == "S":
        print("You have",balance,"dollars.")
        fruits = ["🍇","🍉","🍒","🍎"," 𝟕"]
        while True:
            clear_screen()
            while True:
                bet = input("How much do you wanna bet? You have $" + str(balance) + "\n")
                if bet.isnumeric():
                    bet = int(bet)
                    break
                elif bet.upper() == "ALL":
                    bet = abs(balance)
                    break
                elif yen and bet.upper() == "YEN":
                    print("I'm in. Go find Basher next, he's at the bar. put in your order as \"Da Bomb\", he'll understand.")
                    input("Yeah?")
                    basher = True
                else:
                    print("Enter a real bet.")
            balance -= bet
            slot1 = random.randint(0, len(fruits)-1)
            slot2 = random.randint(0, len(fruits)-1)
            slot3 = random.randint(0, len(fruits)-1)
            for x in range(10):
                clear_screen()
                slot1 = random.randint(0, len(fruits) - 1)
                slot2 = random.randint(0, len(fruits) - 1)
                slot3 = random.randint(0, len(fruits) - 1)
                print("   ___[=SLOTS=]____")
                print("  |================|")
                print("  [",fruits[slot1],"][",fruits[slot2],"][",fruits[slot3],"]")
                print("  |================|")
                print("  |________________|")
                print(" /~~~~~~~~~~~~~~~~~~\ ")
                print("|====================|")
                print("|==[--------------]==|")
                print("|____________________|")
                time.sleep(0.4+(x*0.03))
            if fruits[slot1] == fruits[slot2] and fruits[slot2] == fruits[slot3]:
                balance += int(bet*2)
                print("DANG IT! yeah you got it.you got",(bet*2))
            elif fruits[slot1] == fruits[slot2] or fruits[slot2] == fruits[slot3] or fruits[slot1] == fruits[slot3]:
                balance += int(bet*1.5)
                print("pretty close. you got",bet*1.5,"dollars.")
            else:
                print("hah. idiot.")
                losses += bet
            print("You have",balance,"dollars.")
            overcharge(balance, mode)
            if end:
                sys.exit(0)
            cont = input('Play again?')
            if cont.upper() == "NO":
                break


    # Roulette
    if game.upper() == "ROULETTE" or game.upper() == "R":
        land = random.randint(0, 35)
        ball = land
        moves = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28,
                 29, 30, 31, 32, 33, 34, 35]
        guess = "a"
        bet = "a"

        def circle():
            row1 = ["                    ",str(moves[28]) + "   " + str(moves[27]) + "   " + str(moves[26]) + "   " + str(moves[25]) + "   " + str(moves[24]) + "   " + str(moves[23])+" "]
            row2 = ["              ", moves[29],"                                   ",moves[22]]
            row3 = ["        ", moves[30],"                                             ",moves[21]]
            row4 = ["    ", moves[31], "                                                     ",moves[20]]
            row5 = [moves[32], "                                                               ", moves[19]]
            row6 = [moves[33], "                                                                ", moves[18]]
            row7 = [moves[34], "                                                                ", moves[17]]
            row8 = [moves[35], "                           ROULETTE                             ", moves[16]]
            row9 = [moves[0], "                                                                ", moves[15]]
            row10 = [moves[1], "                                                               ", moves[14]]
            row11 = ["    ", moves[2], "                                                     ",moves[13]]
            row12 = ["         ", moves[3], "                                             ",moves[12]]
            row13 = ["              ", moves[4],"                                   ", moves[11]]
            row14 = ["                   ", str(moves[5]) + "    " + str(moves[6]) + "    " + str(moves[7]) + "    " + str(moves[8]) + "    " + str(moves[9]) + "    " + str(moves[10])+" "]

            wheel = [row1, row2, row3, row4, row5, row6, row7, row8, row9, row10, row11, row12, row13, row14]
            for x in wheel:
                for y in x:
                    print(y, end=" ")
                print("\n")

        while True:
            clear_screen()
            guess = "a"
            evenOrOdd = "a"
            options = ["EVEN","ODD"]
            while evenOrOdd.upper() not in options:
                evenOrOdd = input("Would you like to guess if it will land on an even or odd number? It pays 1 to 1. ")
            while guess.isalpha() or guess == "":
                guess = (input("Would you like to guess on a specific number? If you're right, it pays 35 to 1. "))
                if guess.isnumeric():
                    guess = int(guess)
                    break
                elif linus and guess.upper() == "LINUS":
                    clear_screen()
                    print("Hey man, how'd you find me? \nDang it, Ryan. I know what you're trying to set up.")
                    print("Good news for you, I'm bored and want money. I'm in. But for a mission like this, you're gonna need someone agile.")
                    print("I think Yen is around here somewhere. Go ask for \"Yen\" at the slot machines, he can help us.")
                    input("Understand?")
                    yen = True
                    bet = 0
                else:
                    print("Please enter a valid guess")
            while True:
                bet = input("How much do you wanna bet? You have $" + str(balance) + "\n")
                if bet.upper() == "ALL":
                    bet = abs(balance)
                    break
                elif bet.isnumeric():
                    bet = int(bet)
                    break
                else:
                    print("Enter a real bet.")
            balance -= bet

            for a in range(land + 20):
                moves[ball] = ball
                ball += 1
                if ball == len(moves):
                    ball = 0
                moves[ball] = "⬤"
                clear_screen()
                circle()
                time.sleep(0.5 * (a / (land + 30)))
            print(str(ball) + " Is The Winner!")
            if ball == guess:
                bet *= 35
                print("WOAH! you got it! you got 35x your bet,", bet)
                balance += bet
            elif ball % 2 == 0 and evenOrOdd.upper() == "EVEN":
                bet *= 2
                print("You win! You get $" + str(bet))
                balance += bet
            elif ball % 2 == 1 and evenOrOdd.upper() == "ODD":
                print("You win! You get $" + str(bet))
                balance += bet
            else:
                print("You lost :(")
                losses += bet
            overcharge(balance, mode)
            if end:
                sys.exit(0)
            cont = input("Play again?")
            if cont.upper() == "NO":
                break


    # Bar
    if game.upper() == "BAR" or game.upper() == "THE BAR":
        # Bar
        import random
        import time
        danny = False
        while True:
            levelcap = level * 3 + 20
            hp = totalHp
            oppHp = 20
            if mode.upper() == "HARD":
                oppHp = 23
                oppDamage.append(10)
            turn = "You"
            s = ("Punch", "Switch 'em Down!", "Kick", "Bite", "Hit 'em with a bottle")
            menu = [[0, "MILK", 1.00], [1, "CHOCOLATE MILK", 2.00], [2, "COKE ZERO", 2.50], [3, "DIET COKE", 0.50],
                    [4, "VODKA", 7.00], [5, "WATER WITH ICE", 0.00], [6, "APPLE JUICE", 0.75], [7, "EVIL DRINK", 0.00]]
            clear_screen()
            print("*" * 7, "MENU:", "*" * 7)
            for index, x, price in menu:
                print(f"{index}. {x:^20} ${price}")
            print("What would you like today? We have a wide selection of beverages! (non-alcoholic of course)")
            while True:
                order = input("Just say the menu number you'd like to order. ")
                if order.isnumeric():
                    order = int(order)
                    break
                elif order.upper() == "DA BOMB" and basher:
                    clear_screen()
                    print("Understood. I haven't done this in a long time. I'm down, lets go make some money. \nYou've got the whole group together now.\nGo see Danny again by typing \"Steal\" in the main menu.")
                    basher = True
                else:
                    print("Please enter a number order on the menu.")
            print("You bought the", menu[order][1])
            balance -= menu[order][2]
            print("You now have", balance)
            if order == 7:
                print("And you're evil now")
            time.sleep(1.5)
            if not steal and not danny:
                steal_chance = random.randint(0,4)
            else:
                steal_chance = 7
            if steal_chance == 3:
                clear_screen()
                print("*A man sits across from you*")
                time.sleep(1.4)
                print("Hey, I'm Danny, Danny Ocean. I'd like to talk to you about something. Type \"Steal\" into the main menu so we can talk.")
                print("I have a plan and it could really use someone with your skill set.")
                input("Understand?")
                danny = True
            else:
                fight = input("That guy over there is looking at you funny. you gonna do something about it?")
                if fight.upper() == "YES":
                    # Bar Fights
                    def castSpell(s,strength,playerDamage, oppDamage,choice):
                        if turn == "You":
                            for index, x in enumerate(s):
                                print(index, x)
                            while choice not in attacks:
                                choice = input("Pick an attack to use!")
                                if choice.isnumeric():
                                    choice = int(choice)
                                else:
                                    print("Pick a valid attack")
                            spell = s[choice]
                        else:
                            spell = s[random.randint(0, 4)]
                        damage = random.choice(playerDamage)
                        enemyAttack = random.choice(oppDamage)
                        if damage > 0 and turn == "You":
                            damage += strength
                            print(f"{turn} attacked with {spell} and {turn} did {damage} damage\n")
                            time.sleep(0.2)
                            return damage
                        elif enemyAttack > 0 and turn == "Enemy":
                            print(f"{turn} attacked with {spell} and {turn} did {enemyAttack} damage\n")
                            time.sleep(0.2)
                            return enemyAttack
                        else:
                            print(f"{turn} attacked with {spell} and {turn} missed!\n")
                            return 0

                    while oppHp > 0 and hp > 0:
                        clear_screen()
                        print("-" * 20)
                        xp = random.randint(xpLow, xpHigh)
                        print("YOU ATTACK!")
                        turn = "You"
                        oppHp -= castSpell(s,strength,playerDamage, oppDamage,choice)
                        oppHpCounter = oppHp
                        print(f"ENEMY ATTACKS!")
                        turn = "Enemy"
                        hp -= castSpell(s,strength,playerDamage, oppDamage,choice)
                        hpCounter = hp
                        print(f"HP:")
                        while hpCounter > 0:
                            print("|##", end="")
                            hpCounter -= 1
                        print(hp)
                        print("\nEnemy:")
                        while oppHpCounter > 0:
                            print("|##", end="")
                            oppHpCounter -= 1
                        print(oppHp)
                        if oppHp <= 0:
                            print("lets freaking GOOOOOOOOOOOOOOO")
                            wallet = random.randint(50,120)
                            print("You took some of his money as payment. You gained $"+str(wallet))
                            time.sleep(2)
                            balance += wallet
                            totalxp += xp
                            clear_screen()
                            print(f"You earned {xp} xp! You now have {totalxp} total xp")
                            if totalxp >= levelcap:
                                totalxp -= levelcap
                                level += 1
                                print(f"You leveled up! You're level {level} now!")
                                levelup = input(f"Would you like to level up your strength, your crit chance, your knowledge, or your health?")
                                if levelup.upper() == "CRIT CHANCE" or levelup.upper() == "CRIT" or levelup.upper() == "C":
                                    playerDamage.append(10)
                                    print("You increased your crit chance! Your crit chance is now",round((playerDamage.count(10)/len(playerDamage))*100,2),"percent.")
                                elif levelup.upper() == "HEALTH" or levelup.upper() == "HP" or levelup.upper() == "H":
                                    totalHp += 1
                                    print("You increased your health! You now have",totalHp,"HP")
                                elif levelup.upper() == "KNOWLEDGE" or levelup.upper() == "K":
                                    xpLow += 10
                                    xpHigh += 10
                                    print("You increased your knowledge! You now get higher amounts of XP!")
                                else:
                                    strength += 0.5
                                    print(f"You leveled up strength! Your strength is now",strength)
                            break
                        if hp <= 0:
                            print("You are like so bad at this.")
                            print("You got knocked out real bad. that guy took half your money.")
                            losses += balance * 0.5
                            balance *= 0.5
                            balance = int(balance)
                            time.sleep(2)
                            break
                        input("\n*Enter*")
                else:
                    print("probably smart..")

            cont = input("Stay a little longer?")
            if cont.upper() == "NO":
                break


    # Horse
    if game.upper() == "HORSE" or game.upper() == "HORSE RACE" or game.upper() == "H":
        def track(pos1, pos2, pos3):
            print("|   1  |   2  |   3  |")
            for x in range(len(pos1) - 2):
                print("| ", pos1[x], " | ", pos2[x], " | ", pos3[x], " | ")
            print("#######################")
            print("#######################")
            time.sleep(0.16)
        while True:
            clear_screen()
            movement = 1
            guess = "A"
            while guess.isalpha() or guess == "":
                guess = input("wanna bet on the ponies? horse 1, 2, or 3? \n")
                if guess.isnumeric():
                    guess = int(guess)
                    break
                else:
                    print("pick a real horse we got")
            if guess == 2:
                print("nice choice")
            while True:
                bet = input("how much are ya bettin? you have " + str(balance) + " in ya pocket \n")
                cheat = False
                if bet.isnumeric():
                    bet = int(bet)
                    if bet == 6767:
                        print(
                            "ah. i see. dont go telling nobody about this. its 500 to juice up that horse of yours. pleasure doing business with ya.")
                        balance -= 500
                        cheat = True
                        time.sleep(2)
                    balance -= bet
                    break
                elif bet.upper() == "ALL":
                    bet = abs(balance)
                    balance -= bet
                    break
            position1 = 0
            position2 = 0
            position3 = 0
            positions = [position1, position2, position3]
            horse1track = ["🐎", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  "]
            horse2track = ["🐎", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  "]
            horse3track = ["🐎", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  ", "  "]
            clear_screen()
            track(horse1track,horse2track,horse3track)
            time.sleep(1.5)
            while position1 < len(horse1track) - 2 and position2 < len(horse1track) - 2 and position3 < len(
                    horse1track) - 2:
                clear_screen()
                print("BANG!")
                horse_move = random.randint(0, 2)
                if horse_move == 0:
                    horse1track[position1] = "  "
                    position1 += 1
                    if horse_move == guess - 1 and cheat is True:
                        position1 += 1
                    horse1track[position1] = "🐎"
                elif horse_move == 1:
                    horse2track[position2] = "  "
                    if horse_move == guess - 1 and cheat is True:
                        position2 += 1
                    position2 += 1
                    horse2track[position2] = "🐎"
                else:
                    horse3track[position3] = "  "
                    if horse_move == guess - 1 and cheat is True:
                        position3 += 1
                    position3 += 1
                    horse3track[position3] = "🐎"
                track(horse1track,horse2track,horse3track)
                if position1 < len(horse1track) - 2 and position2 < len(horse1track) - 2 and position3 < len(horse1track) - 2:
                    time.sleep(0.75)
                if position1 >= len(horse1track) - 2:
                    print("Horse 1 Wins!!")
                    if guess - 1 == 0:
                        print("You win!! you got $"+ str(bet * 2))
                        balance += bet * 2
                    else:
                        print("looks like you lost, sorry kid")
                        losses += bet
                    break
                if position2 >= len(horse1track) - 2:
                    print("Horse 2 Wins!!")
                    if guess - 1 == 1:
                        print("You win!! you got $"+ str(bet * 2))
                        balance += bet * 2
                    else:
                        print("looks like you lost, sorry kid")
                        losses += bet
                    break
                if position3 >= len(horse1track) - 2:
                    print("Horse 3 Wins!!")
                    if guess - 1 == 2:
                        print("Ya win!! you got $"+ str(bet * 2))
                        balance += bet * 2
                    else:
                        print("looks like you lost, sorry kid")
                        losses += bet
                    break
            overcharge(balance, mode)
            if end:
                sys.exit(0)
            cont = input("Bet again?")
            if cont.upper() == "NO":
                break


    #Hotline
    if game.upper() == "HOTLINE" or game.upper() == "THE HOTLINE":
        clear_screen()
        input("Hello there, we're the Gambling Hotline. What seems to be the problem today?")
        stop = input("Oh that sounds awful, thank you for reaching out. We recommend closing out of the program. Can you do that for us?")
        if stop.upper() == "YES":
            print("You made the right choice.")
            time.sleep(2)
            break
        else:
            print("I'm really sorry about that. Good luck.")
            time.sleep(2)


    # Charity
    if game.upper() == "CHARITY":
        clear_screen()
        while True:
            donation = input("How much would you like to donate to the Needy Gambler's Foundation? You have $" + str(balance) + ".\n")
            if donation.isnumeric():
                donation = int(donation)
                if donation == 0:
                    print("You evil, evil, person. You need to find God. Really, you do. type \"God\" in the main menu to find him.")
                    time.sleep(4)
                    break
                balance -= donation
                totalDonation += donation
                print("Thank you so so much for your generous donation to the NGF. They'll greatly appreciate this money.")
                time.sleep(4)
                break
            elif donation.upper() == "ALL":
                donation = abs(balance)
                balance -= donation
                totalDonation += donation
                print("Thank you so so much for your generous donation to the NGF. They'll greatly appreciate this money.")
                time.sleep(4)
                break
            elif donation.upper() == "NONE":
                print("You evil, evil, person. You need to find God. Really, you do. type \"God\" in the main menu to find him.")
                time.sleep(4)
                break


    # God
    if game.upper() == "GOD":
        clear_screen()
        print("""        I am the LORD your God; you shall not have strange gods before me.
        You shall not take the name of the LORD your God in vain.
        Remember to keep holy the LORD’s Day.
        Honor your father and mother.
        You shall not kill.
        You shall not commit adultery.
        You shall not steal.
        You shall not bear false witness against your neighbor.
        You shall not covet your neighbor’s wife.
        You shall not covet your neighbor’s goods.""")
        input("        \nNow spread the word, my child.")


    # Cheat
    if game.upper() == "CHEAT":
        balance += 50000


    # Steal
    if game.upper() == "STEAL":
        clear_screen()
        if basher:
            print("Well, I didn't think it was possible but you did it. You got the gang together. Good to see you guys.")
            print("This may be hard but we all know our roles. Lets go get some money.")
            remorse = input("You sure you want to go through with this?")
            if remorse.upper() == "YES":
                clear_screen()
                time.sleep(1)
                print("*CRASH*")
                time.sleep(1)
                clear_screen()
                time.sleep(0.5)
                print("*BANG*")
                time.sleep(1.3)
                clear_screen()
                print("*WOOSH*")
                time.sleep(0.6)
                clear_screen()
                robbery = random.randint(0, 9)
                if robbery == 3:
                    print("*SIRENS*")
                    print("You got caught! You are going to jail a longgg time buddy.")
                    time.sleep(100)
                else:
                    time.sleep(1.5)
                    print("You made it out!")
                    time.sleep(0.8)
                    print("You successfully STOLE $10,000,000!!")
                    balance += 10000000
                    print("Well done boys.")
                    time.sleep(2)
                    ryan = False
                    linus = False
                    yen = False
                    basher = False
                    input('*ENTER*')
        else:
            steal = True
            print("Glad you could make it. Here's what I wanted to talk to you about: I have a plan to make the biggest casino\nrobbery in history, $10,000,000.")
            print("But don't worry, you're not in this alone. I have some old friends who are pretty good at this. \nI know this guy, he's a big poker player, try asking the poker dealer for \"Ryan\" when he asks for your bet.")
            youIn = input("You in?")
            if youIn.upper() == "NO":
                steal = False
            else:
                ryan = True
    if game.upper() == "LOSSES":
        print(f"You have lost ${losses:,d}. jesus christ.")
        time.sleep(5)

