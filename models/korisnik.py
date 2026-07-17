
#Model korisnika sistema

#apstrakna bazna klasa za sve korisnike
class Korisnik:

    ULOGA = "korisnik"

    def __init__(self, id, korisnicko_ime, lozinka, ime, prezime, email):
        self.id = id
        self.korisnicko_ime = korisnicko_ime
        self.lozinka = lozinka
        self.ime = ime
        self.prezime = prezime
        self.email = email

    @property
    def puno_ime(self):
        return "{} {}".format(self.ime, self.prezime)

    def to_dict(self):
        return {
            "id": self.id,
            "uloga": self.ULOGA,
            "korisnicko_ime": self.korisnicko_ime,
            "lozinka": self.lozinka,
            "ime": self.ime,
            "prezime": self.prezime,
            "email": self.email,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["korisnicko_ime"], d["lozinka"],
                   d["ime"], d["prezime"], d["email"])


class Klijent(Korisnik):

    ULOGA = "klijent"

    def __init__(self, id, korisnicko_ime, lozinka, ime, prezime, email,
                 datum_rodjenja=""):
        super().__init__(id, korisnicko_ime, lozinka, ime, prezime, email)
        self.datum_rodjenja = datum_rodjenja

    def to_dict(self):
        d = super().to_dict()
        d["datum_rodjenja"] = self.datum_rodjenja
        return d

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["korisnicko_ime"], d["lozinka"], d["ime"],
                   d["prezime"], d["email"], d.get("datum_rodjenja", ""))


class Trener(Korisnik):

    ULOGA = "trener"

    def __init__(self, id, korisnicko_ime, lozinka, ime, prezime, email,
                 specijalnost=""):
        super().__init__(id, korisnicko_ime, lozinka, ime, prezime, email)
        self.specijalnost = specijalnost

    def to_dict(self):
        d = super().to_dict()
        d["specijalnost"] = self.specijalnost
        return d

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["korisnicko_ime"], d["lozinka"], d["ime"],
                   d["prezime"], d["email"], d.get("specijalnost", ""))


class Administrator(Korisnik):

    ULOGA = "administrator"


def korisnik_from_dict(d):
    #pravi podklasu na osnovu uloge
    uloga = d.get("uloga", "korisnik")
    klase = {
        "klijent": Klijent,
        "trener": Trener,
        "administrator": Administrator,
    }
    return klase.get(uloga, Korisnik).from_dict(d)
