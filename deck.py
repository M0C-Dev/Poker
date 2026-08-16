import random

from card import Card
from suit import Suit

class Deck:
    def __init__(self):
        self.cards = []
        self.fill()

    def fill(self):
        self.cards = []
        for suit in Suit.all_suits:
            for value in range(1,14):
                self.cards.append(Card(suit, value))

    def shuffle(self):
        for i in range(len(self.cards) - 1, 0, -1):
            j = random.randint(0, i)
            self.cards[i], self.cards[j] = self.cards[j], self.cards[i]

    def buy(self):
        return self.cards.pop()

    def get_quantity(self):
        return len(self.cards)

    def __str__(self):
        concats = [str(card) for card in self.cards]
        return " ".join(concats)