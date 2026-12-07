class Summa:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._edellinen_arvo = sovelluslogiikka.arvo()

    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.plus(self._syotteen_arvo())

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)

    def _syotteen_arvo(self):
        try:
            return int(self._lue_syote())
        except ValueError:
            return 0


class Erotus(Summa):
    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.miinus(self._syotteen_arvo())


class Nollaus(Summa):
    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.nollaa()


class Kumoa:
    def __init__(self, edellisen_komennon_hakija):
        self._edellisen_komennon_hakija = edellisen_komennon_hakija

    def suorita(self):
        edellinen_komento = self._edellisen_komennon_hakija()
        if edellinen_komento is not None:
            edellinen_komento.kumoa()

    def kumoa(self):
        pass
