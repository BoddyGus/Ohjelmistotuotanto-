# Tehtävä 6: Playwright MCP ja skillsit

Projektiin on lisätty Playwright MCP:n VS Code- ja OpenCode-määritykset polkuun `kivi-paperi-sakset/.vscode/mcp.json` ja `kivi-paperi-sakset/opencode.json`. Lisäksi projektissa on käyttöliittymän testausohjeet VS Coden skills-polussa `.github/skills/ui-testaus/SKILL.md` ja OpenCoden skills-polussa `.opencode/skills/ui-testaus/SKILL.md`. Ohje käynnistää sovelluksen portissa 8000 ja pyytää pelaamaan kaikki moodit selaimessa.

Käyttöliittymän toiminnan tarkistin Robot Frameworkin Browser-kirjastolla Chromium-selaimessa. Testit pelasivat kaksinpeliä sekä helppoa ja vaikeaa tekoälyä vastaan. Tuloksena molemmat Robot-testit läpäisivät. Tässä työssä Playwright MCP -palvelinta ei käynnistetty agenttikeskustelussa, joten MCP-agentin erillisiä selainhavaintoja ei ole kirjattu.

Skills-tiedoston kuvaus kertoo sekä toiminnon että käyttötilanteet (UI:n muuttaminen tai sen toiminnan tarkistaminen), jotta agentti voi päätellä, milloin ohjeet ovat tarpeen. Skillsin löytyminen ja automaattinen latautuminen tulee vielä tarkistaa VS Coden `/skills`-näkymästä tai OpenCode-keskustelussa.

Skill sopii toistuviin rajattuihin työohjeisiin, prompt/command kertaluonteiseen tai tarkoituksella käynnistettävään tehtävään ja AGENTS.md projektin yleisiin jatkuviin sääntöihin. MCP lisää agentille uusia ulkoisia työkaluja, kuten selaimen käytön.
