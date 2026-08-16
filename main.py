from suit import Suit
from game import Game
from bots.GreedyBot.GreedyBot import GreedyBot

Suit('Copas', 'H', 'vermelho')
Suit('Ouros', 'D', 'vermelho')
Suit('Espadas', 'S', 'preto')
Suit('Paus', 'C', 'preto')

my_game = Game([
    (GreedyBot, 'Ganancioso 1'),
    (GreedyBot, 'Ganancioso 2'),
])
my_game.run()

for bot in my_game.bots:
    print(bot.name, '->', bot.hand, '=', my_game.get_final_score(bot), 'pontos')

print('Vencedor:', my_game.get_winner().name)