# Tehtävä 7: oma MCP-palvelin

Hakemistoon `query-language` on kopioitu viikon 6 kyselykieliprojekti. Sen `mcp_server.py` tarjoaa työkalut `top_scorers`, `team_players` ja `query_players`. Viimeksi mainittu käyttää suoraan viikon 6 `parse`-funktiota, joten kyselyt tukevat joukkue-, maali-, syöttö- ja pistemääräehtoja sekä `and`/`or`-operaattoreita. Työkalujen docstringeissä kuvataan parametrit ja kyselysyntaksi. Kutsut kirjoitetaan projektin `mcp.log`-tiedostoon.

Palvelimen asetukset on lisätty sekä VS Coden `.vscode/mcp.json`-tiedostoon että OpenCoden `opencode.json`-tiedostoon. MCP SDK:n 2.x-versio oli yhteensopimaton esimerkin FastMCP-importin kanssa, joten riippuvuudeksi on asetettu `mcp[cli]<2`; SDK:n 1.x sisältää `mcp.server.fastmcp.FastMCP`-rajapinnan.

Palvelimen moduuli kääntyy Pythonilla, ja alkuperäisen kyselyparserin testit voi ajaa `uv run pytest` -komennolla. Työkalujen toiminnallisia verkkokutsuja, Inspector-testausta tai agentin tekemiä MCP-kutsuja ei ole suoritettu tässä työssä. Siksi havaintoja siitä, osasiko agentti käyttää työkaluja tai miten docstringit muuttivat sen toimintaa, ei voi vielä raportoida.

Jos MCP-palvelin saisi muuttaa dataa, virheellinen tai väärin rajattu agenttikutsu voisi tehdä pysyviä muutoksia. Epäluotettava ulkoinen datalähde voi puolestaan toimittaa virheellistä tai haitallista sisältöä, johon agentti luottaa. Käyttöoikeuksien rajaaminen, syötteiden tarkistus, lähteen validointi ja muutosten lokitus vähentäisivät riskejä.
