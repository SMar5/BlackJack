class Karta:
    def __init__(self, figura, kolor):
        self.figura = figura
        self.kolor = kolor
        self.status = False #False to rewers, True to awers

    def get_status(self):
        return self.status

    def set_status(self, status):
        self.status = status

    def __str__(self):
        return self.figura + "_" + self.kolor