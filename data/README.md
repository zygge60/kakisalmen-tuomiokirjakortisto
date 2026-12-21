# Johdettu data

Tämän kansion tiedostot ja ohjelman sisällä oleva aineisto (`index.html` ja `kakisalmen-tuomiokirjakortisto.html`) on johdettu Kansallisarkiston aineistosta *Käkisalmen läänin tuomiokirjakortisto 1600-luvulta* (CC BY 4.0, ks. `source/README.md`). Ne julkaistaan samalla lisenssillä: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fi).

Lähdemaininta: *Kansallisarkisto, Käkisalmen läänin tuomiokirjakortisto 1600-luvulta (CC BY 4.0); muokannut Jari Aro 2026.*

## Tiedostot

- `calibration.json`: käräjäistuntojen alkusivut digitoiduissa niteissä sekä tunnettujen sivujen `page_id`-tunnukset Kansallisarkiston tuomiokirjojen sisältöhaussa. Kunkin alkusivun lähde on merkitty:
  - `sisältöhaku`: käräjien otsikkoteksti löytyi sisältöhausta, ja sen päivämäärä täsmää kortistoon (488 käräjää)
  - `sisältöhaku-sovitettu`: otsikko tunnistettu kuukauden, päivän, pitäjän ja arvioidun sivun perusteella (308 käräjää)
  - `sisältöhaku-luettu`: kuva määritetty sivulta luetusta käräjien otsikosta 21.12.2026 (70 käräjää ja yksi väliotsikko)
  - `digihakemisto`: johdettu Digihakemiston käyttäjien kuvauksista, likimääräinen (22 käräjää)

  Kenttä `tarkistettu` kertoo päivän, jona piste on varmistettu lukemalla sivu sisältöhausta (105 pistettä). Piste liitetään käräjiin niteen ja alkulehden perusteella; kenttä `session` on kortiston päiväys ja vain tiedoksi.
- `korjaukset.json`: käsin tehdyt korjaukset kortiston tietoihin perusteluineen: kuusi virheellistä viitettä (viisi juttua), 22 asiasanakentän merkintää, joissa on muiden kenttien tekstiä (23 juttua), kuuden kortin lehtinumero ja viiden käräjän päiväys.

Ohjelman käyttämä aineisto (niteet, käräjät, jutut ja sanakirjat) ei ole tässä kansiossa. `scripts/build_data.py` rakentaa sen lähdetiedostoista ja näistä kahdesta tiedostosta ja kirjoittaa sen `index.html`:n loppuun.

## Muutokset alkuperäiseen

1. Merkistö muutettu ISO-8859-1:stä UTF-8:aan.
2. Neljä tiedostoa yhdistetty jutuiksi viitteen (`gg…/lehti/juttu`) perusteella. Viitteet on normalisoitu (välilyönnit, isot ja pienet kirjaimet, `V` → `v`).
3. Virheelliset rivit jätetty pois: 379 riviä `hakusanat.csv`:stä ja 129 riviä `tth.csv`:stä.
4. Jutut on ryhmitelty käräjiksi niteen lehtijärjestyksessä A-merkintöjen mukaan (ks. `docs/menetelma.md`). Käräjien päiväys on A-merkinnän päiväys; viidelle käräjälle se on korjattu niteen otsikosta (`korjaukset.json`).
5. Käräjäkunnan katkaistuista nimistä on päätelty pitäjät yhdistämällä käräjien omien juttujen tiedot kaikista tiedostoista. Monitulkintaiset lyhenteet on ratkaistu pitäjien yhteisesiintymien perusteella.
6. Kenttien ylimääräiset välilyönnit poistettu.
7. Lisätty käräjien alkusivut, arvioidut kuvanumerot ja sivutunnukset (`calibration.json`, ks. `docs/menetelma.md`).
8. Kuuden kortin lehtinumeron kirjoitusvirhe on korjattu juttujen järjestämistä ja kuvan arviointia varten (`korjaukset.json`). Näytettävä viite on kortiston alkuperäinen.
9. Kenoviivalla suojattu lainausmerkki (`\"`) on luettu lainausmerkkinä (26 riviä tiedostoissa `ttsl.csv` ja `tth.csv`, ks. `source/README.md`).
10. Kuusi virheellistä viitettä (viisi juttua, 52 riviä) on korjattu (`korjaukset.json`), esim. `gg1/1072v/3HE*Simon  I*Matt` → `gg1/1072v/3`. Näistä jutuista näytetään korjattu viite.
11. Saman jutun toistuvat rivit on yhdistetty: sama asiasana, henkilö tai paikka on jutussa vain kerran. Talonpoikien rivejä yhdistyi 344, joista 310 on niteen 1657–1674 lehdillä 1040–1049 ja 1170–1189.
12. Kirjainkoon takia kahtena olleet 24 asiasanaa on yhdistetty yleisimpään muotoon (esim. `KASKi` → `KASKI`, `perinnönjako` → `PERINNÖNJAKO`). Kysymysmerkkiin päättyvät asiasanat (esim. `VARKAUS ?`) ovat edelleen omia asiasanojaan.
13. Asiasanakentän 22 merkintää (23 juttua), joissa oli muiden kenttien tekstiä, on purettu (`korjaukset.json`). Yhteen liimautuneet asiasanat on erotettu (esim. `EHTOOLLINENA*KATTILA` → `EHTOOLLINEN` ja `KATTILA`), ja henkilöt (13) ja paikat (4) on siirretty jutun henkilö- ja paikkatietoihin (esim. `SL*Mauroinen E*Thomas` → talonpoika Mauroinen Thomas). Yksi huomautus (`maariidan katsastus`) on säilytetty omana asiasananaan. Asiasanoja on näiden jälkeen 2 196.

Nimien ja paikannimien kirjoitusasuja ei ole muutettu. Asiasanoihin on tehty vain kohtien 12 ja 13 muutokset.
