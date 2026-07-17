#zajednicke komponente
import tkinter as tk
from tkinter import ttk, messagebox


def napravi_tabelu(roditelj, kolone, sirine=None):
    #Pravi ttk.Treeview tabelu sa skrolbarom i vraća je
    okvir = ttk.Frame(roditelj)
    okvir.pack(fill="both", expand=True, padx=5, pady=5)
    tabela = ttk.Treeview(okvir, columns=kolone, show="headings",
                          selectmode="browse")
    for i, k in enumerate(kolone):
        tabela.heading(k, text=k)
        sirina = sirine[i] if sirine else 120
        tabela.column(k, width=sirina, anchor="w")
    skrol = ttk.Scrollbar(okvir, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=skrol.set)
    tabela.pack(side="left", fill="both", expand=True)
    skrol.pack(side="right", fill="y")
    return tabela


def izabrani_id(tabela):
    #Vraća ID (prva kolona) izabranog reda ili None
    izbor = tabela.selection()
    if not izbor:
        return None
    return int(tabela.item(izbor[0], "values")[0])


class OcenaDialog(tk.Toplevel):
    #Dijalog za unos ocene (1-5) i komentara.

    def __init__(self, roditelj, naslov="Ocenjivanje"):
        super().__init__(roditelj)
        self.title(naslov)
        self.resizable(False, False)
        self.rezultat = None

        ttk.Label(self, text="Ocena (1-5):").grid(row=0, column=0,
                                                  padx=10, pady=5, sticky="w")
        self.spin = ttk.Spinbox(self, from_=1, to=5, width=5)
        self.spin.set(5)
        self.spin.grid(row=0, column=1, padx=10, pady=5, sticky="w")

        ttk.Label(self, text="Komentar:").grid(row=1, column=0,
                                               padx=10, pady=5, sticky="w")
        self.komentar = ttk.Entry(self, width=35)
        self.komentar.grid(row=1, column=1, padx=10, pady=5)

        dugmad = ttk.Frame(self)
        dugmad.grid(row=2, column=0, columnspan=2, pady=10)
        ttk.Button(dugmad, text="Potvrdi", command=self._potvrdi).pack(
            side="left", padx=5)
        ttk.Button(dugmad, text="Otkaži", command=self.destroy).pack(
            side="left", padx=5)

        self.grab_set()
        self.wait_window()

    def _potvrdi(self):
        try:
            vrednost = int(self.spin.get())
            if not 1 <= vrednost <= 5:
                raise ValueError
        except ValueError:
            messagebox.showerror("Greška", "Ocena mora biti broj od 1 do 5.",
                                 parent=self)
            return
        self.rezultat = (vrednost, self.komentar.get())
        self.destroy()


class ProfilFrame(ttk.Frame):
    #Tab za izmenu korisničkih podataka na profilu

    def __init__(self, roditelj, app):
        super().__init__(roditelj)
        self.app = app
        korisnik = app.auth.prijavljeni_korisnik

        ttk.Label(self, text="Korisničko ime: " + korisnik.korisnicko_ime,
                  font=("", 10, "bold")).grid(row=0, column=0, columnspan=2,
                                              padx=10, pady=10, sticky="w")
        self.polja = {}
        podaci = [("Ime", korisnik.ime), ("Prezime", korisnik.prezime),
                  ("Email", korisnik.email), ("Nova lozinka", "")]
        for i, (labela, vrednost) in enumerate(podaci, start=1):
            ttk.Label(self, text=labela + ":").grid(row=i, column=0, padx=10,
                                                    pady=5, sticky="w")
            entry = ttk.Entry(self, width=30,
                              show="*" if "lozinka" in labela.lower() else "")
            entry.insert(0, vrednost)
            entry.grid(row=i, column=1, padx=10, pady=5, sticky="w")
            self.polja[labela] = entry

        ttk.Button(self, text="Sačuvaj izmene", command=self._sacuvaj).grid(
            row=len(podaci) + 1, column=0, columnspan=2, pady=15)

    def _sacuvaj(self):
        try:
            korisnik = self.app.auth.prijavljeni_korisnik
            ime = self.polja["Ime"].get().strip()
            prezime = self.polja["Prezime"].get().strip()
            if not ime or not prezime:
                raise ValueError("Ime i prezime su obavezni.")
            self.app.auth.izmeni_profil(
                korisnik, ime=ime, prezime=prezime,
                email=self.polja["Email"].get().strip(),
                lozinka=self.polja["Nova lozinka"].get() or None)
            messagebox.showinfo("Profil", "Podaci su uspešno izmenjeni.")
        except ValueError as e:
            messagebox.showerror("Greška", str(e))
