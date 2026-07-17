

from data.repozitorijum import Repozitorijum
from models.ocena import OcenaTreninga, OcenaTrenera, OcenaVezbe

# ocenjivanje treninga, trenera i pojedinačnih vežbi


def _proveri_vrednost(vrednost):
    vrednost = int(vrednost)
    if vrednost < 1 or vrednost > 5:
        raise ValueError("Ocena mora biti između 1 i 5.")
    return vrednost


class OcenaKontroler:

    def __init__(self):
        self.repo_trening = Repozitorijum("ocene_treninga.json", OcenaTreninga)
        self.repo_trener = Repozitorijum("ocene_trenera.json", OcenaTrenera)
        self.repo_vezba = Repozitorijum("ocene_vezbi.json", OcenaVezbe)

    # ocena treninga

    def oceni_trening(self, klijent_id, trening_id, vrednost, komentar=""):
        vrednost = _proveri_vrednost(vrednost)
        if self.ocena_treninga(klijent_id, trening_id):
            raise ValueError("Trening je već ocenjen.")
        ocena = OcenaTreninga(self.repo_trening.sledeci_id(), klijent_id,
                              vrednost, trening_id, komentar)
        return self.repo_trening.dodaj(ocena)

    def ocena_treninga(self, klijent_id, trening_id):
        ocene = self.repo_trening.filtriraj(
            lambda o: o.klijent_id == klijent_id and o.trening_id == trening_id)
        return ocene[0] if ocene else None

    # ocena trenera

    def oceni_trenera(self, klijent_id, trener_id, vrednost, komentar=""):
        vrednost = _proveri_vrednost(vrednost)
        postojeca = self.repo_trener.filtriraj(
            lambda o: o.klijent_id == klijent_id and o.trener_id == trener_id)
        if postojeca:
            ocena = postojeca[0]
            ocena.vrednost, ocena.komentar = vrednost, komentar
            self.repo_trener.izmeni(ocena)
            return ocena
        ocena = OcenaTrenera(self.repo_trener.sledeci_id(), klijent_id,
                             vrednost, trener_id, komentar)
        return self.repo_trener.dodaj(ocena)

    def prosecna_ocena_trenera(self, trener_id):
        ocene = self.repo_trener.filtriraj(lambda o: o.trener_id == trener_id)
        if not ocene:
            return None
        return sum(o.vrednost for o in ocene) / len(ocene)

    def treneri_po_oceni(self, treneri):
        """Vraća listu (trener, prosečna ocena) sortiranu opadajuće.

        Treneri bez ocene idu na kraj liste.
        """
        parovi = [(t, self.prosecna_ocena_trenera(t.id)) for t in treneri]
        return sorted(parovi,
                      key=lambda p: (p[1] is None, -(p[1] or 0)))

    # ocena pojedinačne vežbe

    def oceni_vezbu(self, klijent_id, trening_id, vezba_id, vrednost,
                    komentar=""):
        vrednost = _proveri_vrednost(vrednost)
        if self.ocena_vezbe(klijent_id, trening_id, vezba_id):
            raise ValueError("Ova vežba u treningu je već ocenjena.")
        ocena = OcenaVezbe(self.repo_vezba.sledeci_id(), klijent_id,
                           vrednost, trening_id, vezba_id, komentar)
        return self.repo_vezba.dodaj(ocena)

    def ocena_vezbe(self, klijent_id, trening_id, vezba_id):
        ocene = self.repo_vezba.filtriraj(
            lambda o: o.klijent_id == klijent_id and
            o.trening_id == trening_id and o.vezba_id == vezba_id)
        return ocene[0] if ocene else None
