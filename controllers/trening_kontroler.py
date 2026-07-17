"""Kontroler za treninge."""
from data.repozitorijum import Repozitorijum
from models.trening import Trening, StavkaTreninga


class TreningKontroler:

    def __init__(self):
        self.repo = Repozitorijum("treninzi.json", Trening)

    def nadji(self, id):
        return self.repo.nadji(id)

    def kreiraj(self, naziv, trener_id, klijent_id, datum, stavke,
                napomena=""):
        if not naziv or not datum:
            raise ValueError("Naziv i datum treninga su obavezni.")
        if not stavke:
            raise ValueError("Trening mora imati bar jednu vežbu.")
        trening = Trening(self.repo.sledeci_id(), naziv, trener_id,
                          klijent_id, datum, [], napomena)
        for s in stavke:
            trening.dodaj_stavku(StavkaTreninga(
                s["vezba_id"], s["broj_serija"], s["broj_ponavljanja"],
                s.get("napomena", "")))
        return self.repo.dodaj(trening)

    def treninzi_klijenta(self, klijent_id):
        return self.repo.filtriraj(lambda t: t.klijent_id == klijent_id)

    def treninzi_trenera(self, trener_id):
        return self.repo.filtriraj(lambda t: t.trener_id == trener_id)
