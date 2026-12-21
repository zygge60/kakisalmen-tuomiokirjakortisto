# Lähdeaineisto

Kansallisarkisto: **Käkisalmen läänin tuomiokirjakortisto 1600-luvulta** (Tuomiokirjakortisto, Tuokko).

- Lisenssi: [Creative Commons Nimeä 4.0 Kansainvälinen (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.fi)
- Julkaisija: Kansallisarkisto
- Lataus: [avoindata.fi](https://avoindata.suomi.fi/data/fi/dataset/tuokko_kakisalmi), [Zenodo](https://zenodo.org/records/7038077) (versio v4)
- Kortiston kuvaus: [Arkistojen Portti – Tuomiokirjakortisto (Tuokko)](https://portti.kansallisarkisto.fi/fi/aineisto-oppaat/tuomiokirjakortisto-(tuokko))

Tiedostot ovat tässä muuttamattomina, alkuperäisessä merkistössä (ISO-8859-1):

| Tiedosto | Sisältö | md5 |
|---|---|---|
| `hakusanat.csv` | asiasanat: paikkakunta, aika, viite, hakusana | `84dc1cae787ab0052612b11a3b0b015f` |
| `ttsl.csv` | talonpoikien sukunimet: sukunimi, etunimi, kotipaikka, käräjäkunta, aika, viite | `0cdf1647d27703efc4595cc88485de7b` |
| `tth.csv` | säätyläiset: nimi ja arvo, käräjäkunta, aika, viite | `537f9eca8b04cfe09097239f8b4d7def` |
| `ttp.csv` | paikannimet: nimi, tyyppi, käräjäpaikka, aika, tunnus | `ce0d70ec53d1b461502e97ed7565eab0` |

Zenodossa aineistosta on useita versioita. `ttsl.csv`:n md5-summa on sama kuin versiossa v4 (tietue 7038077). Versiossa v2 (tietue 7022629) `ttsl.csv` ja `tth.csv` ovat eri tiedostot.

Viite on muotoa `gg1/785v/4`: signum gg (Käkisalmen tuomiokunta, ks. Arkistojen Portin opas), nide 1, lehti 785 verso, juttu 4. Aineiston kuvaus ei selitä lehtimerkintää eikä kirjaimia A ja B. Ne on tulkittu seuraavasti:

- `v` tarkoittaa lehden kääntöpuolta (verso), kuten vanhoissa asiakirjoissa yleensä.
- A ja B eivät ole juttuja vaan käräjien alkuosa. A-merkintöjen asiasanat koskevat käräjäpaikkaa ja läsnä olleita virkamiehiä (esim. KÄRÄJÄPAIKKA, KRUUNUNVOUTI), B-merkintöjen lautakuntaa (esim. LAUTAKUNNAN VAJAALUKUISUUS, LAUTAMIEHEN VIRKAVALA).

Tunnetut virheet, jotka `scripts/build_data.py` käsittelee:

- `hakusanat.csv`: 379 riviä, joissa viite on virheellinen (useimmissa sama hakusana kaikissa kentissä).
- `tth.csv`: 129 riviä, joissa kentät ovat siirtyneet eikä viitettä ole.
- `ttp.csv`: rivit ovat lainausmerkeissä, ja sisäiset lainausmerkit on tuplattu.
- `ttsl.csv` (16 riviä) ja `tth.csv` (10 riviä): lainausmerkki on suojattu kenoviivalla (`\"`). Pythonin csv-lukija ei tunne merkintää, joten skripti muuttaa sen ensin muotoon `""`. Riveistä 25:ssä viite on `gg1/1182v/"`: juttunumeron paikalla on lainausmerkki. Se on ilmeisesti numeron 2 lyöntivirhe, sillä saman lehden muut merkinnät ovat A ja 1 ja seuraava juttu on 3.
- Paikkakunta- ja käräjäkuntakentät on katkaistu noin 22–28 merkkiin ja `hakusanat.csv`:n aika 27 merkkiin. Ajan täysi muoto on muissa tiedostoissa, ja ohjelma käyttää sitä.
- Kuudessa viitteessä (viisi juttua) on ylimääräistä tekstiä tai merkkejä: `gg1/1072v/3HE*Simon  I*Matt` ja `gg1/1072v/3HE` (juttu 3), `gg1/1182v/"` (juttu 2), `gg1/899/v/35` (lehti 899v, juttu 35), `gg2/860//18` ja `gg8/86/B*`. Korjatut viitteet perusteluineen ovat tiedostossa `data/korjaukset.json`, ja ohjelma näyttää korjatun viitteen.
- Kuuden kortin lehtinumerossa on kirjoitusvirhe (esim. `gg2/9433/17`, oikea lehti 943). Korjaukset ovat tiedostossa `data/korjaukset.json`.
- `hakusanat.csv`: 23 rivillä (22 eri merkintää) hakusanakentässä on muiden kenttien tekstiä kenttätunnuksineen: kaksi asiasanaa yhdessä (`EHTOOLLINENA*KATTILA`), henkilö (`SL*Mauroinen E*Thomas`) tai paikka (`P*Alakumo by`). Tunnukset näyttävät olevan `A*` asiasana, `SL*` sukunimi, `E*` etunimi, `I*` isännimi ja `P*` paikka. Rivit on purettu tiedoston `data/korjaukset.json` mukaan.
- `hakusanat.csv`: 24 asiasanaa on kirjoitettu myös pienillä kirjaimilla tai sekakoolla (esim. `KASKi`, `perinnönjako`). Ohjelma yhdistää ne yleisimpään muotoon.
- Samoja rivejä on useita kertoja (sama viite ja sama sisältö): `hakusanat.csv`:ssä 1 079, `ttsl.csv`:ssä 344 ja `tth.csv`:ssä 379 toistoa. Ohjelma näyttää kunkin tiedon jutussa kerran.
- Päiväys on joissakin käräjissä kopioitunut edellisiltä käräjiltä. Viidelle käräjälle oikea päiväys on luettu niteen otsikosta (`data/korjaukset.json`). Yhdessä tapauksessa (`gg2`, lehdet 595–598v, jutut 5–19) korteissa on edellisten käräjien päiväys ja paikka; ohjelma sijoittaa jutut lehden mukaan.
