import time
import statistics
from abc import ABC, abstractmethod
from datetime import datetime


# === Strategija za izvor brojeva ===

class IzvorBrojeva(ABC):
    @abstractmethod
    def dohvati(self):
        """Vraca sljedeci broj ili -1 za kraj."""
        pass


class TipkovnickiIzvor(IzvorBrojeva):
    def dohvati(self):
        try:
            val = int(input("Unesi broj (-1 za kraj): "))
            return val
        except ValueError:
            return -1


class DatotecniIzvor(IzvorBrojeva):
    def __init__(self, filename):
        with open(filename, 'r') as f:
            self.brojevi = [int(x.strip()) for x in f.read().split() if x.strip()]
        self.index = 0

    def dohvati(self):
        if self.index < len(self.brojevi):
            val = self.brojevi[self.index]
            self.index += 1
            return val
        return -1


# === Observer obrazac ===

class Observer(ABC):
    @abstractmethod
    def azuriraj(self, kolekcija, timestamp):
        pass


class ZapisUDatoteku(Observer):
    def __init__(self, filename):
        self.filename = filename

    def azuriraj(self, kolekcija, timestamp):
        with open(self.filename, 'a') as f:
            f.write(f"[{timestamp}] Elementi: {kolekcija}\n")


class IspisSume(Observer):
    def azuriraj(self, kolekcija, timestamp):
        print(f"  Suma: {sum(kolekcija)}")


class IspisProsjeka(Observer):
    def azuriraj(self, kolekcija, timestamp):
        avg = sum(kolekcija) / len(kolekcija) if kolekcija else 0
        print(f"  Prosjek: {avg:.2f}")


class IspisMediana(Observer):
    def azuriraj(self, kolekcija, timestamp):
        if kolekcija:
            med = statistics.median(kolekcija)
            print(f"  Medijan: {med}")
        else:
            print(f"  Medijan: N/A")


# === Subjekt - SlijedBrojeva ===

class SlijedBrojeva:
    def __init__(self, izvor):
        self.izvor = izvor
        self.kolekcija = []
        self.observers = []

    def dodaj_observer(self, observer):
        self.observers.append(observer)

    def ukloni_observer(self, observer):
        self.observers.remove(observer)

    def obavijesti(self):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        for obs in self.observers:
            obs.azuriraj(list(self.kolekcija), timestamp)

    def kreni(self):
        while True:
            broj = self.izvor.dohvati()
            if broj == -1:
                print("Kraj unosa.")
                break
            self.kolekcija.append(broj)
            print(f"\nDodan broj: {broj}")
            self.obavijesti()
            time.sleep(1)


# === Testni program ===

if __name__ == "__main__":
    # Kreiramo testnu datoteku s brojevima
    test_filename = "brojevi.txt"
    with open(test_filename, 'w') as f:
        f.write("10 20 30 40 50 -1\n")

    # Koristimo datotecni izvor
    izvor = DatotecniIzvor(test_filename)
    slijed = SlijedBrojeva(izvor)

    # Registriramo sve observere
    slijed.dodaj_observer(ZapisUDatoteku("log.txt"))
    slijed.dodaj_observer(IspisSume())
    slijed.dodaj_observer(IspisProsjeka())
    slijed.dodaj_observer(IspisMediana())

    print("Pokrecem slijed brojeva iz datoteke...")
    slijed.kreni()

    print("\nGotovo! Pogledaj log.txt za zapis.")

    # Za interaktivni test s tipkovnicom, odkomentiraj:
    # izvor = TipkovnickiIzvor()
    # slijed = SlijedBrojeva(izvor)
    # slijed.dodaj_observer(IspisSume())
    # slijed.dodaj_observer(IspisProsjeka())
    # slijed.dodaj_observer(IspisMediana())
    # slijed.kreni()
