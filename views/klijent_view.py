#main client window
from tkinter import ttk, messagebox, simpledialog

from views.zajednicko import (napravi_tabelu, izabrani_id, OcenaDialog,
                              ProfilFrame)


class KlijentView(ttk.Frame):

    def __init__(self, app):
        super().__init__(app)
        self.app = app

        vrh = ttk.Frame(self)
        vrh.pack(fill="x", padx=5, pady=5)
        ttk.Label(vrh, text="Klijent: " +
                  app.auth.prijavljeni_korisnik.puno_ime).pack(side="left")
        ttk.Button(vrh, text="Odjava", command=app.odjava).pack(side="right")

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=5, pady=5)
        notebook.add(TreneriTab(notebook, app), text="Treneri")
        notebook.add(MojiZahteviTab(notebook, app), text="Moji zahtevi")
        notebook.add(MojiTreninziTab(notebook, app), text="Moji treninzi")
        notebook.add(ProfilFrame(notebook, app), text="Profil")


class TreneriTab(ttk.Frame):
    #prozor za pregled trenera

    def __init__(self, roditelj, app):
        super().__init__(roditelj)
        self.app = app
        self.klijent = app.auth.prijavljeni_korisnik
        self.tabela = napravi_tabelu(
            self, ("ID", "Ime i prezime", "Specijalnost", "Prosečna ocena"),
            (40, 200, 200, 120))
        dugmad = ttk.Frame(self)
        dugmad.pack(pady=5)
        ttk.Button(dugmad, text="Pošalji zahtev",
                   command=self._posalji_zahtev).pack(side="left", padx=5)
        ttk.Button(dugmad, text="Oceni trenera",
                   command=self._oceni_trenera).pack(side="left", padx=5)
        ttk.Button(dugmad, text="Osveži", command=self._osvezi).pack(
            side="left", padx=5)
        self._osvezi()

    def _osvezi(self):
        self.tabela.delete(*self.tabela.get_children())
        for trener in self.app.auth.svi_treneri():
            prosek = self.app.ocene.prosecna_ocena_trenera(trener.id)
            prikaz = "{:.2f}".format(prosek) if prosek is not None else "-"
            self.tabela.insert("", "end", values=(
                trener.id, trener.puno_ime, trener.specijalnost, prikaz))

    def _posalji_zahtev(self):
        trener_id = izabrani_id(self.tabela)
        if trener_id is None:
            messagebox.showwarning("Zahtev", "Izaberite trenera u tabeli.")
            return
        poruka = simpledialog.askstring(
            "Zahtev", "Poruka treneru (opciono):", parent=self) or ""
        try:
            self.app.zahtevi.posalji(self.klijent.id, trener_id, poruka)
            messagebox.showinfo("Zahtev", "Zahtev je poslat treneru.")
        except ValueError as e:
            messagebox.showerror("Greška", str(e))

    def _oceni_trenera(self):
        trener_id = izabrani_id(self.tabela)
        if trener_id is None:
            messagebox.showwarning("Ocena", "Izaberite trenera u tabeli.")
            return
        treninzi = self.app.treninzi.treninzi_klijenta(self.klijent.id)
        if not any(t.trener_id == trener_id for t in treninzi):
            messagebox.showwarning(
                "Ocena", "Možete oceniti samo trenera kod koga ste "
                "imali bar jedan trening.")
            return
        dialog = OcenaDialog(self, "Ocenjivanje trenera")
        if dialog.rezultat:
            vrednost, komentar = dialog.rezultat
            self.app.ocene.oceni_trenera(self.klijent.id, trener_id,
                                         vrednost, komentar)
            messagebox.showinfo("Ocena", "Trener je ocenjen.")
            self._osvezi()


class MojiZahteviTab(ttk.Frame):

    def __init__(self, roditelj, app):
        super().__init__(roditelj)
        self.app = app
        self.klijent = app.auth.prijavljeni_korisnik
        self.tabela = napravi_tabelu(
            self, ("ID", "Trener", "Poruka", "Status"), (40, 180, 300, 100))
        ttk.Button(self, text="Osveži", command=self._osvezi).pack(pady=5)
        self._osvezi()

    def _osvezi(self):
        self.tabela.delete(*self.tabela.get_children())
        for z in self.app.zahtevi.zahtevi_klijenta(self.klijent.id):
            trener = self.app.auth.nadji(z.trener_id)
            self.tabela.insert("", "end", values=(
                z.id, trener.puno_ime if trener else "?", z.poruka, z.status))


class MojiTreninziTab(ttk.Frame):

    def __init__(self, roditelj, app):
        super().__init__(roditelj)
        self.app = app
        self.klijent = app.auth.prijavljeni_korisnik

        ttk.Label(self, text="Treninzi:").pack(anchor="w", padx=5)
        self.tabela = napravi_tabelu(
            self, ("ID", "Naziv", "Trener", "Datum", "Napomena", "Moja ocena"),
            (40, 130, 160, 90, 180, 90))
        self.tabela.bind("<<TreeviewSelect>>", self._prikazi_stavke)

        ttk.Label(self, text="Vežbe u izabranom treningu:").pack(anchor="w",
                                                                 padx=5)
        self.stavke_tabela = napravi_tabelu(
            self, ("ID vežbe", "Vežba", "Serije", "Ponavljanja", "Moja ocena"),
            (60, 200, 60, 90, 90))

        dugmad = ttk.Frame(self)
        dugmad.pack(pady=5)
        ttk.Button(dugmad, text="Oceni trening",
                   command=self._oceni_trening).pack(side="left", padx=5)
        ttk.Button(dugmad, text="Oceni izabranu vežbu",
                   command=self._oceni_vezbu).pack(side="left", padx=5)
        ttk.Button(dugmad, text="Osveži", command=self._osvezi).pack(
            side="left", padx=5)
        self._osvezi()

    def _osvezi(self):
        self.tabela.delete(*self.tabela.get_children())
        self.stavke_tabela.delete(*self.stavke_tabela.get_children())
        for t in self.app.treninzi.treninzi_klijenta(self.klijent.id):
            trener = self.app.auth.nadji(t.trener_id)
            ocena = self.app.ocene.ocena_treninga(self.klijent.id, t.id)
            self.tabela.insert("", "end", values=(
                t.id, t.naziv, trener.puno_ime if trener else "?", t.datum,
                t.napomena, ocena.vrednost if ocena else "-"))

    def _prikazi_stavke(self, _dogadjaj=None):
        self.stavke_tabela.delete(*self.stavke_tabela.get_children())
        trening_id = izabrani_id(self.tabela)
        if trening_id is None:
            return
        trening = self.app.treninzi.nadji(trening_id)
        for s in trening.stavke:
            vezba = self.app.vezbe.nadji(s.vezba_id)
            ocena = self.app.ocene.ocena_vezbe(self.klijent.id, trening_id,
                                               s.vezba_id)
            self.stavke_tabela.insert("", "end", values=(
                s.vezba_id, vezba.naziv if vezba else "?", s.broj_serija,
                s.broj_ponavljanja, ocena.vrednost if ocena else "-"))

    def _oceni_trening(self):
        trening_id = izabrani_id(self.tabela)
        if trening_id is None:
            messagebox.showwarning("Ocena", "Izaberite trening u tabeli.")
            return
        dialog = OcenaDialog(self, "Ocenjivanje treninga")
        if dialog.rezultat:
            vrednost, komentar = dialog.rezultat
            try:
                self.app.ocene.oceni_trening(self.klijent.id, trening_id,
                                             vrednost, komentar)
                self._osvezi()
            except ValueError as e:
                messagebox.showerror("Greška", str(e))

    def _oceni_vezbu(self):
        trening_id = izabrani_id(self.tabela)
        vezba_id = izabrani_id(self.stavke_tabela)
        if trening_id is None or vezba_id is None:
            messagebox.showwarning(
                "Ocena", "Izaberite trening, a zatim vežbu u donjoj tabeli.")
            return
        dialog = OcenaDialog(self, "Ocenjivanje vežbe")
        if dialog.rezultat:
            vrednost, komentar = dialog.rezultat
            try:
                self.app.ocene.oceni_vezbu(self.klijent.id, trening_id,
                                           vezba_id, vrednost, komentar)
                self._prikazi_stavke()
            except ValueError as e:
                messagebox.showerror("Greška", str(e))
