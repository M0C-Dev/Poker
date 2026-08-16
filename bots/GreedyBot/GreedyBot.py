from bot import Bot
from action import Action

class GreedyBot(Bot):
    def play(self, pool, all_bots):
        melhor_indice = max(
            range(len(pool.visible_cards)),
            key=lambda i: pool.visible_cards[i].value
        )
        return (Action.TAKE, melhor_indice)