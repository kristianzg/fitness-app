#format cuvanja je JSON
import json
import os

PODACI_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "json")


class Repozitorijum:

    #cuva listu entiteta u json datoteci, a entitet ima atribute id, metode to_dict() i from_dict(d)

    def __init__(self, naziv_datoteke, klasa, from_dict=None):
        self.putanja = os.path.join(PODACI_DIR, naziv_datoteke)
        self.klasa = klasa
        self._from_dict = from_dict or klasa.from_dict
        os.makedirs(PODACI_DIR, exist_ok=True)

    def _ucitaj_sve(self):
        if not os.path.exists(self.putanja):
            return []
        with open(self.putanja, "r", encoding="utf-8") as f:
            return [self._from_dict(d) for d in json.load(f)]

    def _sacuvaj_sve(self, entiteti):
        with open(self.putanja, "w", encoding="utf-8") as f:
            json.dump([e.to_dict() for e in entiteti], f,
                      ensure_ascii=False, indent=2)

    def svi(self):
        return self._ucitaj_sve()

    def nadji(self, id):
        for e in self._ucitaj_sve():
            if e.id == id:
                return e
        return None

    def filtriraj(self, uslov):
        return [e for e in self._ucitaj_sve() if uslov(e)]

    def sledeci_id(self):
        entiteti = self._ucitaj_sve()
        return max((e.id for e in entiteti), default=0) + 1

    def dodaj(self, entitet):
        entiteti = self._ucitaj_sve()
        entiteti.append(entitet)
        self._sacuvaj_sve(entiteti)
        return entitet

    def izmeni(self, entitet):
        entiteti = self._ucitaj_sve()
        for i, e in enumerate(entiteti):
            if e.id == entitet.id:
                entiteti[i] = entitet
                self._sacuvaj_sve(entiteti)
                return True
        return False

    def obrisi(self, id):
        entiteti = self._ucitaj_sve()
        novi = [e for e in entiteti if e.id != id]
        if len(novi) == len(entiteti):
            return False
        self._sacuvaj_sve(novi)
        return True
