import pygame

import view.tableScreen as tableScreen
import view.setupScreen as setupScreen
import view.LeaderboardScreen as leaderboardScreen
pygame.init()
pygame.font.init()

class MainView:
    def __init__(self):
        self.controller = None
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((1600, 900))
        self.gameview = tableScreen.TableScreen(self.screen)
        self.setupview = setupScreen.SetupScreen(self.screen)
        self.leaderboardview = leaderboardScreen.LeaderboardScreen(self.screen)

    def set_kontroler(self, controller):
        self.controller = controller
        self.gameview.controller = controller
        self.setupview.controller = controller
        self.leaderboardview.controller = controller

    def run(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.controller.zamknij()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.controller.zamknij()
            self.setupview.podanie_ilosci_graczy(event)
            self.setupview.nazywanie_graczy(event)
            self.gameview.rozgrywka(event)
            self.leaderboardview.czas_krupiera(event)
            self.leaderboardview.podsumowanie(event)
        self.clock.tick(30)
