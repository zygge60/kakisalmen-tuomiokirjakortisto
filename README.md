# Käkisalmen tuomiokirjakortisto – hakukone

**Versio 1.0** · Tekijä: Jari Aro (jari.t.aro at gmail.com)

Selaimessa toimiva hakukone Kansallisarkiston **Käkisalmen läänin tuomiokirjakortistoon** (1600-luku). Hakukone yhdistää kortiston neljä osaa (asiasanat, talonpojat, säätyläiset ja paikannimet) yhdeksi aineistoksi, jossa haun yksikkönä on oikeusjuttu. Juttuja on noin 22 000 ja käräjiä 890 vuosilta 1636–1700. Jokaisesta jutusta pääsee suoraan digitoituun tuomiokirjaan Astiassa ja Digihakemistossa.

![Hakukone](docs/kuvakaappaus.png)

## Ominaisuudet

- **Nimihaku kirjoitusasun vaihtelu huomioiden.** Saman nimen kirjoitusasut yhdistetään (w/v, f/ff/v, ck/k, ch/h, z/s, kaksoiskirjaimet, ä/e, etunimien venyttävä h, päätteet -inen/-ain/-oin). Esimerkiksi *Hämäläinen* löytää myös asut Hämäläin, Hämeläin ja Hemelein, ja *Olof* löytää myös asun Oloff. Löytyneet asut näkyvät listana, ja vääriä voi karsia. Lisäksi valittavana ovat väljä haku (1–2 kirjaimen ero) ja tarkka haku.
- **Usean henkilön haku.** Henkilöitä yhdistetään nimikentässä merkeillä `&` (ja), `/` (tai) ja `!` (ei), ja sulkeilla voi ryhmitellä: `Hämäläinen & Langinen` (jutut, joissa mainitaan molemmat), `Hämäläinen / Langinen` (jompikumpi), `Hämäläinen !Langinen` (Hämäläinen mutta ei Langista), `(Hämäläinen / Langinen) !Pekkinen`. Peräkkäiset sanat ilman merkkiä tarkoittavat yhtä henkilöä (`Matts Hämäläin`). Ilman sulkeita `!` sitoo ensin, sitten `&` ja viimeisenä `/`. Tai-merkiksi käy myös pystyviiva `|`.
- **Jokerimerkit.** `*` tai `%` korvaa minkä tahansa määrän merkkejä ja `_` yhden merkin, sanan alussa, keskellä tai lopussa: `Hämäl*`, `*läinen`, `H*nen`, `Häm_läinen`. Jokerit toimivat nimessä, arvossa ja ammatissa, paikannimessä ja asiasanassa.
- **Arvo- ja ammattihaku suomenkielisillä hakumuodoilla.** Talonpoikien ammatti tai asema ja säätyläisten arvo tai virka on erotettu nimestä ja kotipaikasta omaksi tiedokseen. Kortistossa ne ovat lähteen kirjoitusasussa (kirkkoherra on esimerkiksi *kyrckioheerde*, *kyrkoherde*, *pastor* tai *kirkkoherra*). Sanasto antaa kirjoitusasuille suomenkielisen hakumuodon, joten haku *kirkkoherra* löytää ne kaikki; haku osuu myös sanan osaan (*vouti* löytää kruununvoudit ja siltavoudit) ja kortin alkuperäiseen tekstiin (`kyrck*`). Jos kortissa on toisen henkilön arvo, hakumuodossa ovat molemmat tiedot (*kirkkoherran poika*, *kapteenin renki*), ja se löytyy kummallakin sanalla. Löytyneet hakumuodot näkyvät luettelona, josta voi rajata pois ne, joita ei halua mukaan. *Kaikki hakumuodot* avaa koko sanaston luettelona: hakumuodot juttumäärineen ja yleisimpine kirjoitusasuineen, yleisyyden tai aakkosten mukaan, kirjoittamalla rajattavissa. Hakumuotoja on 214, ja ne kattavat 98,5 % maininnoista. Arvo tai ammatti on 1 757 talonpojalla ja 4 819 säätyläismaininnalla.
- **Asiasanahaku** kortiston 2 196 asiasanalla. Ehdotukset näkyvät kirjoitettaessa, ja haku voi kattaa myös kaikki asiasanat, joissa hakusana esiintyy (esim. *velka*). *Kaikki asiasanat* avaa luettelon juttumäärineen: yleisimmät ensin tai aakkosjärjestyksessä, kirjoittamalla rajattavissa. Kun haku on rajattu, esimerkiksi pitäjään, luettelossa ovat vain niiden juttujen asiasanat.
- **Paikannimihaku** paikannimikortistosta sekä talonpoikien ja säätyläisten kotipaikoista nimen alkuosalla. Kirjoitusasut yhdistetään kuten nimissä, ja vähintään kuuden kirjaimen haussa sallitaan yhden kirjaimen ero (*Tiurula* löytää myös asun *Tiurala*). Mukaan voi siksi tulla muitakin samankaltaisia nimiä; tarkka haku rajaa ne pois.
- **Rajaukset:** pitäjä ja vuodet sekä jakaumat pitäjittäin ja vuosikymmenittäin. Jakaumapalkkia klikkaamalla haku rajautuu.
- **Juttukortti:** käräjät, viite, asiasanat, henkilöt, paikat ja arvioitu kuvanumero digitoidussa niteessä. Nimeä tai paikkaa klikkaamalla se siirtyy hakukenttään, ja asiasanaa klikkaamalla se lisätään hakuehdoksi. Muut hakuehdot jäävät voimaan, eli haku rajautuu. *Samat käräjät* näyttää käräjien kaikki jutut sekä linkin käräjien toiseen osaan, jos sellainen on.
- **Linkit lähteeseen:** Digihakemisto-linkki avaa jutun arvioidun kuvan, ja Astia-linkki avaa käräjien alun tai lähimmän tunnetun kuvan. Käräjien alkukuva on tunnistettu 888 käräjälle 890:stä.
- **Lue juttu tekoälyllä:** valmis kehote, jonka voi liittää mihin tahansa tekoälyavustimeen, johon on kytketty Kansallisarkiston sisältöhaun MCP-palvelin. Ks. [alla](#lue-juttu-tekoälyllä).
- **Tulosten vienti:** *Kopioi tulokset* (taulukkona leikepöydälle) ja *Lataa CSV* (puolipisteellä eroteltu, UTF-8).
- Toimii ilman palvelinta: ohjelma ja aineisto ovat samassa HTML-tiedostossa, eikä hakuja lähetetä minnekään. Ainoa ulkoinen pyyntö on fonttien lataus Google Fonts -palvelusta; ilman verkkoa sivu käyttää selaimen omia fontteja.

## Käyttö

**Verkossa (GitHub Pages):** repositorion asetuksista *Settings → Pages → Build and deployment → Deploy from a branch*, haara `main` ja kansio `/ (root)`. Sivu avautuu osoitteessa `https://<käyttäjä>.github.io/<repositorio>/`.

**Omalla koneella:** lataa [`kakisalmen-tuomiokirjakortisto.html`](kakisalmen-tuomiokirjakortisto.html) ja avaa se selaimessa. Tiedostossa on ohjelma ja koko aineisto, eikä se tarvitse palvelinta eikä verkkoyhteyttä.

`index.html` ja `kakisalmen-tuomiokirjakortisto.html` ovat sama tiedosto kahdella nimellä. GitHub Pages näyttää `index.html`:n sivuston etusivuna, ja pitempi nimi on tarkoitettu ladattavaksi.

**Selainvaatimus:** sivu käyttää CSS:n `light-dark()`-funktiota, joten se vaatii vähintään Chromen tai Edgen 123, Firefoxin 120 tai Safarin 17.5.

## Lue juttu tekoälyllä

Juttukortin painike *Lue juttu tekoälyllä* muodostaa kehotteen, jossa ovat:

- kortin tiedot: viite, käräjät, jutun järjestysnumero, asiasanat, henkilöt ja paikat sekä edellisen ja seuraavan jutun aiheet,
- jutun sijainti: arkisto, nide, arvioitu sivu sekä tunnetun lähtösivun `page_id`. Lähtösivu on käräjien alku, jos juttu on arviolta enintään kolmen sivun päässä siitä, ja muuten arviota lähin tunnettu sivu,
- ohjeet Kansallisarkiston sisältöhaun MCP-työkaluille: `tuomiokirjat_get_page` (lähtösivulta siirrytään edelliseen tai seuraavaan sivuun) ja varahaku `tuomiokirjat_search` (nimet lähteen kirjoitusasussa),
- vastausohjeet: tiivistelmä, henkilöt rooleineen, päätös, alkuperäiset lainaukset suomennoksineen, epävarmuudet ja lähdesivu.

Kehote ei riipu mistään tietystä tekoälystä. Se toimii avustimessa, joka tukee MCP:tä ja johon sisältöhaun palvelin on kytketty. *Lue tulokset tekoälyllä* tekee saman enintään 15 näytetylle jutulle. Avustimen vastaukset perustuvat koneluettuun tekstiin, joten ne on syytä tarkistaa kuvasta.

## Rakenne

```
index.html                            ohjelma ja aineisto samassa tiedostossa (HTML, CSS, JavaScript ja data)
kakisalmen-tuomiokirjakortisto.html   sama tiedosto ladattavalla nimellä
data/calibration.json                 käräjien alkusivut ja sivutunnukset digitoiduissa niteissä
data/korjaukset.json                  käsin tehdyt korjaukset: virheelliset viitteet, asiasanat, lehtinumerot, päiväykset ja täydennetyt pitäjät sekä kenttätunnuksia sisältävien säätyläiskorttien tulkinnat ja väärän kentän korjaukset
source/*.csv                          Kansallisarkiston alkuperäiset kortistotiedostot (versio 4; säätyläiskortit versiosta 2)
data/sanasto.json                     arvojen ja ammattien sanasto: suomenkielinen hakumuoto ja sen kirjoitusasut kortistossa
scripts/build_data.py                 source + calibration + korjaukset + sanasto -> aineisto index.html:n sisään
scripts/check_calibration.py          sovituspisteiden tarkistus ja kuva-arvion tarkkuustesti
docs/menetelma.md                     aineiston käsittely, kuvanumeroiden sovitus ja sen tarkkuus
```

`index.html`:n alussa on ohjelma (noin 800 riviä) ja lopussa aineisto, jonka `scripts/build_data.py` kirjoittaa `script`-elementtiin `kdata`. Ohjelma lukee aineiston omasta tiedostostaan; erillisiä datatiedostoja se ei hae.

Kun muutat ohjelmaa tai lähdetietoja, aja (vain Pythonin vakiokirjasto, 3.8+):

```sh
python3 scripts/build_data.py
python3 scripts/check_calibration.py
```

`build_data.py` vaihtaa `index.html`:n aineiston, jättää ohjelmakoodin ennalleen ja kirjoittaa saman tiedoston nimelle `kakisalmen-tuomiokirjakortisto.html`.

## Aineisto ja lisenssit

- **Ohjelmakoodi** (`index.html`:n ja `kakisalmen-tuomiokirjakortisto.html`:n ohjelmaosa sekä `scripts/`): MIT-lisenssi, ks. [LICENSE](LICENSE).
- **Kortistoaineisto** (`source/`): Kansallisarkisto, *Käkisalmen läänin tuomiokirjakortisto 1600-luvulta*, lisenssi [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fi). Lähteet: [avoindata.fi](https://avoindata.suomi.fi/data/fi/dataset/tuokko_kakisalmi) ja [Zenodo](https://zenodo.org/records/7038077) (versio v4).
- **Johdettu data** (`data/` ja HTML-tiedostojen sisällä oleva aineisto): muokattu kortistoaineistosta, lisenssi CC BY 4.0. Muutokset on kuvattu tiedostossa [data/README.md](data/README.md). Kuvanumerot ja sivutunnukset on sovitettu Kansallisarkiston [tuomiokirjojen sisältöhaun](https://tuomiokirjat.kansallisarkisto.fi) ja [Digihakemiston](https://digihakemisto.net) käyttäjien kirjoittamien kuvausten avulla.

Digitoidut tuomiokirjat ovat Kansallisarkiston [Astiassa](https://astia.narc.fi). Linkit vievät sinne ja Digihakemistoon. Kuvia ei ole tässä repositoriossa.

## Aineiston tekotapa, aukot ja puutteet

Käkisalmen läänin kortistoa ei ole kirjoitettu käsin korteille kuten muiden alueiden tuomiokirjakortistoja, vaan tiedot on tallennettu tietokoneella tietokantaan. Tekotapaa ei ole kuvattu aineiston julkaisun yhteydessä, joten tämä perustuu aineistosta tehtyihin havaintoihin. Sama seloste on ohjelman ohjeessa.

- **Kaksi työvaihetta.** Kirjaustapa vaihtuu 20.12. ja 22.12.1681 pidettyjen käräjien välissä. Ensimmäisessä vaiheessa (1636–1681) säätyläiset on kirjattu nimeltä, mutta paikannimikortteja ei ole. Toisessa vaiheessa (1682–1700) on paikannimikortit, mutta säätyläiset näkyvät vain asiasanoina (esim. NIMISMIES, KRUUNUNVOUTI). Säätyläisen nimellä ei siis löydy juuri mitään 21.12.1681 jälkeen, vaikka sen jälkeiseltä ajalta on yli puolet jutuista (11 711 / 21 995). Asiasanastokin vaihtuu osin: ARRENDAATTORI ensimmäisessä ja VERONVUOKRAAJA toisessa vaiheessa.
- **Kenttien enimmäispituus.** Henkilön ammatti, kotipaikka tai muu selitys katkeaa 30 merkkiin noin 350 talonpojalla ja 70 säätyläisellä, samoin paikan kuvaus 23 paikannimikortissa. Käräjien pitäjille on tilaa 18–22 merkkiä, joten 162 käräjällä (lähes kaikki 1684–1700) kolmas pitäjä katkeaa. Ohjelma täydentää katkenneen nimen; 13 käräjällä se on täydennetty niteen otsikosta ja merkitty näkyviin. Katkennutta tekstin loppua ei ole missään julkaistussa tiedostossa.
- **Kenttätunnukset.** Tallennuksessa on käytetty kenttätunnuksia (`A*`, `B*`, `E*`, `SL*` ym.), ja joissakin riveissä tunnus on jäänyt tekstin sekaan. Asiasanoista ja säätyläisistä ne on purettu; talonpoikien nimissä niitä on yhä 45 ja paikoissa 4.
- **Vuodet ilman kortteja.** Kortistossa ei ole juttuja vuosilta 1637, 1644–1656, 1658–1659, 1664 ja 1676–1677. Nämä aukot ovat jo itse tuomiokirjoissa, eivätkä ne johdu kortiston tallennustavasta: vuosilta 1644–1656 ei ole säilynyt yhtään renovoitua tuomiokirjaa, eikä säilyneistä niteistä löydy vuosien 1658–1659, 1664 ja 1676–1677 käräjiä. Vuosien 1656–1659 aukko osuu ruptuurisotaan (1656–1658). Arkistossa on myös nide 1625–1639, jota ei ole kortitettu.

## Rajoitukset

- Sama nimi ei tarkoita samaa henkilöä. Henkilöiden yhdistäminen jää tutkijalle.
- Kotipaikka puuttuu noin puolelta henkilömaininnoista. Arvo tai ammatti on erotettu kotipaikasta tekstin rakenteen perusteella (ks. [data/README.md](data/README.md), kohta 18). Kortistossa tieto oli 67 rivillä väärässä kentässä (kotipaikka ammatin paikalla tai päinvastoin); ne on siirretty oikeaan kenttään (kohta 19).
- Sanaston suomennokset (`data/sanasto.json`) ovat tulkintoja 1600-luvun ruotsin virka- ja ammattinimikkeistä, eikä niitä ole tarkistettu lähteistä. Epävarmimpia ovat läänitysten virkamiehet (amtmanni, hopmanni, tilanhoitaja). Vapaat kuvaukset (1,5 % maininnoista) löytyvät vain tekstihaulla.
- Kortiston paikkakuntakentät on lähdetiedostoissa katkaistu, ja `hakusanat.csv`:ssä myös aika (27 merkkiin). Pitäjät on päätelty yhdistämällä kaikkien tiedostojen tiedot, ja päiväyksestä näytetään pisin muoto. Kolmellatoista käräjällä viimeinen pitäjä oli katkennut kokonaan pois: se on täydennetty niteen otsikosta (yhdessä tapauksessa päätelty), ja ohjelma näyttää lisäyksen merkittynä.
- Käräjät on muodostettu niteen lehtijärjestyksestä A-merkintöjen mukaan, koska kortiston päiväys ei aina erota peräkkäisiä käräjiä (ks. [menetelmäkuvaus](docs/menetelma.md#käräjien-muodostus)). Viiden käräjän päiväys on korjattu niteen otsikosta sekä kuuden kortin lehtinumero ja viiden jutun virheellinen viite käsin. Lisäksi 23 jutun asiasanakentässä olleet muiden kenttien tiedot (yhteen liimautuneet asiasanat, henkilöt ja paikat) on siirretty oikeisiin kenttiin. Korjaukset perusteluineen ovat tiedostossa `data/korjaukset.json`.
- Arvioitu kuvanumero osuu yleensä oikeaan tai viereiseen kuvaan, mutta voi heittää muutaman kuvan (ks. [menetelmäkuvaus](docs/menetelma.md#tarkkuus)). Digihakemiston kuvauksista johdetut 22 käräjien alkua on merkitty sovelluksessa merkillä ≈.
- Asiasanatiedoston 373 otsikkoriviä (asiasana ilman juttua) jätettiin pois. Säätyläiskortit luetaan aineiston versiosta 2, jossa kortin kentät ovat erillään ja kaikki kortit ehjiä; uusimmassa versiossa 123 säätyläisriviä on rikkoutunut (ks. [source/README.md](source/README.md)).

## Tekijä ja versio

Jari Aro (jari.t.aro at gmail.com). Versio 1.0.

## Kiitokset

Digihakemiston kuvausten kirjoittajille.
