from tuomari import Tuomari


class KiviPaperiSakset:
    """Yhteinen pelilooppi ja pelitila kaikille KPS-pelimuodoille."""

    def __init__(self):
        self.tuomari = Tuomari()
        self.mode = None

    def pelaa(self):
        print("Peli loppuu, kun pelaaja antaa virheellisen siirron (k, p tai s).")

        while not self.tuomari.peli_paattynyt:
            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            tulos = self.pelaa_siirto(ekan_siirto)
            if not tulos["valid"]:
                break

            print(f"Toisen pelaajan siirto: {tulos['second_move']}")
            print(self.tuomari)

        print("Kiitos!")
        print(self.tuomari)

    def pelaa_siirto(self, ekan_siirto, tokan_siirto=None):
        """Kirjaa yhden kierroksen ja palauttaa kierroksen sekä pelin tilanteen."""
        if self.tuomari.peli_paattynyt:
            return self._tulos(False, "Peli on jo päättynyt.")
        if not self._onko_ok_siirto(ekan_siirto):
            return self._tulos(False, "Ensimmäinen siirto pitää olla k, p tai s.")

        tokan_siirto = self._toisen_siirto(ekan_siirto, tokan_siirto)
        if not self._onko_ok_siirto(tokan_siirto):
            return self._tulos(False, "Toinen siirto pitää olla k, p tai s.")

        self.tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        self._siirto_kirjattu(ekan_siirto)
        return self._tulos(True, None, ekan_siirto, tokan_siirto)

    def _tulos(self, valid, error, first_move=None, second_move=None):
        return {
            "valid": valid,
            "error": error,
            "first_move": first_move,
            "second_move": second_move,
            "first_score": self.tuomari.ekan_pisteet,
            "second_score": self.tuomari.tokan_pisteet,
            "draws": self.tuomari.tasapelit,
            "finished": self.tuomari.peli_paattynyt,
            "winner": self.tuomari.voittaja,
        }

    def tila(self):
        """Palauta pelin nykyinen pistetilanne käyttöliittymää varten."""
        return self._tulos(True, None)

    def _toisen_siirto(self, ekan_siirto, tokan_siirto=None):
        raise NotImplementedError("Aliluokan tulee toteuttaa toisen siirto")

    @property
    def ihmispelaaja_toisena(self):
        return False

    def _siirto_kirjattu(self, ekan_siirto):
        pass

    @staticmethod
    def _onko_ok_siirto(siirto):
        return siirto in ("k", "p", "s")
