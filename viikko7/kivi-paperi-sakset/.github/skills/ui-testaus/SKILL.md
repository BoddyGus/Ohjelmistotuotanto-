---
name: ui-testaus
description: 'Testaa Kivi-paperi-sakset-sovelluksen web-käyttöliittymä selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään tarkistamaan, toimiiko peli.'
---

# Käyttöliittymän testaaminen

1. Käynnistä sovellus projektin juuressa komennolla `uv run python src/web_app.py`. Se kuuntelee osoitteessa `http://127.0.0.1:8000` (älä käytä Macin porttia 5000).
2. Käytä selainta Playwright MCP:n avulla. Tarkista, että etusivu latautuu ja pelimuodon valinta näkyy.
3. Pelaa yksi kierros kaikissa kolmessa tilassa: kaksinpeli, helppo tekoäly ja vaikea tekoäly. Tarkista, että pistetilanne ja kierroksen tulos päivittyvät.
4. Tarkista kaksinpelissä virheelliset siirrot API:n kautta sekä pelin loppuminen vasta kun pelaajalla on vähintään kolme voittoa ja kahden voiton johto. Tarkista, ettei päättynyttä peliä voi jatkaa.
5. Raportoi jokainen testattu tilanne ja sen tulos, mahdolliset virheet sekä selaimen ja käytetyn osoitteen.
