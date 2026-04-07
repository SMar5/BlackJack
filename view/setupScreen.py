import pygame
from pathlib import Path

class SetupScreen:
    def __init__(self, screen):
        self.controller = None
        self.screen = screen
        self.font = pygame.font.Font(None, 50)
        self.input_box_rect = pygame.Rect(150, 150, 310, 40)
        base_dir = Path(__file__).parent
        katalog_kart = base_dir / 'cards'
        self.path = str(katalog_kart) + "\\"
        self.tapeta = pygame.image.load(self.path + "wallpaper2"+ ".png")
        self.user_input = ""
        self.kolor_user_input = "GREEN"
        self.kod_bledu = 0

# wyświetlanie
    def wyczysc_ekran(self):
        self.screen.blit(self.tapeta, (0, 0))

    def draw_info(self, text):
        text = self.font.render(text, True, (100, 15, 50))
        self.screen.blit(text, (100, 100))

    def draw_błąd(self, text):
        text = self.font.render(text, True, (100, 15, 50))
        self.screen.blit(text, (100, 200))

    def draw_tekst_gracza(self, text):
        pygame.draw.rect(self.screen, (52, 167, 123), self.input_box_rect, 2)
        text = self.font.render(text, True, self.kolor_user_input)
        self.screen.blit(text, (self.input_box_rect.x + 2, self.input_box_rect.y+5))

    def draw_setup(self, info, text):
        self.wyczysc_ekran()
        self.draw_info(info)
        self.draw_tekst_gracza(text)
        if self.kod_bledu != 0:
            self.draw_błąd(self.kod_bledu[1])
        pygame.display.flip()

# def sprawdzanie kodów błędów
    def sprawdz_kod(self, kod):
        if kod == 0:
            self.user_input = ""
            self.kod_bledu = 0
        else:
            self.kod_bledu = kod
# input
    def wpisywanie(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                self.user_input = self.user_input[:-1]
            elif event.key == pygame.K_RETURN:
                    return True
            elif len(self.user_input) < 10:
                self.user_input += event.unicode
        return False

#funkcje do gry
    def podanie_ilosci_graczy(self, event):
        if self.controller.get_ilosc_graczy() == -1 and self.controller.czy_gotowe() == False:
            self.draw_setup("podaj ilość graczy - od 1 do 4", self.user_input)
            if self.wpisywanie(event):
                self.controller.set_ilosc_graczy(self.user_input)
            if self.user_input.isnumeric() and 0 < int(self.user_input) <= 4:
                self.kolor_user_input = "GREEN"
            else:
                self.kolor_user_input = "RED"
            return False
        return False

    def nazywanie_graczy(self, event):
        if (len(self.controller.get_lista_graczy()) < self.controller.get_ilosc_graczy()) and self.controller.czy_gotowe() == False:
            self.kolor_user_input = "GREEN"
            self.draw_setup(f"podaj nazwę {len(self.controller.get_lista_graczy()) + 1} gracza", self.user_input)
            if self.wpisywanie(event):
                self.controller.nazwanie_graczy(self.user_input)

            return False
        return False

