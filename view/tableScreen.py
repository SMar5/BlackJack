import pygame
from pathlib import Path

class TableScreen:
    def __init__(self, screen):
        self.controller = None
        self.screen = screen
        self.font = pygame.font.Font(None, 50)

        base_dir = Path(__file__).parent
        self.path = str(base_dir) + "\\"
        self.tapeta = pygame.image.load(self.path + "\\cards\\wallpaper2"+ ".png")

        self.hit_image = pygame.image.load(self.path + "\\buttons\\hit"+ ".png").convert_alpha()
        self.pass_image = pygame.image.load(self.path + "\\buttons\\pass"+ ".png").convert_alpha()
        self.button_mask = pygame.mask.from_surface(self.pass_image)#maska jest prawie taka sama dla obu przycisków
        self.odkryj_image = pygame.image.load(self.path + "\\buttons\\odkryj"+ ".png").convert_alpha()
        self.odkryj_mask = pygame.mask.from_surface(self.odkryj_image)

        self.hit_button = pygame.Rect(self.screen.get_width()/6 , self.screen.get_height()/2 -20, 250, 250)
        self.pass_button= pygame.Rect(self.screen.get_width()*5/6 - 250, self.screen.get_height()/2 -20, 250, 250)
        self.odkryj_karty_button = pygame.Rect(self.screen.get_width()/2 - 100, self.screen.get_height() - 350, 200, 100)

# wyświetlanie
    def wyczysc_ekran(self):
        # self.screen.fill("green")
        self.screen.blit(self.tapeta, (0, 0))

    def draw_karty_krupier(self, gracz):
        for i in range(len(gracz.reka.get_hand())):
            if gracz.reka.get_hand()[i].get_status():
                obraz = pygame.image.load(self.path + "\\cards\\" +str(gracz.reka.get_hand()[i]) + ".png")
                self.screen.blit(obraz, ((self.screen.get_width()/2 - len(gracz.reka.get_hand()) * 100/2 + 100 *i), 0))
            else:
                obraz = pygame.image.load(self.path + "\\cards\\" + "revers.png")
                self.screen.blit(obraz, ((self.screen.get_width()/2 - len(gracz.reka.get_hand()) * 100/2 + 100 *i), 0))

    def draw_nazwa_gracza(self, gracz):
        text = self.font.render(f"tura gracza: {gracz.imie}", True, "black")
        self.screen.blit(text, (100, 200))

    def draw_karty_gracza(self, gracz):
        for i in range(len(gracz.reka.get_hand())):
            if gracz.reka.get_hand()[i].get_status():
                obraz = pygame.image.load(self.path + "\\cards\\" + str(gracz.reka.get_hand()[i]) + ".png")
                self.screen.blit(obraz, ((self.screen.get_width()/2 - len(gracz.reka.get_hand()) * 100/2 + 100 *i), 700))
            else:
                obraz =pygame.image.load( self.path + "\\cards\\" + "revers.png")
                self.screen.blit(obraz, ((self.screen.get_width()/2 - len(gracz.reka.get_hand()) * 100/2 + 100 *i), 700))

    def draw_hit_button(self):
        self.screen.blit(self.hit_image, self.hit_button)

    def draw_pass_button(self):
        self.screen.blit(self.pass_image, self.pass_button)

    def draw_odkryj_karty(self):
        self.screen.blit(self.odkryj_image, self.odkryj_karty_button)

    def draw_table(self, gracz, krupier):
        self.wyczysc_ekran()
        self.draw_karty_gracza(gracz)
        self.draw_karty_krupier(krupier)
        self.draw_hit_button()
        self.draw_pass_button()
        self.draw_odkryj_karty()
        self.draw_nazwa_gracza(gracz)
        pygame.display.flip()

# kliknięcia
    def get_akcja_gracza(self, event):
        if self.hit_button_click(event):
            self.controller.hit_click()
        elif self.pass_button_click(event):
            self.controller.pass_click()
        elif self.odkryj_button_click(event):
            self.controller.odkryj_click()

    def hit_button_click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.hit_button.collidepoint(event.pos):
                local_x = event.pos[0] - self.hit_button.x
                local_y = event.pos[1] - self.hit_button.y
                if self.button_mask.get_at((local_x, local_y)):
                    return True
        return False

    def pass_button_click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.pass_button.collidepoint(event.pos):
                local_x = event.pos[0] - self.pass_button.x
                local_y = event.pos[1] - self.pass_button.y
                if self.button_mask.get_at((local_x, local_y)):
                    return True
        return False

    def odkryj_button_click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.odkryj_karty_button.collidepoint(event.pos):
                return True
        return False

# funkcje do gry
    def rozgrywka(self, event):
        if self.controller.czy_gotowe() and self.controller.get_kolejka() != []:
            self.draw_table(self.controller.get_ruch(), self.controller.get_krupier())
            if self.controller.czy_w_grze():
                # wykonanie akcji
                self.get_akcja_gracza(event)
                self.controller.rozgrywka()
