import pygame
from pathlib import Path

class LeaderboardScreen:
    def __init__(self, screen):
        self.controller = None
        self.screen = screen
        self.font = pygame.font.Font(None, 30)
        base_dir = Path(__file__).parent
        katalog_kart = base_dir / 'cards'
        self.path = str(katalog_kart) + "\\"
        self.tapeta = pygame.image.load(self.path + "wallpaper"+ ".png")
        self.end = False

# wyświetlanie
    def wyczysc_ekran(self):
        # self.screen.fill("green")
        self.screen.blit(self.tapeta, (0, 0))

    def draw_info_krupier(self):
        text = self.font.render("Naciśnij spacje, aby krupier dobrał kartę", True, (255,245,227))
        self.screen.blit(text, (self.screen.get_width()/3 * 2, 300))

    def draw_karty_krupier(self, gracz):
        for i in range(len(gracz.reka.get_hand())):
            if gracz.reka.get_hand()[i].get_status():
                obraz = pygame.image.load(self.path + str(gracz.reka.get_hand()[i]) + ".png")
                self.screen.blit(obraz, ((self.screen.get_width()/2 - len(gracz.reka.get_hand()) * 100/2 + 100 *i), 0))
            else:
                obraz = pygame.image.load(self.path + "revers.png")
                self.screen.blit(obraz, ((self.screen.get_width()/2 - len(gracz.reka.get_hand()) * 100/2 + 100 *i), 0))

    def draw_nazwa_gracza(self, gracz, x, y):
        text = self.font.render(f"karty gracza {gracz.imie}:", True, (255,245,227))
        self.screen.blit(text, (x, y))

    def draw_staty_graczy(self, gracze):
        y = 165

        for gracz in gracze:
            x = 20
            self.draw_nazwa_gracza(gracz, x, y)
            y += 30
            for i in range(len(gracz.reka.get_hand())):
                obraz = pygame.image.load(self.path + str(gracz.reka.get_hand()[i]) + ".png")
                self.screen.blit(obraz, (x, y))
                x += 101
            y+=150

    def draw_czas_krupiera(self, krupier, gracze):
        self.wyczysc_ekran()
        self.draw_karty_krupier(krupier)
        self.draw_staty_graczy(gracze)
        self.draw_info_krupier()
        pygame.display.flip()

    def draw_leadreboard(self, dane):
        wygrane = dane[2]
        y = 400  # początkowa pozycja Y
        font = pygame.font.Font(None, 50)
        if wygrane:
            rendered_line = font.render(f"Wygrali gracze z wynikiem: {wygrane[0][1]}", True, (255, 255, 255))
            self.screen.blit(rendered_line, (self.screen.get_width() *2 / 3, y ))
            y += 50
            rendered_line = font.render("wygrani:", True, (255, 255, 255))
            self.screen.blit(rendered_line, (self.screen.get_width() * 2 / 3, y))
            y+=50

            for gracz in wygrane:
                gracz = gracz[0]
                rendered_line = font.render(f"-{gracz}", True, (255, 255, 255))
                self.screen.blit(rendered_line, (self.screen.get_width() * 2 / 3, y))
                y+=45
        else:
            rendered_line = font.render("Brak zwyciężców...", True, (255, 255, 255))
            self.screen.blit(rendered_line, (self.screen.get_width() *2 / 3, y ))
            y += 100

        rendered_line = self.font.render(str("Naciśnij ENTER żeby zagrać kolejną partie"), True, (255, 255, 255))
        self.screen.blit(rendered_line, (self.screen.get_width() * 2 / 3, y ))

    def draw_ending(self, lista_graczy, krupier, podsumowanie):
        if self.end == False:
            self.wyczysc_ekran()
            self.draw_staty_graczy(lista_graczy)
            self.draw_karty_krupier(krupier)
            self.draw_leadreboard(podsumowanie)
            pygame.display.flip()
            self.end = True

# funkcje do gry
    def czas_krupiera(self, event):
        if self.controller.czy_gotowe() and self.controller.get_kolejka() == [] and self.controller.get_krupier().status == "aktywny":
            self.controller.get_krupier().odslon_druga_karte()
            self.controller.get_krupier().set_status()

            self.draw_czas_krupiera(self.controller.get_krupier(), self.controller.get_lista_graczy())
            if self.controller.get_krupier().status == "aktywny":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.controller.krupier_dobierz()

    def podsumowanie(self, event):
        if self.controller.czy_gotowe() and self.controller.get_krupier().status != "aktywny":
            if self.end == False:
                self.draw_ending(self.controller.get_lista_graczy(), self.controller.get_krupier(),
                                 self.controller.get_podsumowanie())
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    self.controller.setup()