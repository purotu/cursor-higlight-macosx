# KursoriKorostin

Pieni macOS-valikkopalkkisovellus, joka piirtää värillisen, läpikuultavan
renkaan hiiren osoittimen ympärille. Helpottaa kursorin huomaamista
esityksissä, etäopetuksessa ja kuvaruutunauhoituksissa.

- Rengas seuraa kursoria kaikilla työtiloilla
- Väri vaihdettavissa: punainen, keltainen, vihreä, sininen
- Koko vaihdettavissa: pieni, keskikoko, iso
- Piilotettavissa/näytettävissä ja suljettavissa valikkopalkin kuvakkeesta
- Ei tarvitse erityisiä käyttöoikeuksia (ei Accessibility-lupaa)

## Lataus valmiina sovelluksena (ei koodaustaitoja tarvita)

1. Avaa tämän repositorion **Releases**-sivu (linkki repon etusivun
   oikeasta reunasta, tai `https://github.com/<käyttäjätunnus>/<repo>/releases`).
2. Lataa uusimman julkaisun `KursoriKorostin-vX.Y.Z.zip`.
3. Pura zip-tiedosto ja siirrä `KursoriKorostin.app` esim. Ohjelmat-kansioon.
4. Koska sovellusta ei ole allekirjoitettu Apple-kehittäjätunnuksella,
   ensimmäisellä käynnistyskerralla pitää tehdä:
   **oikea klikkaus (tai Ctrl+klikkaus) sovelluksen päällä → Avaa → Avaa**.
   Tämän jälkeen sovellus käynnistyy normaalisti tuplaklikkaamalla.
5. Valikkopalkkiin ilmestyy punainen 🔴-kuvake, josta löytyvät kaikki
   asetukset.

Sovellus ei näy Dockissa – se on tarkoituksella pelkkä valikkopalkin
apuohjelma.

## Kehitys / manuaalinen kääntäminen paikallisesti

Jos haluat muokata koodia tai kääntää sovelluksen itse ilman GitHub
Actionsia:

```bash
git clone https://github.com/<käyttäjätunnus>/<repo>.git
cd <repo>
python3 -m venv venv
source venv/bin/activate
pip install rumps pyobjc py2app
python3 setup.py py2app
open dist/KursoriKorostin.app
```

Skriptiä `cursor_highlight.py` voi ajaa myös suoraan ilman kääntämistä:

```bash
python3 cursor_highlight.py
```

## Miten automaattinen julkaisu toimii

Repossa on GitHub Actions -workflow
(`.github/workflows/build-and-release.yml`), joka kääntää sovelluksen
oikealla macOS-koneella GitHubin palvelimilla ja julkaisee valmiin
`.app`:in zipattuna Releases-sivulle automaattisesti, kun push:aat uuden
versiotagin:

```bash
git tag v1.0.0
git push origin v1.0.0
```

Muutaman minuutin kuluttua uusi julkaisu ilmestyy Releases-sivulle valmiina
ladattavaksi – kenenkään ei tarvitse asentaa Pythonia tai mitään
riippuvuuksia.

Workflow'n voi käynnistää myös käsin Actions-välilehdeltä
("Run workflow") testausta varten, tai se käynnistyy automaattisesti kun
julkaiset Releasen suoraan GitHubin web-käyttöliittymästä.

## Oman repositorion perustaminen tästä paketista

1. Luo GitHubissa uusi tyhjä repositorio (Public, ilman README/LICENSE-
   valintoja, koska ne tulevat tästä paketista).
2. Pura tämä zip-paketti koneellesi ja aja puretussa kansiossa:

   ```bash
   git init
   git add .
   git commit -m "Ensimmäinen versio"
   git branch -M main
   git remote add origin https://github.com/<käyttäjätunnus>/<repo>.git
   git push -u origin main
   ```

3. Julkaise ensimmäinen automaattikäännetty versio:

   ```bash
   git tag v1.0.0
   git push origin v1.0.0
   ```

4. Seuraa käännöksen etenemistä repon **Actions**-välilehdeltä. Kun ajo on
   vihreä, valmis zip löytyy **Releases**-sivulta.

Jos et halua käyttää `git`-komentoriviä, voit myös luoda repon GitHubin
web-käyttöliittymässä ja raahata tiedostot sinne "Add file → Upload files"
-toiminnolla; muista silloin luoda julkaisu (Release) web-käyttöliittymästä
tagilla `v1.0.0`, jotta automaattikäännös laukeaa.

## Vianetsintä

Katso käännösvaiheen yleisimmät virheet ja korjaukset Actions-ajon
lokista (klikkaa epäonnistunutta ajoa Actions-välilehdellä). Yleisin syy
paikallisessa kääntämisessä on riippuvuuksien asennus järjestelmän
Pythoniin virtuaaliympäristön sijaan – varmista että `(venv)` näkyy
komentokehotteen alussa ennen `pip install`-komentoa.

## Lisenssi

[MIT](LICENSE)
