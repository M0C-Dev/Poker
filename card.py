class Card:
    NAMES = {11: "J", 12: "Q", 13: "K", 1: "A"}

    def __init__(self, suit, value):
        self.suit = suit
        self.value = value

    def name_value(self):
        return self.NAMES.get(self.value, str(self.value))

    def __str__(self):
        return self.name_value() + self.suit.symbol

    def same_suit(self, other_card):
        return self.suit == other_card.suit