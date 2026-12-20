from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly


def luo_peli(tyyppi):
    """Luo pelimuoto tunnisteesta a (kaksinpeli), b (helppo) tai c (vaikea)."""
    pelit = {
        "a": KPSPelaajaVsPelaaja,
        "b": KPSTekoaly,
        "c": KPSParempiTekoaly,
    }
    peli = pelit.get(tyyppi)
    return peli() if peli else None
