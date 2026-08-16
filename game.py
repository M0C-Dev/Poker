import random
from bot import Bot
from deck import Deck
from action import Action
from pool import Pool

class Game:
    POSITION_BONUS = [15, 8, 3, 0]

    def __init__(self, selected_bots):
        self.turn = 0
        self.deck = Deck()
        self.deck.shuffle()
        self.pool = Pool(8, self.deck)

        self.closing_order = []

        self.bots = self.load_bots(selected_bots)
        self.shufle_bots()

    def load_bots(self, selected_bots):
        return [bot_class(name) for bot_class, name in selected_bots]

    def shufle_bots(self):
            for i in range(len(self.bots) - 1, 0, -1):
                j = random.randint(0, i)
                self.bots[i], self.bots[j] = self.bots[j], self.bots[i]

    def is_game_over(self):
         all_closed = all(bot.hand.closed for bot in self.bots)
         empty_pool = len(self.pool.visible_cards) == 0
         return all_closed or empty_pool

    def next_bot(self):
        while self.bots[self.turn % len(self.bots)].hand.closed:
            self.turn += 1
        return self.bots[self.turn % len(self.bots)]

    def apply_action(self, bot, action, index):
        if action == Action.TAKE:
            card = self.pool.take(index)
            bot.hand.add_card(card)
            if bot.hand.closed and bot not in self.closing_order:
                self.closing_order.append(bot)
        elif action == Action.DISCARD:
            self.pool.discard(index)

    def run(self):
        while not self.is_game_over():
            for bot in self.bots:
                bot.observe(self.pool, self.bots)

            current_bot = self.next_bot()
            action, index = current_bot.play(self.pool, self.bots)
            self.apply_action(current_bot, action, index)

            self.turn += 1

    def get_bonus(self, bot):
        if bot in self.closing_order:
            position = self.closing_order.index(bot)
            if position < len(self.POSITION_BONUS):
                return self.POSITION_BONUS[position]
        return 0

    def get_final_score(self, bot):
        return bot.hand.calculate_hand_points() + self.get_bonus(bot)

    def get_winner(self):
        return max(self.bots, key=self.get_final_score)