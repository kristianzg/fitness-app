class Vezba:
    #vezba se sastoji iz sprava i rekvizita

    def __init__(self, id, naziv, opis, trener_id, sprava_id=None,
                 rekvizit_ids=None):
        self.id = id
        self.naziv = naziv
        self.opis = opis
        self.trener_id = trener_id
        self.sprava_id = sprava_id
        self.rekvizit_ids = rekvizit_ids if rekvizit_ids is not None else []

    def to_dict(self):
        return {
            "id": self.id,
            "naziv": self.naziv,
            "opis": self.opis,
            "trener_id": self.trener_id,
            "sprava_id": self.sprava_id,
            "rekvizit_ids": self.rekvizit_ids,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(d["id"], d["naziv"], d["opis"], d["trener_id"],
                   d.get("sprava_id"), d.get("rekvizit_ids", []))

    def __str__(self):
        return self.naziv
