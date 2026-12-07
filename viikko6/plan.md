# Kokemuksia kyselykielen suunnittelusta ja toteutuksesta

## Ensimmäinen suunnitelma ja sen muutokset

Ensimmäisessä suunnitelmassa ehdotettiin kyselyrakentajan toiminnan
yksikkötestaamista, erillistä parserimoduulia, rekursiivista jäsennystä ja
virhetilanteiden kattavaa testaamista. Suunnitelman perusrakenne oli hyvä, mutta
pyysin agenttia tarkentamaan sitä ennen toteutusta.

Tarkennuksessa määriteltiin julkiseksi rajapinnaksi `parse(text)` moduulissa
`query_parser.py`. Pyysin myös kuvaamaan tarkemmin tokenisoinnin, tokenien
1-pohjaiset sijainnit virheilmoituksissa sekä sen, miten `QueryBuilder` yhdistää
AND-haarat ja OR-haarat. Lisäsimme suunnitelmaan testin, joka paljastaa väärän
operaattoriprioriteetin: PHI-joukkueen pelaajan tulee täyttää PHI-haara ilman,
että häneltä vaaditaan myös EDM-haaran pistemäärää. Lisäksi rajasimme tehtävän
mukaista kielioppia: `not`-operaatiota ei lisätty, koska se ei kuulu
vaatimuksiin.

## Toteutuksen suhde suunnitelmaan

Toteutus noudatti suunnitelman pääkohtia. Parseri on omassa
`query_parser.py`-moduulissaan, ja se käyttää valmiita `QueryBuilder`-metodeja
matcherien rakentamiseen. Jäsentäminen on jaettu OR- ja AND-tasoihin, jolloin
`and` sitoo vahvemmin kuin `or`. Parserille lisättiin oma `QueryParseError`,
jossa ilmoitetaan virheen 1-pohjainen merkkisijainti.

Kävin toteutuksen läpi ja tarkensin lisäksi lukujen tokenisointia: hyväksytyt
numerot ovat ASCII-desimaalilukuja, joten kaikki tokenizerin hyväksymät
lukumerkit voi muuntaa kokonaisluvuksi. Testeihin lisättiin täsmälleen tehtävän
kaksi kyselyesimerkkiä sekä erillinen testi prioriteettivirheen varalta.

## Koodin ymmärrettävyys ja rakenne

Koodi on mielestäni kohtuullisen selkeästi jaettu osiin. Tokenisointi muuttaa
merkkijonon tunnisteiksi ja operaattoreiksi, ja parseri kokoaa niistä
kyselyrakenteen. AND- ja OR-ehtojen käsittely on erotettu omiksi metodeikseen,
mikä tekee prioriteetin seuraamisesta helpompaa. `QueryBuilder` pitää
vertailujen toiminnan erillään parserista, eikä parseri kopioi matcherien
toimintalogiikkaa.

Yksikkötestit tarkistavat vertailujen rajat, virheelliset syötteet,
operaattorien prioriteetin ja sen, että jäsennetyt kyselyt tuottavat samat
tulokset kuin vastaavat builder-kyselyt. Lisäksi ajoin molemmat tehtävän
esimerkit NHL:n 2024–25 pelaajatiedoilla ja varmistin, että tulosten pelaajat
täsmäävät annettuihin listoihin.

## Mitä opin?

Opin, miten yksinkertaisen kyselykielen jäsennin voidaan rakentaa
vaiheittain tokenisoinnin ja rekursiivisen jäsennyksen avulla. Opin myös,
että operaattorien prioriteetti kannattaa ilmaista kieliopissa eri
jäsennystasoina eikä yrittää korjata tulkintaa jälkikäteen. Lisäksi ymmärsin
paremmin, miten parseri voi tuottaa olemassa olevia olioita hyödyntämällä
builderia, jolloin eri osat pysyvät vastuultaan rajattuina.
