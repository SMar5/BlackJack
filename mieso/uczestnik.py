import mieso.reka as reka
from abc import ABC, abstractmethod


class Uczestnik(ABC):
    @abstractmethod
    def __init__(self, status="aktywny"):
        self.reka = reka.Reka()
        self.status = status
    @abstractmethod
    def dobierz(self, talia):
        pass
    def dodaj_na_start(self, talia):
        pass