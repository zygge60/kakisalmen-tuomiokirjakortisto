# Lähdeaineisto

Kansallisarkisto: **Käkisalmen läänin tuomiokirjakortisto 1600-luvulta** (Tuomiokirjakortisto, Tuokko).

- Lisenssi: [Creative Commons Nimeä 4.0 Kansainvälinen (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.fi)
- Julkaisija: Kansallisarkisto
- Lataus: [avoindata.fi](https://avoindata.suomi.fi/data/fi/dataset/tuokko_kakisalmi), [Zenodo, versio 4](https://zenodo.org/records/7038077) ja [Zenodo, versio 2](https://zenodo.org/records/7022629)
- Kortiston kuvaus: [Arkistojen Portti – Tuomiokirjakortisto (Tuokko)](https://portti.kansallisarkisto.fi/fi/aineisto-oppaat/tuomiokirjakortisto-(tuokko))

Tiedostot ovat tässä muuttamattomina, alkuperäisessä merkistössä (ISO-8859-1):

| Tiedosto | Sisältö | md5 |
|---|---|---|
| `hakusanat.csv` | asiasanat: paikkakunta, aika, viite, hakusana | `84dc1cae787ab0052612b11a3b0b015f` |
| `ttsl.csv` | talonpoikien sukunimet: sukunimi, etunimi, kotipaikka, käräjäkunta, aika, viite | `0cdf1647d27703efc4595cc88485de7b` |
| `tth_versio2.csv` | säätyläiskortit aineiston versiosta 2 (siellä nimellä `tth.csv`): nimi, arvo ja kotipaikka, käräjäkunta, aika ja viite korttimuodossa | `2623002240a6c0f31ad320f70a8dd477` |
| `tth.csv` | säätyläiset versiossa 4: nimi, arvo ja kotipaikka yhtenä tekstinä, käräjäkunta, aika, viite. Ohjelma ei lue tätä tiedostoa; se on mukana, jotta versio 4 on kokonainen. | `537f9eca8b04cfe09097239f8b4d7def` |
| `ttp.csv` | paikannimet: nimi, tyyppi, käräjäpaikka, aika, tunnus | `ce0d70ec53d1b461502e97ed7565eab0` |

Zenodossa aineistosta on useita versioita. `hakusanat.csv`, `ttsl.csv`, `ttp.csv` ja `tth.csv` ovat versiosta 4 (tietue 7038077) ja `tth_versio2.csv` versiosta 2 (tietue 7022629). Versiossa 2 henkilötiedostot ovat korttimuodossa: jokainen kortti on yksi lainausmerkeissä oleva solu, jonka kentät on erotettu tyhjällä rivillä. Säätyläiskortissa on nimi (yksi kenttä tai sukunimi ja etunimi erikseen), kuvaus (arvo ja kotipaikka), käräjäkunta tähden jälkeen sekä aika ja viite. Versiossa 4 samat tiedot ovat tavallisina sarakkeina, mutta säätyläisen nimi, arvo ja kotipaikka on yhdistetty yhdeksi pilkuilla erotetuksi tekstiksi ja 123 riviä on rikkoutunut. Siksi ohjelma lukee säätyläiset versiosta 2. Talonpoikien tiedot ovat molemmissa versioissa samat (40 566 korttia), ja ne luetaan versiosta 4.

Kuvauksessa (talonpojilla sarake `kotipaikka`) on arvo tai ammatti ja kotipaikka yhtenä tekstinä. Jos molemmat on täytetty, niiden välissä on pilkku ja välilyönti (`luutnantti, Lieksa`). Jos vain toinen on täytetty, tilalla on pelkkä välilyönti: kotipaikka alkaa välilyönnillä (` Sordawala`) ja arvo päättyy välilyöntiin (`renki `). Tämän perusteella ohjelma erottaa arvon ja kotipaikan (ks. `data/README.md`, kohta 18).

Viite on muotoa `gg1/785v/4`: signum gg (Käkisalmen tuomiokunta, ks. Arkistojen Portin opas), nide 1, lehti 785 verso, juttu 4. Aineiston kuvaus ei selitä lehtimerkintää eikä kirjaimia A ja B. Ne on tulkittu seuraavasti:

- `v` tarkoittaa lehden kääntöpuolta (verso), kuten vanhoissa asiakirjoissa yleensä.
- A ja B eivät ole juttuja vaan käräjien alkuosa. A-merkintöjen asiasanat koskevat käräjäpaikkaa ja läsnä olleita virkamiehiä (esim. KÄRÄJÄPAIKKA, KRUUNUNVOUTI), B-merkintöjen lautakuntaa (esim. LAUTAKUNNAN VAJAALUKUISUUS, LAUTAMIEHEN VIRKAVALA).

Tiedostojen ajallinen kattavuus: säätyläiskortit (`tth_versio2.csv` ja `tth.csv`) kattavat vain ajan 10.2.1636–20.12.1681 ja `ttp.csv` (paikannimet) vain ajan 22.12.1681–10.12.1700. `hakusanat.csv` ja `ttsl.csv` kattavat koko ajan 1636–1700. Raja on sama molemmissa tiedostoissa, ja samassa kohdassa vaihtuu myös käräjäpaikan merkintätapa (`K/…` → `Käkisalmi/…`): kortitus on tehty kahdessa vaiheessa.

Tunnetut virheet, jotka `scripts/build_data.py` käsittelee:

- `hakusanat.csv`: 373 otsikkoriviä, joissa viitteen paikalla on hakusana (useimmissa sama hakusana kaikissa kentissä). Niissä ei ole juttua, ja ne jätetään pois. Lisäksi 6 rivillä viitteestä puuttuu jutun numero (esim. `ggII/85/`); ne luetaan lehteä koskevina kortteina.
- `tth.csv` (versio 4): 123 riviä, joissa kentät ovat siirtyneet eikä viitettä ole. Rivit ovat rikkoutuneet aineiston muunnoksessa: rikki ovat kortit, joiden käräjäkunnassa on pilkku (usean pitäjän käräjät, 71 riviä) tai joiden tekstissä on kenttätunnus (52 riviä). Versiossa 2 samat kortit ovat ehjiä, ja ohjelma lukee säätyläiset siitä.
- `tth_versio2.csv`: 52 kortin (47 eri korttia) tekstissä on alkuperäisen tietokannan kenttätunnus (`B*` arvo, `E*` etunimi, `I*` isännimi, `C*` kotipaikka, `A*` asiasana, `SL*` sukunimi), esim. `Taube  B*öfwerste`. Näiden korttien tulkinta on tiedostossa `data/korjaukset.json` (osa `saatylaiskortit`). Kuudessa kortissa viitteestä puuttuu jutun numero; ne luetaan lehteä koskevina kortteina.
- Arvon ja kotipaikan kentät: 67 rivillä tieto on väärässä kentässä, esimerkiksi kylän nimi ammatin paikalla (*Räisälä*, *Impilahti*) tai arvo kotipaikan paikalla (*arrendator*, *capitein*). Ohjelma siirtää ne oikeaan kenttään tiedoston `data/korjaukset.json` mukaan (osa `kentat`). Arvokenttä on enintään 30 merkkiä, ja pidempi teksti on katkennut; katkennutta loppua ei ole aineistossa.
- `ttp.csv`: rivit ovat lainausmerkeissä, ja sisäiset lainausmerkit on tuplattu.
- `ttsl.csv` (16 riviä): lainausmerkki on suojattu kenoviivalla (`\"`). Pythonin csv-lukija ei tunne merkintää, joten skripti muuttaa sen ensin muotoon `""`. Näistä 15 rivillä ja kymmenessä säätyläiskortissa viite on `gg1/1182v/"`: juttunumeron paikalla on lainausmerkki. Se on ilmeisesti numeron 2 lyöntivirhe, sillä saman lehden muut merkinnät ovat A ja 1 ja seuraava juttu on 3.
- Paikkakunta- ja käräjäkuntakentät on katkaistu noin 22–28 merkkiin ja `hakusanat.csv`:n aika 27 merkkiin. Ajan täysi muoto on muissa tiedostoissa, ja ohjelma käyttää sitä. Kolmellatoista käräjällä pitäjäluettelon viimeinen nimi on katkennut pois kaikista tiedostoista; ne on täydennetty niteen otsikoista (`data/korjaukset.json`, osa `pitajat`).
- Kuudessa viitteessä (viisi juttua) on ylimääräistä tekstiä tai merkkejä: `gg1/1072v/3HE*Simon  I*Matt` ja säätyläiskortissa `gg1/1072v/3HE*Simon  I*Matthia` (juttu 3), `gg1/1182v/"` (juttu 2), `gg1/899/v/35` (lehti 899v, juttu 35), `gg2/860//18` ja `gg8/86/B*`. Korjatut viitteet perusteluineen ovat tiedostossa `data/korjaukset.json`, ja ohjelma näyttää korjatun viitteen.
- Kuuden kortin lehtinumerossa on kirjoitusvirhe (esim. `gg2/9433/17`, oikea lehti 943). Korjaukset ovat tiedostossa `data/korjaukset.json`.
- `hakusanat.csv`: 23 rivillä (22 eri merkintää) hakusanakentässä on muiden kenttien tekstiä kenttätunnuksineen: kaksi asiasanaa yhdessä (`EHTOOLLINENA*KATTILA`), henkilö (`SL*Mauroinen E*Thomas`) tai paikka (`P*Alakumo by`). Tunnukset näyttävät olevan `A*` asiasana, `SL*` sukunimi, `E*` etunimi, `I*` isännimi ja `P*` paikka. Rivit on purettu tiedoston `data/korjaukset.json` mukaan.
- `hakusanat.csv`: 24 asiasanaa on kirjoitettu myös pienillä kirjaimilla tai sekakoolla (esim. `KASKi`, `perinnönjako`). Ohjelma yhdistää ne yleisimpään muotoon.
- Samoja rivejä on useita kertoja (sama viite ja sama sisältö): `hakusanat.csv`:ssä 1 079, `ttsl.csv`:ssä 344 ja `tth_versio2.csv`:ssä 353 toistoa. Ohjelma näyttää kunkin tiedon jutussa kerran.
- Päiväys on joissakin käräjissä kopioitunut edellisiltä käräjiltä. Viidelle käräjälle oikea päiväys on luettu niteen otsikosta (`data/korjaukset.json`). Yhdessä tapauksessa (`gg2`, lehdet 595–598v, jutut 5–19) korteissa on edellisten käräjien päiväys ja paikka; ohjelma sijoittaa jutut lehden mukaan.
