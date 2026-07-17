from data.repozitorijum import Repozitorijum
from models.zahtev import Zahtev, StatusZahteva


#zahtevi za saradnju sa trenerom
class ZahtevKontroler:

    def __init__(self):
        self.repo = Repozitorijum("zahtevi.json", Zahtev)

    def posalji(self, klijent_id, trener_id, poruka=""):
        postojeci = self.repo.filtriraj(
            lambda z: z.klijent_id == klijent_id and z.trener_id == trener_id
            and z.status == StatusZahteva.NA_CEKANJU)
        if postojeci:
            raise ValueError("Već postoji zahtev na čekanju ka ovom treneru.")
        zahtev = Zahtev(self.repo.sledeci_id(), klijent_id, trener_id, poruka)
        return self.repo.dodaj(zahtev)

    def zahtevi_trenera(self, trener_id, samo_na_cekanju=False):
        return self.repo.filtriraj(
            lambda z: z.trener_id == trener_id and
            (not samo_na_cekanju or z.status == StatusZahteva.NA_CEKANJU))

    def zahtevi_klijenta(self, klijent_id):
        return self.repo.filtriraj(lambda z: z.klijent_id == klijent_id)

    def prihvati(self, zahtev_id):
        zahtev = self.repo.nadji(zahtev_id)
        if zahtev is None:
            raise ValueError("Zahtev ne postoji.")
        zahtev.prihvati()
        self.repo.izmeni(zahtev)
        return zahtev

    def odbij(self, zahtev_id):
        zahtev = self.repo.nadji(zahtev_id)
        if zahtev is None:
            raise ValueError("Zahtev ne postoji.")
        zahtev.odbij()
        self.repo.izmeni(zahtev)
        return zahtev

    def klijenti_trenera(self, trener_id):
        """ID-jevi klijenata čiji je zahtev trener prihvatio."""
        prihvaceni = self.repo.filtriraj(
            lambda z: z.trener_id == trener_id and
            z.status == StatusZahteva.PRIHVACEN)
        return sorted({z.klijent_id for z in prihvaceni})
