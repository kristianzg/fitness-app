import tkinter as tk
from tkinter import ttk, messagebox


class LoginView(ttk.Frame):

    def __init__(self, app):
        super().__init__(app)
        self.app = app

        okvir = ttk.Frame(self)
        okvir.place(relx=0.5, rely=0.4, anchor="center")

        ttk.Label(okvir, text="Evidencija treninga",
                  font=("", 16, "bold")).grid(row=0, column=0, columnspan=2,
                                              pady=(0, 20))
        ttk.Label(okvir, text="Korisničko ime:").grid(row=1, column=0,
                                                      sticky="w", pady=5)
        self.korisnicko_ime = ttk.Entry(okvir, width=25)
        self.korisnicko_ime.grid(row=1, column=1, pady=5)

        ttk.Label(okvir, text="Lozinka:").grid(row=2, column=0, sticky="w",
                                               pady=5)
        self.lozinka = ttk.Entry(okvir, width=25, show="*")
        self.lozinka.grid(row=2, column=1, pady=5)

        ttk.Button(okvir, text="Prijavi se", command=self._prijava).grid(
            row=3, column=0, columnspan=2, pady=(15, 5))
        ttk.Button(okvir, text="Registracija",
                   command=lambda: app.prikazi(RegistracijaView)).grid(
            row=4, column=0, columnspan=2)

    def _prijava(self):
        try:
            self.app.auth.prijava(self.korisnicko_ime.get().strip(),
                                  self.lozinka.get())
            self.app.posle_prijave()
        except ValueError as e:
            messagebox.showerror("Greška", str(e))


class RegistracijaView(ttk.Frame):

    def __init__(self, app):
        super().__init__(app)
        self.app = app

        okvir = ttk.Frame(self)
        okvir.place(relx=0.5, rely=0.45, anchor="center")

        ttk.Label(okvir, text="Registracija", font=("", 16, "bold")).grid(
            row=0, column=0, columnspan=2, pady=(0, 15))

        ttk.Label(okvir, text="Tip naloga:").grid(row=1, column=0, sticky="w",
                                                  pady=5)
        self.uloga = tk.StringVar(value="klijent")
        radio = ttk.Frame(okvir)
        radio.grid(row=1, column=1, sticky="w")
        ttk.Radiobutton(radio, text="Klijent", variable=self.uloga,
                        value="klijent",
                        command=self._osvezi_dodatno).pack(side="left")
        ttk.Radiobutton(radio, text="Trener", variable=self.uloga,
                        value="trener",
                        command=self._osvezi_dodatno).pack(side="left")

        self.polja = {}
        labele = ["Korisničko ime", "Lozinka", "Ime", "Prezime", "Email"]
        for i, labela in enumerate(labele, start=2):
            ttk.Label(okvir, text=labela + ":").grid(row=i, column=0,
                                                     sticky="w", pady=5)
            entry = ttk.Entry(okvir, width=25,
                              show="*" if labela == "Lozinka" else "")
            entry.grid(row=i, column=1, pady=5)
            self.polja[labela] = entry

        self.dodatno_labela = ttk.Label(okvir, text="Datum rođenja:")
        self.dodatno_labela.grid(row=7, column=0, sticky="w", pady=5)
        self.dodatno = ttk.Entry(okvir, width=25)
        self.dodatno.grid(row=7, column=1, pady=5)

        ttk.Button(okvir, text="Registruj se", command=self._registruj).grid(
            row=8, column=0, columnspan=2, pady=(15, 5))
        from views.login_view import LoginView as LV
        ttk.Button(okvir, text="Nazad na prijavu",
                   command=lambda: app.prikazi(LV)).grid(
            row=9, column=0, columnspan=2)

    def _osvezi_dodatno(self):
        if self.uloga.get() == "klijent":
            self.dodatno_labela.config(text="Datum rođenja:")
        else:
            self.dodatno_labela.config(text="Specijalnost:")

    def _registruj(self):
        try:
            argumenti = [self.polja["Korisničko ime"].get().strip(),
                         self.polja["Lozinka"].get(),
                         self.polja["Ime"].get().strip(),
                         self.polja["Prezime"].get().strip(),
                         self.polja["Email"].get().strip(),
                         self.dodatno.get().strip()]
            if self.uloga.get() == "klijent":
                self.app.auth.registruj_klijenta(*argumenti)
            else:
                self.app.auth.registruj_trenera(*argumenti)
            messagebox.showinfo("Registracija",
                                "Uspešna registracija. Prijavite se.")
            self.app.prikazi(LoginView)
        except ValueError as e:
            messagebox.showerror("Greška", str(e))
