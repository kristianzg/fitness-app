#Aplikacija za vođenje evidencije za treninge.
#Pokretanje: py main.py
#default nalog: admin admin

import tkinter as tk

from controllers.auth_kontroler import AuthKontroler
from controllers.oprema_kontroler import SpravaKontroler, RekvizitKontroler
from controllers.vezba_kontroler import VezbaKontroler
from controllers.zahtev_kontroler import ZahtevKontroler
from controllers.trening_kontroler import TreningKontroler
from controllers.ocena_kontroler import OcenaKontroler
from models.korisnik import Administrator, Trener, Klijent
from views.login_view import LoginView
from views.admin_view import AdminView
from views.trener_view import TrenerView
from views.klijent_view import KlijentView


class Aplikacija(tk.Tk):
    """Glavna klasa aplikacije koja drži kontrolere i menja prikaze"""

    def __init__(self):
        super().__init__()
        self.title("Evidencija treninga")
        self.geometry("950x650")

        # MVC controllers
        self.auth = AuthKontroler()
        self.sprave = SpravaKontroler()
        self.rekviziti = RekvizitKontroler()
        self.vezbe = VezbaKontroler()
        self.zahtevi = ZahtevKontroler()
        self.treninzi = TreningKontroler()
        self.ocene = OcenaKontroler()

        self.trenutni_view = None
        self.prikazi(LoginView)

    def prikazi(self, klasa_view):
        if self.trenutni_view is not None:
            self.trenutni_view.destroy()
        self.trenutni_view = klasa_view(self)
        self.trenutni_view.pack(fill="both", expand=True)

    def posle_prijave(self):
        korisnik = self.auth.prijavljeni_korisnik
        if isinstance(korisnik, Administrator):
            self.prikazi(AdminView)
        elif isinstance(korisnik, Trener):
            self.prikazi(TrenerView)
        elif isinstance(korisnik, Klijent):
            self.prikazi(KlijentView)

    def odjava(self):
        self.auth.odjava()
        self.prikazi(LoginView)


if __name__ == "__main__":
    Aplikacija().mainloop()
