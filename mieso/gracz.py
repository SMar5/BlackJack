from mieso.uczestnik import Uczestnik

class Gracz(Uczestnik):
    def __init__(self, name):
        super().__init__()
        self.imie = name

    def dobierz(self, talia):
        self.reka.dobierz(talia)

    def dodaj_na_start(self, talia):
        self.reka.dobierz(talia)
        self.reka.dobierz(talia)

    def get_status(self):
        return self.status

    def set_status(self, status):
        self.status = status

    def zaslon_karty(self):
        for karta in self.reka.get_hand():
            karta.set_status(False)

    def odslon_karty(self):
        for karta in self.reka.get_hand():
            karta.set_status(True)