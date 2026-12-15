
import random
values = {'Two' : 2, 'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6, 'Seven': 7, 'Eight': 8, 'Nine': 9, 'Ten': 10, 'Jack': 11, 'Queen': 12, 'King': 13, 'Ace': 14}
suits = ('Hearts','Diamonds','Spades','Clubs')
ranks = ('Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King', 'Ace') 
class Card:

    def __init__(self, suit,rank):
        self.rank = rank
        self.suit = suit
        self.value = values[rank]
    
    def __str__(self):
        return self.rank + " of " + self.suit
    


class Deck:
    def __init__(self):
        self.all_cards = []
        for suit in suits:
            for rank in ranks:
                self.all_cards.append(Card(suit,rank)) #cards are stored as class objects so value can be used
            #all_cards = [Card('Hearts', 'Two'), Card('Hearts', 'Three'), ..., Card('Clubs', 'Ace')]
    def __str__(self):
        return "Deck of " + str(len(self.all_cards)) + " cards" 
    def shuffle(self):
        random.shuffle(self.all_cards) #rearranges the order of the cards in all_cards
    def deal_one(self):
        return self.all_cards.pop() #removes and returns the last card in the deck

class Player:
    def __init__(self,name):
        self.name = name
        self.all_cards = []
    def remove_one(self):
        return self.all_cards.pop(0) #to remove from beginning of the list
    def add_cards(self,new_cards):
        if  type(new_cards) == list:
            self.all_cards.extend(new_cards)  
        else:
            self.all_cards.append(new_cards)  
    def __str__(self):
        return f'{self.name} has {len(self.all_cards)} cards'    

player_one = Player("ONE")
player_two = Player("TWO")
my_deck = Deck()
print(my_deck)
my_deck.shuffle()

for x in range(26):
    player_one.add_cards(my_deck.deal_one())
    player_two.add_cards(my_deck.deal_one())

game_on = True
round_num = 0

while game_on:
    round_num += 1
    print(f'Round {round_num}')
    if len(player_one.all_cards)==0:
        print("Player two wins!")
        game_on = False
        break
    elif len(player_two.all_cards)==0:
        print("Player one wins!")
        game_on = False
        break
    else:
        # Start a new round and reset current cards "on the table"
        p1_table_cards = []
        p1_table_cards.append(player_one.remove_one())
        p2_table_cards = []
        p2_table_cards.append(player_two.remove_one())

    at_war = True

    while at_war:
        print(f"  Player {player_one.name} drew: {p1_table_cards[-1]} | Player {player_two.name} drew: {p2_table_cards[-1]}")

        if p1_table_cards[-1].value > p2_table_cards[-1].value:
            player_one.add_cards(p1_table_cards)
            player_one.add_cards(p2_table_cards)
            at_war = False
        elif p2_table_cards[-1].value > p1_table_cards[-1].value:
            player_two.add_cards(p1_table_cards)
            player_two.add_cards(p2_table_cards)
            at_war = False
        else:
            print("  WAR!")
            if len(player_one.all_cards) < 5:
                print("Player Two wins!")
                game_on = False
                break
            elif len(player_two.all_cards) < 5:
                print("Player One wins!")
                game_on = False
                break
            else:
                p1_war = []
                p2_war = []
                for i in range(5):
                    card1 = player_one.remove_one()
                    card2 = player_two.remove_one()
                    p1_table_cards.append(card1)
                    p2_table_cards.append(card2)
                    p1_war.append(str(card1))
                    p2_war.append(str(card2))
                print(f"  Player {player_one.name} war cards: {', '.join(p1_war)}")
                print(f"  Player {player_two.name} war cards: {', '.join(p2_war)}")
          
    
