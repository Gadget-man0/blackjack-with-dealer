import random 

def deal_card():
    #Returns a random card between 1 and 10.
    return random.randint(1, 10)

def calculate_score(cards):
    #Calculates the total score of given cards.
    return sum(cards)

# --- Game setup ---
player_cards = [deal_card(), deal_card()]
dealer_cards = [deal_card(), deal_card()]

print ("Your cards:", player_cards)
print ("Dealer shows:", dealer_cards[0])   # Only show one dealer card

# --- Player's turn ---
while True:
    player_score = calculate_score(player_cards)
    if player_score > 21:
        print ("\nYou bust! Your total:", player_score )
        print ("Dealer wins!" )
        exit()

    choice = input("\nWould you like to 'hit' or 'stick'? ").lower()

    if choice == "hit":
        new_card = deal_card()
        player_cards.append(new_card)
        print ("You drew a", new_card )
        print ("Your cards:", player_cards, "Total:", sum(player_cards) )
    elif choice == "stick":
        print ("\nYou chose to stick with", player_score)
        break
    else:
        print ("Please type 'hit' or 'stick'." )

# --- Dealer's turn ---
print ("\nDealer's cards:", dealer_cards)
dealer_score = calculate_score(dealer_cards)

while dealer_score < 17:
    new_card = deal_card()
    dealer_cards.append(new_card)
    dealer_score = calculate_score(dealer_cards)
    print ("Dealer draws a", new_card, "--> Dealer total:", dealer_score )

# --- Determine winner ---
print ("\nFinal Results:")
print ("Your hand:", player_cards, "-->", player_score )
print ("Dealer's hand:", dealer_cards, "-->", dealer_score )

if dealer_score > 21:
    print ("Dealer busts! You win!" )
elif player_score > dealer_score:
    print ("You win!" )
elif player_score < dealer_score:
    print ("Dealer wins!" )
else:
    print ("It's a draw!" )
