
#sprave i rekviziti


class Sprava:
#sprava, npr benc ili traka za trcanje

    def __init__(self, id, naziv, opis="", proizvodjac=""):
        self.id = id
        self.naziv = naziv
        self.opis = opis
        self.proizvodjac = proizvodjac

    def to_dict(self):
        return {"id": self.id, "naziv": self.naziv, "opis": self.opis,
                "proizvodjac": self.proizvodjac}

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["naziv"], d.get("opis", ""),
                   d.get("proizvodjac", ""))

    def __str__(self):
        return self.naziv


class Rekvizit:
#rekvizit, npr bucice ili elasticna traka

    def __init__(self, id, naziv, opis="", kolicina=1):
        self.id = id
        self.naziv = naziv
        self.opis = opis
        self.kolicina = kolicina

    def to_dict(self):
        return {"id": self.id, "naziv": self.naziv, "opis": self.opis,
                "kolicina": self.kolicina}

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["naziv"], d.get("opis", ""),
                   d.get("kolicina", 1))

    def __str__(self):
        return self.naziv
