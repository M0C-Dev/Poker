class Pool:
    def __init__(self, size, deck):
        self.deck = deck
        self.visible_cards = [deck.buy() for _ in range(size)]
        self.discarded = []

    def take(self, index):
        card = self.visible_cards[index]
        return card

    def discard(self, index):
        card = self.visible_cards[index]
        self.discarded.append(card)
        self._replace(index)

    def _replace(self, index):
        if self.deck.get_quantity() > 0:
            self.visible_cards[index] = self.deck.buy()
        else:
            self.visible_cards.pop(index)