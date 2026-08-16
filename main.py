from suit import Suit
from card import Card
from hand import Hand

copas = Suit("Copas", "H", "vermelho")
ouros = Suit("Ouros", "D", "vermelho")
espadas = Suit("Espadas", "S", "preto")
paus = Suit("Paus", "C", "preto")

def make_hand(cartas):
    h = Hand()
    for valor, naipe in cartas:
        h.add_carta(Card(naipe, valor))
    return h

testes = [
    ("PAIR",           [(5,copas),(5,ouros),(9,espadas),(11,paus),(13,copas)]),
    ("TWO_PAIR",       [(5,copas),(5,ouros),(9,espadas),(9,paus),(13,copas)]),
    ("THREE_OF_A_KIND",[(5,copas),(5,ouros),(5,espadas),(9,paus),(13,copas)]),
    ("STRAIGHT",       [(4,copas),(5,ouros),(6,espadas),(7,paus),(8,copas)]),
    ("FLUSH",          [(2,copas),(5,copas),(9,copas),(11,copas),(13,copas)]),
    ("FULL_HOUSE",     [(5,copas),(5,ouros),(5,espadas),(9,paus),(9,copas)]),
    ("FOUR_OF_A_KIND", [(5,copas),(5,ouros),(5,espadas),(5,paus),(9,copas)]),
    ("STRAIGHT_FLUSH", [(4,copas),(5,copas),(6,copas),(7,copas),(8,copas)]),
]

for esperado, cartas in testes:
    h = make_hand(cartas)
    obtido = h.get_hand_category()
    print(esperado, "->", obtido, "OK" if obtido == esperado else "FALHOU")