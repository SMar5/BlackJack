import mieso.karta as karta
import random

class Talia:
    def __init__(self):
        self.__talia = []
        for i in ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]:
            for j in ["pik", "kier", "karo", "trefl"]:
                self.__talia.append(karta.Karta(i, j))
        self.karty = []

    def get_talia(self):
        return self.__talia

    def reset_talii(self):
        self.karty = self.get_talia().copy()
        random.shuffle(self.karty)
