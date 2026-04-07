from mieso.uczestnik import Uczestnik

class Krupier(Uczestnik):
    def __init__(self):
        super().__init__()

    def dobierz(self,talia):
        self.reka.dobierz(talia)

    def set_status(self):
        if 16 < self.reka.policz_reke() < 22:
            self.status = "pass"
        elif self.reka.policz_reke() >= 22:
            self.status = "lose"

    def dodaj_na_start(self, talia):
        self.reka.dobierz(talia)
        self.reka.dobierz(talia, status=False)

    def odslon_druga_karte(self):
        self.reka.get_hand()[1].set_status(True)
