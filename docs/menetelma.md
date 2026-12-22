# Menetelmä

Tässä kuvataan, miten kortiston viitteet on yhdistetty digitoitujen tuomiokirjojen kuviin ja kuinka tarkkoja yhdistelmät ovat.

## Niteet

Kortiston signum `gg` tarkoittaa Käkisalmen tuomiokuntaa. Kortiston niteet vastaavat Kansallisarkiston arkiston *Käkisalmen läänin tuomiokunnan renovoidut tuomiokirjat* sarjan *Varsinaisten asioiden pöytäkirjat* niteitä:

| Kortisto | Nide | Astian aineistoId |
|---|---|---|
| ggII | 1636–1643 | 633328709 |
| gg1 | 1657–1674 | 633392762 |
| gg2 | 1675–1683 | 633553193 |
| gg3 … gg19 | vuosiniteet 1684 … 1700 | ks. `data/calibration.json` |

## Lehti ja kuva

Kortisto viittaa niteen lehteen (esim. `785v`). Merkintä on tulkittu lehdeksi 785 verso, koska v on vanhojen asiakirjojen tavallinen merkintä lehden kääntöpuolelle. Kortiston aineistokuvaus ei selitä merkintää. Digitoidussa niteessä yksi kuva on aukeama: lehden verso ja seuraavan lehden recto. Kuvanumero on siis likimain lehtinumero plus vakio, mutta vakio vaihtelee niteittäin ja niteen sisällä (esimerkiksi välilehtien, liitteiden ja tyhjien sivujen vuoksi). Siksi kuvanumero arvioidaan sovituspisteiden avulla.

**Sovituspiste** on käräjien alku: lehti, jolta käräjät kortiston mukaan alkavat (A-merkinnän lehti), ja se kuva, jolla käräjien otsikko on (esim. niteen 1657–1674 kuvalla 802 sisältöhaun koneluettuna tekstinä: *"Anno 1667 den 2 och 3 Septemb: Håffz Ordinarie Härrdz Sommar och Höst Tingh, medh Allmågen aff Räissälä Sochn …"*). Jutun kuvanumero arvioidaan lineaarisella interpoloinnilla saman niteen lähimmistä sovituspisteistä.

Kansallisarkiston tuomiokirjojen sisältöhaun sivunumerot, Astian kuvanumerot ja Digihakemiston kuvanumerot ovat samat.

## Sovituspisteiden haku

1. **Sisältöhaku, tarkka päiväys** (488 käräjää). Haettiin käräjien otsikkosivuja hakusanoilla *Anno*, *höltz/hölts/hållet*, *närwarande* ja *allmogen … ting* sekä kuukauden ja päivän yhdistelmillä (esim. `9 maij|maj|maji|may|maii|majus`). Otsikosta jäsennettiin vuosi, kuukausi ja ensimmäinen päivä. Piste hyväksyttiin, kun päiväys täsmäsi saman niteen istuntoon kortistossa.
2. **Sisältöhaku, sovitettu** (308 käräjää). Kun päiväys ei täsmännyt sellaisenaan (koneluvun virheet, puuttuva *Anno*), otsikkosivu tunnistettiin pisteytyksellä. Vaatimuksena oli, että kuukausi täsmää ja sivu on enintään 8 kuvan päässä arviosta. Pisteitä saivat päivän numero kuukauden nimen edellä, pitäjän nimi, sanat *ting* ja *allmogen*, otsikkoverbi tai *Anno*. Etäisyys arviosta vähensi pisteitä. Sovitus ajettiin neljä kertaa peräkkäin, ja kunkin kierroksen uudet pisteet tarkensivat seuraavan kierroksen arvioita.
3. **Digihakemiston kuvaukset** (22 käräjää). Digihakemiston käyttäjät ovat kirjoittaneet niteiden kuviin kuvauksia, esim. *1674-RÄISÄLÄ* tai *Anno 1641 den 19 Augusti Kitee Liperi Pielisjärvi*. Kuvauksista jäsennettiin vuosi, päiväys ja pitäjät, ja niitä käytettiin vain niille käräjille, joille sisältöhaku ei antanut alkua.

4. **Sivun lukeminen** (70 käräjää). Sisältöhausta luettiin 21.12.2026 yhteensä 104 sivua: tarkistussääntöjen merkitsemät pisteet ja käräjät, joilla ei ollut alkukuvaa. Kuva määritettiin sivulta luetusta käräjien otsikosta. Koneluetussa tekstissä näkyy usein myös lehtinumero (esim. *224. A:o 1688 den 5. 6. 7. 8. Novembris*), jolla kuvan ja lehden vastaavuuden voi varmistaa suoraan. Lukemalla korjattiin 23 aiempaa pistettä (suurin virhe 18 kuvaa niteessä 1688), poistettiin kolme ja lisättiin 47 käräjien alkua. Luetut pisteet on merkitty kentällä `tarkistettu`.

Vaiheiden 1–3 pisteet tuottanut hakukoodi ei ole tässä repositoriossa. Pisteitä ei siksi voi tuottaa uudelleen lähtötilanteesta, eikä kohdan Tarkkuus kahta ensimmäistä lukua (487/492 ja 308/316) voi laskea uudelleen. Pisteiden keskinäisen johdonmukaisuuden ja interpoloinnin tarkkuuden voi tarkistaa skriptillä `scripts/check_calibration.py`.

Kaikissa vaiheissa pisteet suodatettiin järjestyksen mukaan: niteen sisällä kuvanumeron on kasvettava lehtinumeron mukana. Ristiriitaiset pisteet hylättiin. Alkuperäinen suodatus salli kuitenkin kahdelle pisteelle saman kuvan, ja sovitettu vaihe saattoi tarttua viereisten käräjien otsikkoon, kun kuukausi oli sama. `scripts/check_calibration.py` tarkistaa nyt, ettei kahdella vähintään 1,5 lehden päässä toisistaan olevalla pisteellä ole samaa kuvaa, ja varoittaa pisteistä, joiden kuvan ja lehden ero poikkeaa naapureista.

## Tarkkuus

- **Sovitettu menetelmä:** testattiin kaikilla 492 tarkan päiväyksen pisteellä yksi kerrallaan ikään kuin pistettä ei tunnettaisi (arvio laskettiin muista tarkoista pisteistä). Sama kuva (±1) löytyi 487 kertaa. Ero oli 2 kuvaa kerran, 3 kuvaa kerran ja 18 kuvaa kerran, ja kahdelle ei löytynyt ehdokasta.
- **Digihakemisto:** verrattuna sisältöhaun pisteisiin muotoa *vuosi-PITÄJÄ* olevat kuvaukset osuivat samaan kuvaan 308 kertaa 316:sta. Päiväyksen sisältävät kuvaukset olivat epätarkempia: 98 osui samaan kuvaan (±1), ja 58 poikkesi 2–10 kuvaa jompaankumpaan suuntaan. Siksi Digihakemistosta johdetut alut on merkitty sovelluksessa likimääräisiksi (≈).
- **Arvio jutun kuvasta:** sovituspisteitä on keskimäärin 7,3 kuvan välein. Interpoloinnin tarkkuus testataan jättämällä kukin sovituspiste vuorollaan pois ja arvioimalla sen kuva viereisistä pisteistä samalla pyöristyksellä kuin sovelluksessa (`scripts/check_calibration.py`, 849 pistettä). Arvio osuu oikeaan kuvaan 85 %:ssa, enintään yhden kuvan päähän 99 %:ssa ja enintään kahden kuvan päähän 99,6 %:ssa tapauksista. Suurin ero on 3 kuvaa. Jutun lähimmät sovituspisteet ovat tavallisesti lähempänä kuin tässä testissä.
- **Riippumaton koe:** 21.12.2026 luettiin 48 käräjien alkua, joilla ei ollut sovituspistettä. Viereisistä pisteistä laskettu arvio osui niistä 41:ssä samaan kuvaan ja 46:ssa enintään yhden kuvan päähän. Yksi arvio heitti 8 kuvaa, koska viereinen piste oli väärä (sittemmin korjattu).

## Kattavuus

Käräjiä on 890. Alkukuva tunnetaan 888:lle (488 + 308 + 22 + 70). Kahdet käräjät niteessä 1636–1643 ovat ilman alkukuvaa: ne alkavat samalta lehdeltä kuin toiset käräjät, eikä niiden omaa otsikkoa ole luettu.

`data/calibration.json` sisältää lisäksi 2 578 sivun `page_id`-tunnukset sisältöhakuun. Niitä käyttää *Lue juttu tekoälyllä* -toiminto. Kehotteen lähtösivu on käräjien alku, jos juttu on arviolta enintään kolmen sivun päässä siitä. Muuten lähtösivu on arviota lähin tunnettu sivu kumpaan tahansa suuntaan. Lähtösivulta arvioidulle sivulle on keskimäärin 1,3 ja enintään 10 sivun siirtymä.

## Käräjien muodostus

Kortiston aika-kenttä ei riitä käräjien erottamiseen: päiväys on joskus kopioitunut seuraavien käräjien kortteihin, ja sen kirjoitusasu vaihtelee. Siksi käräjät muodostetaan niteen lehtijärjestyksestä (`scripts/build_data.py`):

1. Niteen jutut käydään läpi lehtijärjestyksessä. Uudet käräjät alkavat A-merkinnästä. Jos A puuttuu, ne alkavat B-merkinnästä tai jutusta 1, kun numerointi alkaa alusta tai päiväys vaihtuu.
2. Juttu, jonka päiväys poikkeaa ympäröivistä käräjistä eikä jatka niiden numerointia, liitetään päiväyksensä mukaisiin käräjiin: viereisiin, jos ne ovat enintään 3 lehden päässä, tai **jatko-osana**, jos numerointi jatkuu yli 10 lehden päässä (niteissä 1675–1683, 1685, 1690 ja 1692; 14 käräjää, 39 juttua). Muuten lehti ratkaisee ja juttu jää ympäröiviin käräjiin.
3. Käräjien päiväys on A-merkinnän päiväys, ja jos A puuttuu, juttujen yleisin päiväys. Katkenneesta päiväyksestä käytetään pisintä muotoa. Pitäjät päätellään käräjien omista jutuista. Kolmellatoista käräjällä viimeinen pitäjä oli kortistossa katkennut pois; se on täydennetty niteen otsikosta (yhdessä tapauksessa päätelty) ja näytetään sovelluksessa merkittynä (`data/korjaukset.json`, osa `pitajat`).
4. Jos samalla päiväyksellä ja samoilla pitäjillä on kauempana niteessä toinen A-merkintä (esim. vuoden 1691 *Criminalia Majora*), osat näytetään samojen käräjien osina (7 käräjää).

Käsin tehdyt korjaukset ovat tiedostossa `data/korjaukset.json`: kuusi virheellistä viitettä (viisi juttua, esim. `gg1/1072v/3HE*Simon  I*Matt` → `gg1/1072v/3`), 22 asiasanakentän merkintää, joissa oli muiden kenttien tekstiä (esim. `EHTOOLLINENA*KATTILA`, `SL*Mauroinen E*Thomas`), kuuden kortin lehtinumero (kirjoitusvirhe, esim. `gg2/9433/17`, oikea lehti 943) ja viiden käräjän päiväys, joka on luettu niteen otsikosta. Samassa tiedostossa ovat 47 säätyläiskortin tulkinnat: korttien tekstissä on alkuperäisen tietokannan kenttätunnuksia (esim. `Taube  B*öfwerste`). Esimerkiksi lehdeltä 71v alkavien Pälkjärven käräjien otsikossa on 14.–15.9.1674, mutta kortistossa edellisten käräjien 10.–11.9.1674. Lehtikorjauksissa näytettävä viite on kortiston alkuperäinen. Virheellisestä viitteestä näytetään korjattu muoto: alkuperäisellä viitteellä juttu olisi kahtena (`gg1/1072v/3`), väärissä käräjissä (`gg2/860/18`) tai ilman juttunumeroa.

Rakennusskripti tulostaa tarkistettavat kohdat: kortit, joiden päiväys poikkeaa käräjistä, joihin ne lehtensä perusteella kuuluvat, ja käräjät, joilla ei ole A-merkintää.

## Arvo, ammatti ja kotipaikka

Säätyläiskortit luetaan aineiston versiosta 2 (`source/tth_versio2.csv`), jossa kortin kentät ovat erillään: nimi (yksi tai kaksi kenttää), kuvaus, käräjäkunta sekä aika ja viite. Talonpojat luetaan versiosta 4 (`source/ttsl.csv`); niiden kuvaus on sarakkeessa `kotipaikka`, ja se on sama molemmissa versioissa.

Kuvauksessa on arvo tai ammatti ja kotipaikka yhtenä tekstinä. Rakennusskripti (funktio `split_desc`) erottaa ne näin:

1. välilyönnillä alkava teksti on pelkkä kotipaikka,
2. välilyöntiin päättyvä teksti on pelkkä arvo tai ammatti, vaikka siinä olisi pilkkuja,
3. muu teksti on muotoa *arvo, kotipaikka*. Jako tehdään 30 merkin kohdalta, jos pilkku on heti sen jälkeen (arvokenttä on täynnä). Jos pilkkuja on useita, kotipaikaksi luetaan lopun isolla alkukirjaimella alkavat osat, ja muuten jako tehdään ensimmäisestä pilkusta.

Kohdat 1 ja 2 seuraavat siitä, miten kaksi kenttää on yhdistetty julkaistuun aineistoon, ja ne pätevät jokaiseen täytettyyn kenttään (noin 26 000 merkintää). Kohdan 3 monipilkkuiset tapaukset (54 merkintää) ovat tulkintaa. Kortistossa tieto on 67 rivillä kirjattu väärään kenttään: arvon kentässä on pelkkä paikannimi (36 riviä, esim. *Räisälä*) tai kotipaikan kentässä pelkkä arvo tai ammatti (31 riviä, esim. *arrendator*). Nämä tekstit on lueteltu tiedostossa `data/korjaukset.json` (osa `kentat`), ja skripti siirtää ne oikeaan kenttään.

### Sanasto ja haku

Arvojen ja ammattien kirjoitusasuja ei muuteta, mutta niille on annettu suomenkielinen hakumuoto tiedostossa `data/sanasto.json` (214 hakumuotoa, 98,5 % maininnoista). Rakennusskripti liittää kuhunkin kirjoitusasuun sen hakumuodot kirjainkoosta välittämättä.

Haku kentässä *Arvo tai ammatti* osuu merkintään, jos hakusana on osa

1. merkinnän hakumuotoa tai hakumuodon hakusanaa (esim. *kirkkoherran poika*: hakusanat *kirkkoherra* ja *poika*; *arrendaattori*: hakusana *veronvuokraaja*) tai
2. kortin alkuperäistä tekstiä.

Vertailu ei välitä kirjainkoosta, ja jokerimerkit käyvät. Löytyneet merkinnät ryhmitellään luetteloksi: ryhmänä on hakumuoto, johon haku osui; jos haku osui vain tekstiin, ryhmänä ovat merkinnän omat hakumuodot, ja jos niitä ei ole, kortin teksti. Luettelosta pois rajattu ryhmä jätetään tuloksista, ellei merkintä kuulu myös johonkin mukana olevaan ryhmään. Luettelon määrät ovat mainintoja jutuissa, jotka täyttävät haun muut ehdot.

## Nimien vertailuavain

Kirjoitusvariantit yhdistetään vertailuavaimella (`index.html`, funktiot `base`, `skey`, `gkey` ja `nkey`):

1. pienet kirjaimet, vain kirjaimet,
2. `w→v`, `ph→f`, `ffv/fv/ff→v`, muualla kuin sanan alussa `f→v` (*Olof, Oloff* → *olov*), `ck→k`, `q→k`, `x→ks`, `z→s`, `dh→d`, `th→t`, `gh→g`, `ij→i`, `å→o`, `ä→e`,
3. sukunimissä `ch→h`, etunimissä ja paikannimissä `ch→k`, `c→s` ennen e/i/y, muuten `c→k`,
4. kaksoiskirjaimet yhdeksi,
5. sukunimistä pääte pois: `-nen` tai `-n` (*-in*), ja vokaalin jälkeinen *i* (*Hämäläinen, Hämäläin, Hemelein* → *hemele*),
6. etunimistä ja säätyläisten nimistä (funktio `nkey`) vokaalin jälkeinen venyttävä `h` pois ennen kirjaimia l, r ja n (*Påhl, Pål* → *pol*; *Pehr, Per* → *per*). Sukunimiin ja paikannimiin sääntöä ei sovelleta, koska niissä h kuuluu nimeen (*Kuhnonen*, *Lahnavalkama*).

*Väljä* haku sallii lisäksi Levenshtein-etäisyyden 1 (avain 5–7 merkkiä) tai 2 (vähintään 8 merkkiä).

Paikannimihaku vertaa avaimen alkuosaa. Kun hakusanan avain on vähintään 6 merkkiä, se sallii myös oletustilassa etäisyyden 1 koko nimeen tai sen alkuosaan (väljässä haussa etäisyyden 2, kun avain on vähintään 9 merkkiä), koska paikannimien asu vaihtelee enemmän kuin vertailuavain tasoittaa (*Tiurula* ja *Tiurala*, *Sortavala* ja *Sordawala*). Tarkka haku vertaa kirjoitettua alkuosaa sellaisenaan.
