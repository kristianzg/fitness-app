#home window admina
from tkinter import ttk, messagebox

from views.zajednicko import napravi_tabelu, izabrani_id, ProfilFrame


class AdminView(ttk.Frame):

    def __init__(self, app):
        super().__init__(app)
        self.app = app

        vrh = ttk.Frame(self)
        vrh.pack(fill="x", padx=5, pady=5)
        ttk.Label(vrh, text="Administrator: " +
                  app.auth.prijavljeni_korisnik.puno_ime).pack(side="left")
        ttk.Button(vrh, text="Odjava", command=app.odjava).pack(side="right")

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=5, pady=5)
        notebook.add(SpraveTab(notebook, app), text="Sprave")
        notebook.add(RekvizitiTab(notebook, app), text="Rekviziti")
        notebook.add(TreneriTab(notebook, app), text="Treneri po oceni")
        notebook.add(ProfilFrame(notebook, app), text="Profil")


class SpraveTab(ttk.Frame):
    #CRUD sprava

    def __init__(self, roditelj, app):
        super().__init__(roditelj)
        self.app = app
        self.tabela = napravi_tabelu(self,
                                     ("ID", "Naziv", "Opis", "Proizvođač"),
                                     (40, 150, 300, 150))
        self.tabela.bind("<<TreeviewSelect>>", self._popuni_formu)

        forma = ttk.Frame(self)
        forma.pack(fill="x", padx=5, pady=5)
        self.polja = {}
        for i, labela in enumerate(("Naziv", "Opis", "Proizvođač")):
            ttk.Label(forma, text=labela + ":").grid(row=0, column=2 * i,
                                                     padx=5)
            entry = ttk.Entry(forma, width=22)
            entry.grid(row=0, column=2 * i + 1, padx=5)
            self.polja[labela] = entry

        dugmad = ttk.Frame(self)
        dugmad.pack(pady=5)
        ttk.Button(dugmad, text="Dodaj", command=self._dodaj).pack(
            side="left", padx=5)
        ttk.Button(dugmad, text="Izmeni", command=self._izmeni).pack(
            side="left", padx=5)
        ttk.Button(dugmad, text="Obriši", command=self._obrisi).pack(
            side="left", padx=5)
        self._osvezi()

    def _osvezi(self):
        self.tabela.delete(*self.tabela.get_children())
        for s in self.app.sprave.sve():
            self.tabela.insert("", "end",
                               values=(s.id, s.naziv, s.opis, s.proizvodjac))

    def _popuni_formu(self, _dogadjaj=None):
        id = izabrani_id(self.tabela)
        if id is None:
            return
        sprava = self.app.sprave.nadji(id)
        for labela, vrednost in (("Naziv", sprava.naziv),
                                 ("Opis", sprava.opis),
                                 ("Proizvođač", sprava.proizvodjac)):
            self.polja[labela].delete(0, "end")
            self.polja[labela].insert(0, vrednost)

    def _dodaj(self):
        try:
            self.app.sprave.dodaj(self.polja["Naziv"].get().strip(),
                                  self.polja["Opis"].get().strip(),
                                  self.polja["Proizvođač"].get().strip())
            self._osvezi()
        except ValueError as e:
            messagebox.showerror("Greška", str(e))

    def _izmeni(self):
        id = izabrani_id(self.tabela)
        if id is None:
            messagebox.showwarning("Sprave", "Izaberite spravu u tabeli.")
            return
        try:
            self.app.sprave.izmeni(id, self.polja["Naziv"].get().strip(),
                                   self.polja["Opis"].get().strip(),
                                   self.polja["Proizvođač"].get().strip())
            self._osvezi()
        except ValueError as e:
            messagebox.showerror("Greška", str(e))

    def _obrisi(self):
        id = izabrani_id(self.tabela)
        if id is None:
            messagebox.showwarning("Sprave", "Izaberite spravu u tabeli.")
            return
        if messagebox.askyesno("Brisanje", "Obrisati izabranu spravu?"):
            self.app.sprave.obrisi(id)
            self._osvezi()


class RekvizitiTab(ttk.Frame):
    #CRUD rekviziti

    def __init__(self, roditelj, app):
        super().__init__(roditelj)
        self.app = app
        self.tabela = napravi_tabelu(self,
                                     ("ID", "Naziv", "Opis", "Količina"),
                                     (40, 150, 300, 80))
        self.tabela.bind("<<TreeviewSelect>>", self._popuni_formu)

        forma = ttk.Frame(self)
        forma.pack(fill="x", padx=5, pady=5)
        self.polja = {}
        for i, labela in enumerate(("Naziv", "Opis", "Količina")):
            ttk.Label(forma, text=labela + ":").grid(row=0, column=2 * i,
                                                     padx=5)
            entry = ttk.Entry(forma, width=22)
            entry.grid(row=0, column=2 * i + 1, padx=5)
            self.polja[labela] = entry

        dugmad = ttk.Frame(self)
        dugmad.pack(pady=5)
        ttk.Button(dugmad, text="Dodaj", command=self._dodaj).pack(
            side="left", padx=5)
        ttk.Button(dugmad, text="Izmeni", command=self._izmeni).pack(
            side="left", padx=5)
        ttk.Button(dugmad, text="Obriši", command=self._obrisi).pack(
            side="left", padx=5)
        self._osvezi()

    def _osvezi(self):
        self.tabela.delete(*self.tabela.get_children())
        for r in self.app.rekviziti.svi():
            self.tabela.insert("", "end",
                               values=(r.id, r.naziv, r.opis, r.kolicina))

    def _popuni_formu(self, _dogadjaj=None):
        id = izabrani_id(self.tabela)
        if id is None:
            return
        rekvizit = self.app.rekviziti.nadji(id)
        for labela, vrednost in (("Naziv", rekvizit.naziv),
                                 ("Opis", rekvizit.opis),
                                 ("Količina", rekvizit.kolicina)):
            self.polja[labela].delete(0, "end")
            self.polja[labela].insert(0, vrednost)

    def _procitaj_kolicinu(self):
        try:
            return int(self.polja["Količina"].get() or 1)
        except ValueError:
            raise ValueError("Količina mora biti ceo broj.")

    def _dodaj(self):
        try:
            self.app.rekviziti.dodaj(self.polja["Naziv"].get().strip(),
                                     self.polja["Opis"].get().strip(),
                                     self._procitaj_kolicinu())
            self._osvezi()
        except ValueError as e:
            messagebox.showerror("Greška", str(e))

    def _izmeni(self):
        id = izabrani_id(self.tabela)
        if id is None:
            messagebox.showwarning("Rekviziti", "Izaberite rekvizit u tabeli.")
            return
        try:
            self.app.rekviziti.izmeni(id, self.polja["Naziv"].get().strip(),
                                      self.polja["Opis"].get().strip(),
                                      self._procitaj_kolicinu())
            self._osvezi()
        except ValueError as e:
            messagebox.showerror("Greška", str(e))

    def _obrisi(self):
        id = izabrani_id(self.tabela)
        if id is None:
            messagebox.showwarning("Rekviziti", "Izaberite rekvizit u tabeli.")
            return
        if messagebox.askyesno("Brisanje", "Obrisati izabrani rekvizit?"):
            self.app.rekviziti.obrisi(id)
            self._osvezi()


class TreneriTab(ttk.Frame):
    #rang lista trenera sortiranih po oceni

    def __init__(self, roditelj, app):
        super().__init__(roditelj)
        self.app = app
        self.tabela = napravi_tabelu(
            self, ("ID", "Ime i prezime", "Specijalnost", "Prosečna ocena"),
            (40, 200, 200, 120))
        ttk.Button(self, text="Osveži", command=self._osvezi).pack(pady=5)
        self._osvezi()

    def _osvezi(self):
        self.tabela.delete(*self.tabela.get_children())
        parovi = self.app.ocene.treneri_po_oceni(self.app.auth.svi_treneri())
        for trener, prosek in parovi:
            prikaz = "{:.2f}".format(prosek) if prosek is not None else "-"
            self.tabela.insert("", "end", values=(
                trener.id, trener.puno_ime, trener.specijalnost, prikaz))
