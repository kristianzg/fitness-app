#model zahteva



class StatusZahteva:
    #enumeracija
    NA_CEKANJU = "na cekanju"
    PRIHVACEN = "prihvacen"
    ODBIJEN = "odbijen"


class Zahtev:

    def __init__(self, id, klijent_id, trener_id, poruka="",
                 status=StatusZahteva.NA_CEKANJU):
        self.id = id
        self.klijent_id = klijent_id
        self.trener_id = trener_id
        self.poruka = poruka
        self.status = status

    def prihvati(self):
        self.status = StatusZahteva.PRIHVACEN

    def odbij(self):
        self.status = StatusZahteva.ODBIJEN

    def to_dict(self):
        return {
            "id": self.id,
            "klijent_id": self.klijent_id,
            "trener_id": self.trener_id,
            "poruka": self.poruka,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["klijent_id"], d["trener_id"],
                   d.get("poruka", ""), d.get("status", StatusZahteva.NA_CEKANJU))
