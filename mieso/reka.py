class Reka:
    def __init__(self):
        self.karty = []

    def wyczysc_reke(self):
        self.karty = []

    def policz_reke(self):
        lista_wartosci = []
        for karta in self.karty:
            if karta.figura == "A":
                lista_wartosci.append(11)
            elif karta.figura in ("K","Q","J"):
                lista_wartosci.append(10)
            else:
                lista_wartosci.append(int(karta.figura))

        # zmiana asów na z 11 na 1
        if sum(lista_wartosci) > 21:
            while 11 in lista_wartosci:
                lista_wartosci[lista_wartosci.index(11)] = 1
                if sum(lista_wartosci) <= 21:
                    return sum(lista_wartosci)
        return sum(lista_wartosci)

    def get_hand(self):
        return self.karty

#trzeba najpierw stworzyć talię
    def dobierz(self, talia, status=True):
        self.karty.append(talia.karty.pop())
        self.karty[-1].set_status(status)

    def __str__(self):
        x = ""
        for karta in self.karty:
            x += str(karta).replace("_"," ") + " | "
        x = x[:-3]
        return x

    def __len__(self):
        return len(self.karty)
