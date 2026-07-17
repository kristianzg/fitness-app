#ocene za trening, trenera i vezbu


#apstraktna
class Ocena:

    def __init__(self, id, klijent_id, vrednost, komentar=""):
        self.id = id
        self.klijent_id = klijent_id
        self.vrednost = vrednost
        self.komentar = komentar

    def to_dict(self):
        return {
            "id": self.id,
            "klijent_id": self.klijent_id,
            "vrednost": self.vrednost,
            "komentar": self.komentar,
        }


class OcenaTreninga(Ocena):

    def __init__(self, id, klijent_id, vrednost, trening_id, komentar=""):
        super().__init__(id, klijent_id, vrednost, komentar)
        self.trening_id = trening_id

    def to_dict(self):
        d = super().to_dict()
        d["trening_id"] = self.trening_id
        return d

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["klijent_id"], d["vrednost"], d["trening_id"],
                   d.get("komentar", ""))


class OcenaTrenera(Ocena):

    def __init__(self, id, klijent_id, vrednost, trener_id, komentar=""):
        super().__init__(id, klijent_id, vrednost, komentar)
        self.trener_id = trener_id

    def to_dict(self):
        d = super().to_dict()
        d["trener_id"] = self.trener_id
        return d

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["klijent_id"], d["vrednost"], d["trener_id"],
                   d.get("komentar", ""))


class OcenaVezbe(Ocena):

    def __init__(self, id, klijent_id, vrednost, trening_id, vezba_id,
                 komentar=""):
        super().__init__(id, klijent_id, vrednost, komentar)
        self.trening_id = trening_id
        self.vezba_id = vezba_id

    def to_dict(self):
        d = super().to_dict()
        d["trening_id"] = self.trening_id
        d["vezba_id"] = self.vezba_id
        return d

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["klijent_id"], d["vrednost"], d["trening_id"],
                   d["vezba_id"], d.get("komentar", ""))
