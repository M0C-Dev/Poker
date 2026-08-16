from enum import Enum

class Category(Enum):
    HIGH_CARD = 1
    PAIR = 2
    TWO_PAIR = 3
    THREE_OF_A_KIND = 4
    STRAIGHT = 5
    FLUSH = 6
    FULL_HOUSE = 8
    FOUR_OF_A_KIND = 10
    STRAIGHT_FLUSH = 15