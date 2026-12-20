from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KiviPaperiSakset):
    def __init__(self):
        super().__init__()
        self.mode = "c"
        self.tekoaly = TekoalyParannettu(10)

    def _toisen_siirto(self, ekan_siirto, tokan_siirto=None):
        return self.tekoaly.anna_siirto()

    def _siirto_kirjattu(self, ekan_siirto):
        self.tekoaly.aseta_siirto(ekan_siirto)
