# Kontroler za registraciju, prijavu, odjavu i izmenu profila
from data.repozitorijum import Repozitorijum
from models.korisnik import Klijent, Trener, Administrator, korisnik_from_dict


class AuthKontroler:

    def __init__(self):
        self.repo = Repozitorijum("korisnici.json", None,
                                  from_dict=korisnik_from_dict)
        self.prijavljeni_korisnik = None
        self._obezbedi_admina()

    def _obezbedi_admina(self):
        # Ako ne postoji nijedan administrator, kreira podrazumevanog.
        admini = self.repo.filtriraj(lambda k: isinstance(k, Administrator))
        if not admini:
            admin = Administrator(self.repo.sledeci_id(), "admin", "admin",
                                  "Admin", "Sistem", "admin@fitness.rs")
            self.repo.dodaj(admin)

    # registracija

    def registruj_klijenta(self, korisnicko_ime, lozinka, ime, prezime,
                           email, datum_rodjenja=""):
        self._proveri_podatke(korisnicko_ime, lozinka, ime, prezime)
        klijent = Klijent(self.repo.sledeci_id(), korisnicko_ime, lozinka,
                          ime, prezime, email, datum_rodjenja)
        return self.repo.dodaj(klijent)

    def registruj_trenera(self, korisnicko_ime, lozinka, ime, prezime,
                          email, specijalnost=""):
        self._proveri_podatke(korisnicko_ime, lozinka, ime, prezime)
        trener = Trener(self.repo.sledeci_id(), korisnicko_ime, lozinka,
                        ime, prezime, email, specijalnost)
        return self.repo.dodaj(trener)

    def _proveri_podatke(self, korisnicko_ime, lozinka, ime, prezime):
        if not korisnicko_ime or not lozinka or not ime or not prezime:
            raise ValueError("Sva obavezna polja moraju biti popunjena.")
        if any(k.korisnicko_ime == korisnicko_ime for k in self.repo.svi()):
            raise ValueError("Korisničko ime je zauzeto.")

    # prijava / odjava 

    def prijava(self, korisnicko_ime, lozinka):
        for k in self.repo.svi():
            if k.korisnicko_ime == korisnicko_ime and k.lozinka == lozinka:
                self.prijavljeni_korisnik = k
                return k
        raise ValueError("Pogrešno korisničko ime ili lozinka.")

    def odjava(self):
        self.prijavljeni_korisnik = None

    # profil

    def izmeni_profil(self, korisnik, ime=None, prezime=None, email=None,
                      lozinka=None):
        if ime:
            korisnik.ime = ime
        if prezime:
            korisnik.prezime = prezime
        if email:
            korisnik.email = email
        if lozinka:
            korisnik.lozinka = lozinka
        self.repo.izmeni(korisnik)
        return korisnik

    # pomocne

    def svi_treneri(self):
        return self.repo.filtriraj(lambda k: isinstance(k, Trener))

    def svi_klijenti(self):
        return self.repo.filtriraj(lambda k: isinstance(k, Klijent))

    def nadji(self, id):
        return self.repo.nadji(id)
