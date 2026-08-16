from category import Category

class Hand:
    def __init__(self):
        self.cards = []
        self.closed = False

    def add_carta(self, card):
        if not self.closed and len(self.cards) < 5:
            self.cards.append(card)
            self.is_hand_full()

    def is_hand_full(self):
        if len(self.cards) >= 5:
            self.closed = True

    def count_values(self):
        count = {}
        for card in self.cards:
            count[card.value] = count.get(card.value, 0) + 1
        return count

    def count_suits(self):
        count = {}
        for card in self.cards:
            count[card.suit] = count.get(card.suit, 0) + 1
        return count

    # HAND CHECKING

    def is_hand_flush(self):
        return 5 in self.count_suits().values()

    def is_hand_straight(self):
        values = sorted(self.count_values().keys())
        if len(values) != 5:
            return False
        return values[-1] - values[0] == 4

    def get_hand_category(self):
        values_count = self.count_values()
        counts = sorted(values_count.values(), reverse=True)

        flush = self.is_hand_flush()
        straight = self.is_hand_straight()

        if straight and flush:
            return Category.STRAIGHT_FLUSH
        if counts[0] == 4:
            return Category.FOUR_OF_A_KIND
        if counts[0] == 3 and counts[1] == 2:
            return Category.FULL_HOUSE
        if flush:
            return Category.FLUSH
        if straight:
            return Category.STRAIGHT
        if counts[0] == 3:
            return Category.THREE_OF_A_KIND
        if counts[0] == 2 and counts[1] == 2:
            return Category.TWO_PAIR
        if counts[0] == 2:
            return Category.PAIR
        return Category.HIGH_CARD

    def calculate_hand_points(self):
        mult = self.get_hand_category().value
        points = sum(card.value for card in self.cards)
        return points*mult