# Tehtävä 5: agentin käyttö kokemuksena

Käytin työssä tekoälyavusteista kehitystä suunnittelun ja toteutuksen tukena. Pelin yhteinen kierroslogiikka erotettiin pelimuodoista template-metodiksi, ja käyttöliittymä käyttää näitä samoja peliluokkia web-API:n kautta.

Varmistin toiminnan ajamalla `uv run pytest`-testit sekä Robot Frameworkin Chromium-selaintestit komennolla `uv run robot tests/robot/kps.robot`. API-testit tarkistavat pelimuodot, virheellisen syötteen, pelin päättymisen ja sen, että 3–2-tilanne ei päätä peliä. Robot-testit pelaavat selaimessa kaksinpeliä sekä molempia tekoälymuotoja.

Agentin antamia ratkaisuja pitää ohjata ja tarkistaa erityisesti testien API-oletusten ja selaimen käyttöliittymän kohdalla. Itse pelimuutos oli yksinkertainen, kun lopetusehto sijoitettiin tuomariluokkaan. Web-käyttöliittymän rakenne ja API-kutsut ovat luettavissa erillisinä tiedostoina, ja olemassa olevat tekoälyluokat pysyivät pelimoodeissa käytössä.

Robot-testit tarkastavat oikeita käyttäjäpolkuja selaimessa, ja API-testit tarkentavat lopetusehdon raja-arvot. Ensimmäinen selainajokerta paljasti testin virheellisen vertailun selaimen boolean-ominaisuudelle; testi korjattiin ja ajettiin uudelleen onnistuneesti.

Projektissa on katselmoinnin komentotiedosto sekä käyttöliittymän testauksen skill, joiden ohjeet kattavat koko projektin tai toistuvan selainpolun. Niiden löytyminen ja automaattinen latautuminen kannattaa tarkistaa käytössä olevassa VS Code/OpenCode-ympäristössä; tässä työssä niitä ei ajettu kyseisten editorien chat-harnessien kautta. Vastaavaa syytä noudattaa myös katselmointituloksen tarkistamisessa: prompt pyytää käymään kaikki lähde- ja testitiedostot läpi ja raportoimaan polut, mutta varsinainen editorissa tuotettu katselmointi täytyy tehdä ennen kuin löydöksiä tai promptin noudattamista voi raportoida kokemuksena.

Työ konkretisoi, että automaattiset testit antavat varmuutta pelin logiikasta ja käyttöliittymäpoluista, mutta suunnitteluratkaisut sekä testien kattavuus on silti luettava ja ymmärrettävä itse. Koodikatselmoinnin löydöksiä ja henkilökohtaista kokemusta ei ole mielekästä keksiä: nämä osat tulee täydentää editorissa tehtävän katselmoinnin ja omien havaintojen perusteella.
