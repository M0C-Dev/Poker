class Suit:
    all_suits = []

    def __init__(self, name, symbol, color):
        self.name = name
        self.symbol = symbol
        self.color = color

        Suit.all_suits.append(self)

    def __str__(self):
            return self.symbol
    