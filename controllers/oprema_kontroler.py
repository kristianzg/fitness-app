"""Kontroleri za CRUD nad spravama i rekvizitima."""
from data.repozitorijum import Repozitorijum
from models.oprema import Sprava, Rekvizit


class SpravaKontroler:

    def __init__(self):
        self.repo = Repozitorijum("sprave.json", Sprava)

    def sve(self):
        return self.repo.svi()

    def nadji(self, id):
        return self.repo.nadji(id)

    def dodaj(self, naziv, opis="", proizvodjac=""):
        if not naziv:
            raise ValueError("Naziv sprave je obavezan.")
        return self.repo.dodaj(Sprava(self.repo.sledeci_id(), naziv, opis,
                                      proizvodjac))

    def izmeni(self, id, naziv, opis, proizvodjac):
        sprava = self.repo.nadji(id)
        if sprava is None:
            raise ValueError("Sprava ne postoji.")
        if not naziv:
            raise ValueError("Naziv sprave je obavezan.")
        sprava.naziv, sprava.opis, sprava.proizvodjac = naziv, opis, proizvodjac
        self.repo.izmeni(sprava)
        return sprava

    def obrisi(self, id):
        return self.repo.obrisi(id)


class RekvizitKontroler:

    def __init__(self):
        self.repo = Repozitorijum("rekviziti.json", Rekvizit)

    def svi(self):
        return self.repo.svi()

    def nadji(self, id):
        return self.repo.nadji(id)

    def dodaj(self, naziv, opis="", kolicina=1):
        if not naziv:
            raise ValueError("Naziv rekvizita je obavezan.")
        return self.repo.dodaj(Rekvizit(self.repo.sledeci_id(), naziv, opis,
                                        int(kolicina)))

    def izmeni(self, id, naziv, opis, kolicina):
        rekvizit = self.repo.nadji(id)
        if rekvizit is None:
            raise ValueError("Rekvizit ne postoji.")
        if not naziv:
            raise ValueError("Naziv rekvizita je obavezan.")
        rekvizit.naziv, rekvizit.opis = naziv, opis
        rekvizit.kolicina = int(kolicina)
        self.repo.izmeni(rekvizit)
        return rekvizit

    def obrisi(self, id):
        return self.repo.obrisi(id)
