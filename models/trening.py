#model treninga


class StavkaTreninga:
    #jedna vezba u okviru treninga sa serijama i ponavljanjima, jedan trening se sastoji iz vise stavki

    def __init__(self, vezba_id, broj_serija, broj_ponavljanja, napomena=""):
        self.vezba_id = vezba_id
        self.broj_serija = broj_serija
        self.broj_ponavljanja = broj_ponavljanja
        self.napomena = napomena

    def to_dict(self):
        return {
            "vezba_id": self.vezba_id,
            "broj_serija": self.broj_serija,
            "broj_ponavljanja": self.broj_ponavljanja,
            "napomena": self.napomena,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(d["vezba_id"], d["broj_serija"], d["broj_ponavljanja"],
                   d.get("napomena", ""))


class Trening:
    #model treninga
    #trener kreira trening za konkretnog klijenta

    def __init__(self, id, naziv, trener_id, klijent_id, datum,
                 stavke=None, napomena=""):
        self.id = id
        self.naziv = naziv
        self.trener_id = trener_id
        self.klijent_id = klijent_id
        self.datum = datum
        self.stavke = stavke if stavke is not None else []
        self.napomena = napomena

    def dodaj_stavku(self, stavka):
        self.stavke.append(stavka)

    def to_dict(self):
        return {
            "id": self.id,
            "naziv": self.naziv,
            "trener_id": self.trener_id,
            "klijent_id": self.klijent_id,
            "datum": self.datum,
            "stavke": [s.to_dict() for s in self.stavke],
            "napomena": self.napomena,
        }

    @classmethod
    def from_dict(cls, d):
        stavke = [StavkaTreninga.from_dict(s) for s in d.get("stavke", [])]
        return cls(d["id"], d["naziv"], d["trener_id"], d["klijent_id"],
                   d["datum"], stavke, d.get("napomena", ""))
