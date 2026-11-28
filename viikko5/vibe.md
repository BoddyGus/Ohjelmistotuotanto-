# Vibe-koodauksen katselmointiraportti


Agentti päätyi toimivaan ja tehtävän laajuuteen sopivaan ratkaisuun. Ohtuvaraston
`Varasto`-luokkaa käytetään edelleen saldon liiketoimintalogiikkaan, ja Flaskilla
toteutettu suomenkielinen käyttöliittymä mahdollistaa varastojen luomisen,
saldojen tarkastelun sekä tavaran lisäämisen ja ottamisen. Varastot säilyvät
muistissa palvelimen käynnissäolon ajan, mikä vastasi tehtävän rajausta.

## Toimivuuden varmistaminen

Ajoin Ohtuvarasto-repositoriossa komennot `uv run pytest`,
`uv run coverage run --branch -m pytest`, `uv run coverage report` ja
`uv run pylint src`. Lopputilanteessa kaikki 44 testiä menivät läpi,
haarakattavuus oli 100 % ja Pylint antoi 10/10. Tarkistin myös Flaskin reitit
komennolla `uv run flask --app src.web routes`. GitHub Actions käynnistyi
`main`-haaraan tehdyn mergen jälkeen; sen lopputuloksen tarkistin työnkulun
sivulta.

## Testit

Agentti lisäsi Flaskin test clientillä automatisoidut testit. Ne tarkistavat
tyhjän etusivun, varastojen luonnin ja listauksen, virheelliset lomakesyötteet,
lisäyksen ja oton, kapasiteetin sekä saldon rajat ja tuntemattomat reitit.
Katselmointipalautteen jälkeen virheellisten määrien testit kattavat sekä
lisäys- että ottotoiminnon. Testit ovat nopeita eivätkä tarvitse käynnissä
olevaa palvelinta. Mielestäni ne ovat hyviä, koska ne testaavat käyttäjän
näkökulmasta HTTP-pyyntöjen ja näkyvän tuloksen yhteistoimintaa, ja mukana on
myös olemassa oleva varastoluokan testikokonaisuus.

## Koodin luettavuus ja oppiminen

Koodi on pieneen sovellukseen nähden selkeää: sovelluksen luonti, reitit,
syötteiden validointi ja HTML-templaten käyttö on helppo löytää. Jinja-template
hoitaa käyttäjän tekstin escapingin, ja saldoa muutetaan POST-pyynnöillä.
Riippuvuudet ja käynnistysohjeet lisättiin projektiin.

Opin lukemalla toteutusta Flaskin sovellustehtaan (`create_app`), test clientin
ja flash-viestien käyttöä. Lisäksi perehdyin siihen, että sovelluksen
moduuli-importtien on toimittava samalla tavalla Flaskin komentoriviltä ja
pytestissä. Kattavuus- ja lint-ajot auttoivat löytämään sekä käsittelemään
puuttuvan ottotilanteen testin ja koodin tyyliongelmat.

## Katselmointi

Tein GitHubissa PR:ään kommentoivan katselmoinnin ja pyysin virheellisten
määrien validoinnille testin myös tavaran ottamisen yhteydessä. Agentti lisäsi
parametrisoidun testin molemmille toiminnoille ja puski muutoksen samaan
haaraan. Ajoin testit ja tarkistukset uudelleen ennen PR:n mergeämistä.

Ratkaisu oli tässä rajatussa tehtävässä onnistunut, mutta en pidä agentin
tuottamaa koodia automaattisesti valmiina: jouduin lukemaan toteutuksen ja
tarkistamaan sekä reitit, syötteiden käsittelyn että testien kattavuuden.
Katselmoinnin lisätesti paransi varmuutta, koska ensimmäinen testiversio ei
vielä tarkistanut samaa validointia kummankin toiminnon kautta.
