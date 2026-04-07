from kontroler.kontroler import Controller
from mieso.gra import Gra
from view.mainView import MainView


def main():
    view = MainView()
    game = Gra()
    controller = Controller(game, view)
    controller.run()

if __name__ == "__main__":
    main()
