#test fajl
import shutil
import tempfile

import data.repozitorijum as repo_modul

# testovi rade nad privremenim direktorijumom da ne diraju prave podatke
TEST_DIR = tempfile.mkdtemp(prefix="fitness_test_")
repo_modul.PODACI_DIR = TEST_DIR

from controllers.auth_kontroler import AuthKontroler
from controllers.oprema_kontroler import SpravaKontroler, RekvizitKontroler
from controllers.vezba_kontroler import VezbaKontroler
from controllers.zahtev_kontroler import ZahtevKontroler
from controllers.trening_kontroler import TreningKontroler
from controllers.ocena_kontroler import OcenaKontroler
from models.zahtev import StatusZahteva


def test():
    auth = AuthKontroler()
    sprave = SpravaKontroler()
    rekviziti = RekvizitKontroler()
    vezbe = VezbaKontroler()
    zahtevi = ZahtevKontroler()
    treninzi = TreningKontroler()
    ocene = OcenaKontroler()

    # --- ocena 6: CRUD sprave/rekviziti, opisi vezbi ---
    sprava = sprave.dodaj("Benč klupa", "Klupa za potisak", "TechnoGym")
    sprave.izmeni(sprava.id, "Benč klupa", "Ravna klupa", "TechnoGym")
    assert sprave.nadji(sprava.id).opis == "Ravna klupa"
    sprava2 = sprave.dodaj("Traka za trčanje", "Kardio sprava")
    sprave.obrisi(sprava2.id)
    assert len(sprave.sve()) == 1

    rekvizit = rekviziti.dodaj("Bučice 10kg", "Par bučica", 4)
    rekviziti.izmeni(rekvizit.id, "Bučice 10kg", "Par bučica", 6)
    assert rekviziti.nadji(rekvizit.id).kolicina == 6

    # --- ocena 7: registracija, prijava/odjava, izmena profila ---
    auth.registruj_trenera("pera", "123", "Pera", "Perić",
                           "pera@mail.com", "Snaga")
    auth.registruj_klijenta("mika", "123", "Mika", "Mikić",
                            "mika@mail.com", "01.01.2000")
    try:
        auth.registruj_klijenta("mika", "x", "Duplikat", "Test", "d@t.com")
        assert False, "duplo korisnicko ime nije uhvaceno"
    except ValueError:
        pass

    admin = auth.prijava("admin", "admin")
    assert admin.ULOGA == "administrator"
    auth.odjava()
    assert auth.prijavljeni_korisnik is None

    trener = auth.prijava("pera", "123")
    auth.izmeni_profil(trener, email="pera.novi@mail.com")
    assert auth.nadji(trener.id).email == "pera.novi@mail.com"

    v1 = vezbe.dodaj("Potisak sa klupe", "3 tačke oslonca, kontrolisan spust",
                     trener.id, sprava.id, [rekvizit.id])
    v2 = vezbe.dodaj("Biceps pregib", "Laktovi uz telo", trener.id, None,
                     [rekvizit.id])
    assert len(vezbe.vezbe_trenera(trener.id)) == 2

    # --- ocena 8: zahtev, prihvatanje, kreiranje treninga ---
    klijent = auth.prijava("mika", "123")
    zahtev = zahtevi.posalji(klijent.id, trener.id, "Želim da treniram.")
    assert zahtev.status == StatusZahteva.NA_CEKANJU
    zahtevi.prihvati(zahtev.id)
    assert zahtevi.klijenti_trenera(trener.id) == [klijent.id]

    trening = treninzi.kreiraj(
        "Push dan", trener.id, klijent.id, "20.07.2026",
        [{"vezba_id": v1.id, "broj_serija": 4, "broj_ponavljanja": 8},
         {"vezba_id": v2.id, "broj_serija": 3, "broj_ponavljanja": 12}],
        "Zagrejati se 10 min")
    assert len(trening.stavke) == 2

    # --- ocena 9: pregled treninga, ocena treninga i trenera ---
    moji = treninzi.treninzi_klijenta(klijent.id)
    assert len(moji) == 1 and moji[0].naziv == "Push dan"

    ocene.oceni_trening(klijent.id, trening.id, 5, "Odličan trening")
    try:
        ocene.oceni_trening(klijent.id, trening.id, 4)
        assert False, "duplo ocenjivanje treninga nije uhvaceno"
    except ValueError:
        pass
    ocene.oceni_trenera(klijent.id, trener.id, 4, "Dobar trener")

    # --- ocena 10: ocena pojedinacnih vezbi, sortirana lista trenera ---
    ocene.oceni_vezbu(klijent.id, trening.id, v1.id, 5, "Top")
    ocene.oceni_vezbu(klijent.id, trening.id, v2.id, 3)
    assert ocene.ocena_vezbe(klijent.id, trening.id, v2.id).vrednost == 3

    auth.registruj_trenera("laza", "123", "Laza", "Lazić", "l@m.com")
    laza = [t for t in auth.svi_treneri() if t.korisnicko_ime == "laza"][0]
    ocene.oceni_trenera(klijent.id, laza.id, 5)

    lista = ocene.treneri_po_oceni(auth.svi_treneri())
    assert lista[0][0].id == laza.id and lista[0][1] == 5.0
    assert lista[1][0].id == trener.id and lista[1][1] == 4.0

    print("SVI TESTOVI SU PROŠLI")


if __name__ == "__main__":
    try:
        test()
    finally:
        shutil.rmtree(TEST_DIR, ignore_errors=True)
