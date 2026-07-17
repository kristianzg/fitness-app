import tkinter as tk
from tkinter import ttk, messagebox

from models.zahtev import StatusZahteva
from views.zajednicko import napravi_tabelu, izabrani_id, ProfilFrame


class TrenerView(ttk.Frame):

    def __init__(self, app):
        super().__init__(app)
        self.app = app

        vrh = ttk.Frame(self)
        vrh.pack(fill="x", padx=5, pady=5)
        ttk.Label(vrh, text="Trener: " +
                  app.auth.prijavljeni_korisnik.puno_ime).pack(side="left")
        ttk.Button(vrh, text="Odjava", command=app.odjava).pack(side="right")

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=5, pady=5)
        notebook.add(VezbeTab(notebook, app), text="Moje vežbe")
        notebook.add(ZahteviTab(notebook, app), text="Zahtevi klijenata")
        notebook.add(TreninziTab(notebook, app), text="Treninzi")
        notebook.add(ProfilFrame(notebook, app), text="Profil")


class VezbeTab(ttk.Frame):

    def __init__(self, roditelj, app):
        super().__init__(roditelj)
        self.app = app
        self.trener = app.auth.prijavljeni_korisnik

        self.tabela = napravi_tabelu(
            self, ("ID", "Naziv", "Opis", "Sprava", "Rekviziti"),
            (40, 130, 250, 120, 150))
        self.tabela.bind("<<TreeviewSelect>>", self._popuni_formu)

        forma = ttk.Frame(self)
        forma.pack(fill="x", padx=5, pady=5)

        ttk.Label(forma, text="Naziv:").grid(row=0, column=0, sticky="w",
                                             padx=5)
        self.naziv = ttk.Entry(forma, width=30)
        self.naziv.grid(row=0, column=1, padx=5, sticky="w")

        ttk.Label(forma, text="Opis:").grid(row=1, column=0, sticky="w",
                                            padx=5)
        self.opis = ttk.Entry(forma, width=60)
        self.opis.grid(row=1, column=1, columnspan=3, padx=5, sticky="w")

        ttk.Label(forma, text="Sprava:").grid(row=0, column=2, sticky="w",
                                              padx=5)
        self.sprava = ttk.Combobox(forma, state="readonly", width=25)
        self.sprava.grid(row=0, column=3, padx=5, sticky="w")

        ttk.Label(forma, text="Rekviziti:").grid(row=2, column=0, sticky="nw",
                                                 padx=5)
        self.rekviziti = tk.Listbox(forma, selectmode="multiple", height=4,
                                    exportselection=False, width=30)
        self.rekviziti.grid(row=2, column=1, padx=5, pady=5, sticky="w")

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
        self.sve_sprave = self.app.sprave.sve()
        self.sprava["values"] = ["(nijedna)"] + [s.naziv
                                                 for s in self.sve_sprave]
        self.sprava.current(0)

        self.svi_rekviziti = self.app.rekviziti.svi()
        self.rekviziti.delete(0, "end")
        for r in self.svi_rekviziti:
            self.rekviziti.insert("end", r.naziv)

        self.tabela.delete(*self.tabela.get_children())
        for v in self.app.vezbe.vezbe_trenera(self.trener.id):
            sprava = self.app.sprave.nadji(v.sprava_id)
            rekviziti = ", ".join(
                r.naziv for r in self.svi_rekviziti if r.id in v.rekvizit_ids)
            self.tabela.insert("", "end", values=(
                v.id, v.naziv, v.opis, sprava.naziv if sprava else "-",
                rekviziti or "-"))

    def _procitaj_formu(self):
        indeks = self.sprava.current()
        sprava_id = None if indeks <= 0 else self.sve_sprave[indeks - 1].id
        rekvizit_ids = [self.svi_rekviziti[i].id
                        for i in self.rekviziti.curselection()]
        return (self.naziv.get().strip(), self.opis.get().strip(),
                sprava_id, rekvizit_ids)

    def _popuni_formu(self, _dogadjaj=None):
        id = izabrani_id(self.tabela)
        if id is None:
            return
        vezba = self.app.vezbe.nadji(id)
        self.naziv.delete(0, "end")
        self.naziv.insert(0, vezba.naziv)
        self.opis.delete(0, "end")
        self.opis.insert(0, vezba.opis)
        indeks = 0
        for i, s in enumerate(self.sve_sprave, start=1):
            if s.id == vezba.sprava_id:
                indeks = i
        self.sprava.current(indeks)
        self.rekviziti.selection_clear(0, "end")
        for i, r in enumerate(self.svi_rekviziti):
            if r.id in vezba.rekvizit_ids:
                self.rekviziti.selection_set(i)

    def _dodaj(self):
        try:
            naziv, opis, sprava_id, rekvizit_ids = self._procitaj_formu()
            self.app.vezbe.dodaj(naziv, opis, self.trener.id, sprava_id,
                                 rekvizit_ids)
            self._osvezi()
        except ValueError as e:
            messagebox.showerror("Greška", str(e))

    def _izmeni(self):
        id = izabrani_id(self.tabela)
        if id is None:
            messagebox.showwarning("Vežbe", "Izaberite vežbu u tabeli.")
            return
        try:
            naziv, opis, sprava_id, rekvizit_ids = self._procitaj_formu()
            self.app.vezbe.izmeni(id, naziv, opis, sprava_id, rekvizit_ids)
            self._osvezi()
        except ValueError as e:
            messagebox.showerror("Greška", str(e))

    def _obrisi(self):
        id = izabrani_id(self.tabela)
        if id is None:
            messagebox.showwarning("Vežbe", "Izaberite vežbu u tabeli.")
            return
        if messagebox.askyesno("Brisanje", "Obrisati izabranu vežbu?"):
            self.app.vezbe.obrisi(id)
            self._osvezi()


class ZahteviTab(ttk.Frame):

    def __init__(self, roditelj, app):
        super().__init__(roditelj)
        self.app = app
        self.trener = app.auth.prijavljeni_korisnik
        self.tabela = napravi_tabelu(
            self, ("ID", "Klijent", "Poruka", "Status"), (40, 180, 300, 100))
        dugmad = ttk.Frame(self)
        dugmad.pack(pady=5)
        ttk.Button(dugmad, text="Prihvati", command=self._prihvati).pack(
            side="left", padx=5)
        ttk.Button(dugmad, text="Odbij", command=self._odbij).pack(
            side="left", padx=5)
        ttk.Button(dugmad, text="Osveži", command=self._osvezi).pack(
            side="left", padx=5)
        self._osvezi()

    def _osvezi(self):
        self.tabela.delete(*self.tabela.get_children())
        for z in self.app.zahtevi.zahtevi_trenera(self.trener.id):
            klijent = self.app.auth.nadji(z.klijent_id)
            self.tabela.insert("", "end", values=(
                z.id, klijent.puno_ime if klijent else "?", z.poruka,
                z.status))

    def _obradi(self, akcija):
        id = izabrani_id(self.tabela)
        if id is None:
            messagebox.showwarning("Zahtevi", "Izaberite zahtev u tabeli.")
            return
        zahtev = self.app.zahtevi.repo.nadji(id)
        if zahtev.status != StatusZahteva.NA_CEKANJU:
            messagebox.showwarning("Zahtevi", "Zahtev je već obrađen.")
            return
        akcija(id)
        self._osvezi()

    def _prihvati(self):
        self._obradi(self.app.zahtevi.prihvati)

    def _odbij(self):
        self._obradi(self.app.zahtevi.odbij)


class TreninziTab(ttk.Frame):

    def __init__(self, roditelj, app):
        super().__init__(roditelj)
        self.app = app
        self.trener = app.auth.prijavljeni_korisnik
        self.stavke = []

        self.tabela = napravi_tabelu(
            self, ("ID", "Naziv", "Klijent", "Datum", "Broj vežbi"),
            (40, 150, 180, 100, 80))

        ttk.Button(self, text="Novi trening...",
                   command=self._novi_trening).pack(pady=5)
        self._osvezi()

    def _osvezi(self):
        self.tabela.delete(*self.tabela.get_children())
        for t in self.app.treninzi.treninzi_trenera(self.trener.id):
            klijent = self.app.auth.nadji(t.klijent_id)
            self.tabela.insert("", "end", values=(
                t.id, t.naziv, klijent.puno_ime if klijent else "?",
                t.datum, len(t.stavke)))

    def _novi_trening(self):
        klijent_ids = self.app.zahtevi.klijenti_trenera(self.trener.id)
        if not klijent_ids:
            messagebox.showwarning(
                "Trening", "Nemate klijenata sa prihvaćenim zahtevom.")
            return
        vezbe = self.app.vezbe.vezbe_trenera(self.trener.id)
        if not vezbe:
            messagebox.showwarning(
                "Trening", "Prvo kreirajte bar jednu vežbu.")
            return
        NoviTreningDialog(self, self.app, self.trener, klijent_ids, vezbe)
        self._osvezi()


class NoviTreningDialog(tk.Toplevel):
    #pomocni prozor za novi trening

    def __init__(self, roditelj, app, trener, klijent_ids, vezbe):
        super().__init__(roditelj)
        self.title("Novi trening")
        self.app = app
        self.trener = trener
        self.vezbe = vezbe
        self.stavke = []

        self.klijenti = [app.auth.nadji(id) for id in klijent_ids]

        forma = ttk.Frame(self)
        forma.pack(padx=10, pady=10, fill="x")

        ttk.Label(forma, text="Klijent:").grid(row=0, column=0, sticky="w",
                                               pady=3)
        self.klijent = ttk.Combobox(
            forma, state="readonly", width=28,
            values=[k.puno_ime for k in self.klijenti])
        self.klijent.current(0)
        self.klijent.grid(row=0, column=1, pady=3, sticky="w")

        ttk.Label(forma, text="Naziv:").grid(row=1, column=0, sticky="w",
                                             pady=3)
        self.naziv = ttk.Entry(forma, width=30)
        self.naziv.grid(row=1, column=1, pady=3, sticky="w")

        ttk.Label(forma, text="Datum (dd.mm.gggg):").grid(row=2, column=0,
                                                          sticky="w", pady=3)
        self.datum = ttk.Entry(forma, width=30)
        self.datum.grid(row=2, column=1, pady=3, sticky="w")

        ttk.Label(forma, text="Napomena:").grid(row=3, column=0, sticky="w",
                                                pady=3)
        self.napomena = ttk.Entry(forma, width=30)
        self.napomena.grid(row=3, column=1, pady=3, sticky="w")

        ttk.Separator(self).pack(fill="x", padx=10, pady=5)

        stavka_forma = ttk.Frame(self)
        stavka_forma.pack(padx=10, pady=5, fill="x")
        ttk.Label(stavka_forma, text="Vežba:").grid(row=0, column=0, padx=3)
        self.vezba = ttk.Combobox(stavka_forma, state="readonly", width=20,
                                  values=[v.naziv for v in vezbe])
        self.vezba.current(0)
        self.vezba.grid(row=0, column=1, padx=3)
        ttk.Label(stavka_forma, text="Serije:").grid(row=0, column=2, padx=3)
        self.serije = ttk.Spinbox(stavka_forma, from_=1, to=20, width=4)
        self.serije.set(3)
        self.serije.grid(row=0, column=3, padx=3)
        ttk.Label(stavka_forma, text="Ponavljanja:").grid(row=0, column=4,
                                                          padx=3)
        self.ponavljanja = ttk.Spinbox(stavka_forma, from_=1, to=100, width=4)
        self.ponavljanja.set(10)
        self.ponavljanja.grid(row=0, column=5, padx=3)
        ttk.Button(stavka_forma, text="Dodaj vežbu",
                   command=self._dodaj_stavku).grid(row=0, column=6, padx=5)

        self.lista_stavki = tk.Listbox(self, height=6)
        self.lista_stavki.pack(fill="both", expand=True, padx=10, pady=5)

        dugmad = ttk.Frame(self)
        dugmad.pack(pady=10)
        ttk.Button(dugmad, text="Sačuvaj trening",
                   command=self._sacuvaj).pack(side="left", padx=5)
        ttk.Button(dugmad, text="Otkaži", command=self.destroy).pack(
            side="left", padx=5)

        self.grab_set()
        self.wait_window()

    def _dodaj_stavku(self):
        try:
            vezba = self.vezbe[self.vezba.current()]
            serije = int(self.serije.get())
            ponavljanja = int(self.ponavljanja.get())
        except (ValueError, IndexError):
            messagebox.showerror("Greška", "Neispravan unos stavke.",
                                 parent=self)
            return
        self.stavke.append({"vezba_id": vezba.id, "broj_serija": serije,
                            "broj_ponavljanja": ponavljanja})
        self.lista_stavki.insert(
            "end", "{} - {}x{}".format(vezba.naziv, serije, ponavljanja))

    def _sacuvaj(self):
        try:
            klijent = self.klijenti[self.klijent.current()]
            self.app.treninzi.kreiraj(
                self.naziv.get().strip(), self.trener.id, klijent.id,
                self.datum.get().strip(), self.stavke,
                self.napomena.get().strip())
            messagebox.showinfo("Trening", "Trening je sačuvan.", parent=self)
            self.destroy()
        except ValueError as e:
            messagebox.showerror("Greška", str(e), parent=self)
