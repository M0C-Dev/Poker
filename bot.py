from hand import Hand
from action import Action

class Bot:
    def __init__(self, name, color="black", win_phrase=""):
        self.name = name
        self.hand = Hand()
        self.color = color
        self.win_phrase = win_phrase

    def observe(self, pool, all_bots):
        '''
        Chamado toda rodada para todos os bots, até mesmo para os que não jogam agora. Somente para o bot guardar informação.
        Se ele quiser só, senão apenas não sobrescrever.
        '''
        pass

    def play(self, pool, all_bots):
        '''
        Chamado no turno do bot. PRECISA retornar uma ação.
        '''
        raise NotImplementedError