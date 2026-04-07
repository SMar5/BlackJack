from mieso.gracz import Gracz
from mieso.krupier import Krupier
from mieso.talia import Talia
import datetime
class Gra:
    def __init__(self):
        self._lista_graczy = []
        self.ilosc_graczy = -1
        self.talia = Talia()
        self.krupier = Krupier()
        self.kolejka = []
        self.temp_kolejka = []
        self.ready = False #czy są zadeklarowani gracze
        self.koniec_tury = False
        self.ruch = None #kogo jest tura
        self.akcja = None #co chce zrobić
        self.running = True # od głównej pętli

# gety sety
    def get_lista_graczy(self):
        return self._lista_graczy

    def get_ruch(self):
        return self.ruch

    def get_kolejka(self):
        return self.kolejka

    def set_ruch(self, ruch):
        self.ruch = ruch

    def set_akcja(self, akcja):
        self.akcja = akcja

    def set_ilosc_graczy(self, ilosc_graczy):
        if ilosc_graczy == "":
            return 3, "pole nie może być puste"
        if ilosc_graczy.isnumeric():
            if 0 < int(ilosc_graczy) <= 4:
                self.ilosc_graczy = int(ilosc_graczy)

                return 0

            else:
                return 2, "ma byc z zakresu od 1 do 4"
        else:
            return 1, "ma być liczba, nie słowo"

# metody na start
    def dodaj_grcza(self, nazwa_gracza):
        if nazwa_gracza == "":
            return 3, "pole nie może być puste"
        elif nazwa_gracza.strip() == "":
            return 4, "nie mogą być same spacje"
        else:
            self._lista_graczy.append(Gracz(name=nazwa_gracza))
            return 0
    def rozdaj_karty(self):
        for gracz in self._lista_graczy:
            gracz.dodaj_na_start(self.talia)
        self.krupier.dodaj_na_start(self.talia)

# metody do gry
    def usun_z_kolejki(self, gracz):
        self.kolejka.remove(gracz)

    def czy_w_grze(self, gracz):
        if gracz is not None:
            if gracz.reka.policz_reke() <= 21 and gracz.status == "aktywny":
                return True
            elif gracz.get_status() == "pass":
                self.usun_z_kolejki(gracz)
                return False
            else:
                gracz.set_status("lose")
                self.usun_z_kolejki(gracz)
                return False
        else:
            return False

    def wykonaj_akcje(self, gracz):
        if self.akcja == "hit":
            gracz.dobierz(self.talia)
            self.koniec_tury = True
        if self.akcja == "pass":
            gracz.set_status("pass")
            self.koniec_tury = True

    def zmien_gracza(self):
        if not self.kolejka:
            self.set_ruch(None)
            return

        idx = self.temp_kolejka.index(self.get_ruch())

        for next_idx in range(idx + 1, len(self.temp_kolejka)):
            self.set_ruch(self.temp_kolejka[next_idx])
            self.get_ruch().zaslon_karty()
            return

        if self.kolejka:
            self.temp_kolejka = self.kolejka.copy()
            self.set_ruch(self.temp_kolejka[0])
            self.get_ruch().zaslon_karty()
        else:
            self.set_ruch(None)

    def krupier_dobierz(self):
        self.krupier.dobierz(self.talia)

#metody na koniec
    def reset(self):
        self.talia.reset_talii()
        for gracz in self._lista_graczy:
            gracz.reka.wyczysc_reke()
            gracz.set_status("aktywny")
        self.krupier.reka.wyczysc_reke()
        self.krupier.status = "aktywny"
        self.set_akcja(None)
        self.rozdaj_karty()
        self.kolejka = self.get_lista_graczy().copy()
        self.temp_kolejka = self.kolejka.copy()
        self.set_ruch(self.temp_kolejka[0])
        self.ready = True

    def podsumowanie(self):
        wyniki = []
        potencjalne_wygrane = []
        wygrani = []
        ilość_kart = []
        for gracz in self.get_lista_graczy():
            wyniki.append((gracz.imie, str(gracz.reka), str(gracz.reka.policz_reke())))
            if gracz.status == "pass":
                potencjalne_wygrane.append(gracz)
        if potencjalne_wygrane:
            max_graczy = max(potencjalne_wygrane, key=lambda x: x.reka.policz_reke())
            max_graczy = max_graczy.reka.policz_reke()
            if self.krupier.reka.policz_reke() > 21 or self.krupier.reka.policz_reke() < max_graczy:# gracz wygrywa
                for gracz in potencjalne_wygrane:
                    if gracz.reka.policz_reke() == max_graczy:
                        wygrani.append((gracz.imie, max_graczy))
                        ilość_kart.append(len(gracz.reka))
            elif 21 >= self.krupier.reka.policz_reke() > max_graczy:# krupier wygrywa
                wygrani.append(("Krupier", self.krupier.reka.policz_reke()))
                ilość_kart.append(len(self.krupier.reka))
            else:# krupier i gracze mają równy wynik
                wygrani.append(("Krupier", self.krupier.reka.policz_reke()))
                ilość_kart.append(len(self.krupier.reka))
                for gracz in potencjalne_wygrane:
                    if gracz.reka.policz_reke() == max_graczy:
                        wygrani.append((gracz.imie, max_graczy))
                        ilość_kart.append(len(gracz.reka))
        else:
            if self.krupier.reka.policz_reke() <= 21:
                wygrani.append(("Krupier", self.krupier.reka.policz_reke()))
        with open("wyniki.txt", "a") as f:
            f.write(f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"krupier -- karty: {str(self.krupier.reka)} -- suma: {self.krupier.reka.policz_reke()}\n")
            for gracz in wyniki:
                f.write(f"{gracz[0]} -- karty: {gracz[1]} -- suma: {gracz[2]}\n")
            if wygrani:
                f.write("wygrani:\n")
                for gracz, karty in zip(wygrani, ilość_kart):
                    f.write(f"{gracz[0]} z wynikiem {gracz[1]} w {karty} kartach\n")
                f.write("\n")
            else:
                f.write("brak wygranych\n\n")
        return wyniki, f"krupier: {str(self.krupier.reka)}suma = {self.krupier.reka.policz_reke()}", wygrani
