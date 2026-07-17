
from data.repozitorijum import Repozitorijum
from models.vezba import Vezba

#vežbe koje kreira trener
class VezbaKontroler:

    def __init__(self):
        self.repo = Repozitorijum("vezbe.json", Vezba)

    def sve(self):
        return self.repo.svi()

    def nadji(self, id):
        return self.repo.nadji(id)

    def vezbe_trenera(self, trener_id):
        return self.repo.filtriraj(lambda v: v.trener_id == trener_id)

    def dodaj(self, naziv, opis, trener_id, sprava_id=None, rekvizit_ids=None):
        if not naziv or not opis:
            raise ValueError("Naziv i opis vežbe su obavezni.")
        vezba = Vezba(self.repo.sledeci_id(), naziv, opis, trener_id,
                      sprava_id, rekvizit_ids or [])
        return self.repo.dodaj(vezba)

    def izmeni(self, id, naziv, opis, sprava_id=None, rekvizit_ids=None):
        vezba = self.repo.nadji(id)
        if vezba is None:
            raise ValueError("Vežba ne postoji.")
        if not naziv or not opis:
            raise ValueError("Naziv i opis vežbe su obavezni.")
        vezba.naziv, vezba.opis = naziv, opis
        vezba.sprava_id = sprava_id
        vezba.rekvizit_ids = rekvizit_ids or []
        self.repo.izmeni(vezba)
        return vezba

    def obrisi(self, id):
        return self.repo.obrisi(id)
