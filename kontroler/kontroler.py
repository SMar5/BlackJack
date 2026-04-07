class Controller:
    def __init__(self, game, mainview):
        self.game = game
        self.mainview = mainview
        self.setupview = mainview.setupview
        self.leaderboardview = mainview.leaderboardview
        mainview.set_kontroler(self)

# klikanie przycisków
    def hit_click(self):
        self.game.set_akcja("hit")

    def pass_click(self):
        self.game.set_akcja("pass")

    def odkryj_click(self):
        self.game.get_ruch().odslon_karty()

# gety sety
    def get_kolejka(self):
        return self.game.get_kolejka()

    def get_ruch(self):
        return self.game.get_ruch()

    def get_ilosc_graczy(self):
        return self.game.ilosc_graczy

    def czy_gotowe(self):
        return self.game.ready

    def get_lista_graczy(self):
        return self.game.get_lista_graczy()

    def get_krupier(self):
        return self.game.krupier

    def czy_w_grze(self):
        return self.game.czy_w_grze(self.game.get_ruch())

    def get_podsumowanie(self):
        return self.game.podsumowanie()

    # metody do startu
    def set_ilosc_graczy(self, ilosc):
            self.setupview.sprawdz_kod(self.game.set_ilosc_graczy(ilosc))

    def nazwanie_graczy(self,nazwa_gracza):
            kod = self.game.dodaj_grcza(nazwa_gracza)
            self.setupview.sprawdz_kod(kod)

            if len(self.get_lista_graczy()) == self.game.ilosc_graczy:
                self.setup()

# rozgrywka
    def rozgrywka(self):
        self.game.wykonaj_akcje(self.game.get_ruch())
        self.game.set_akcja(None)

        # zmiana gracza
        if self.game.koniec_tury:
            self.game.czy_w_grze(self.game.get_ruch())
            self.game.zmien_gracza()
            self.game.koniec_tury = False

    def krupier_dobierz(self):
        self.game.krupier_dobierz()
# funkcje wew

    def setup(self):
        self.game.reset()
        self.leaderboardview.end = False

    def zamknij(self):
        self.game.running = False

# główna pętla
    def run(self):
        while self.game.running:
            self.mainview.run()

    def __del__(self):
        print('koniec, dzięki za gre')
