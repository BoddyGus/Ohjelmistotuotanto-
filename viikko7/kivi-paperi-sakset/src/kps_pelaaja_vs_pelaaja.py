from kivi_paperi_sakset import KiviPaperiSakset


class KPSPelaajaVsPelaaja(KiviPaperiSakset):
    def __init__(self):
        super().__init__()
        self.mode = "a"

    @property
    def ihmispelaaja_toisena(self):
        return True

    def _toisen_siirto(self, ekan_siirto, tokan_siirto=None):
        if tokan_siirto is not None:
            return tokan_siirto
        return input("Toisen pelaajan siirto: ")
