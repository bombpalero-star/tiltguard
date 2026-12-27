# 3D spausdinami biuro ir kavinės gaminiai

44 skirtingi modeliai: 22 „Juodeliai“ ir 22 „Nica“. Pavadinimai parašyti paprastu šriftu, oficialūs logotipai nenaudoti.

- `stl/`: 44 failai, po vieną gaminiui. Tinka spausdinti viena spalva.
- `stl-2-spalvos/`: tie patys gaminiai, padalyti į korpusą ir tekstą, kad AMS spausdintų dviem spalvomis. Repozitorijoje šio aplanko nėra, jį sukuria `python3 generuoti.py`.
- `katalogas-juodeliai.png`, `katalogas-nica.png`: vaizdai.
- `generuoti.py`: sukuria visus failus iš naujo. Kitai įmonei pakanka pakeisti `B = "..."` faile `juodeliai.py` arba `nica.py`. Ilgesnis pavadinimas gali netilpti, todėl peržiūrėk rezultatą.

## Dvi spalvos „Bambu Studio“

1. Įkelk abu gaminio failus (`__1-korpusas` ir `__2-tekstas`) vienu metu.
2. Į klausimą, ar įkelti kaip vieną objektą su keliomis dalimis, atsakyk „Yes“.
3. Objektų sąraše kiekvienai daliai priskirk giją.

## Nustatymai

PLA, 0,4 mm antgalis, 0,2 mm sluoksnis, 3 sienelės, 15 % gyroid užpildas, **be atramų**. Modeliai jau pasukti spausdinimui, jų nevartyk. N02 ir J19 verta įjungti „brim“.

Gramai ir valandos apskaičiuoti „PrusaSlicer“ vienai spalvai. Spausdinant dviem spalvomis, laiko ir gijos reikės daugiau.

## Slicerio perspėjimai

„PrusaSlicer“ sudėliojo visus 44 failus, bet aštuoniems parodė perspėjimą dėl iškyšų, tiltelių ar sukibimo: J01, J02, J07, J22, N02, N04, N12, N15. Jų pirmą sluoksnį ir pirmą kopiją stebėk atidžiau. Fiziškai dar nespausdintas nė vienas modelis.

## Juodeliai

| Kodas | Gaminys | Korpusas + tekstas | Matmenys, mm | g | val. |
|---|---|---|---|---|---|
| J01 | A4 dokumentų stovas | juoda + geltona | 84×241×200 | 263 | 9,5 |
| J02 | A4 rūšiuoklė, 4 skyriai | juoda + balta | 230×132×140 | 288 | 9,8 |
| J03 | Sieninė A4 kišenė | pilka + juoda | 236×35×200 | 331 | 8,0 |
| J04 | Rašiklių stovas „Rąstas“ | geltona + juoda | 94×95×96 | 189 | 8,2 |
| J05 | Stalo organizatorius | juoda + geltona | 200×111×92 | 292 | 10,2 |
| J06 | Vizitinių kortelių stovas | balta + juoda | 109×47×38 | 53 | 2,3 |
| J07 | Vizitinių dėžutė su dangteliu | juoda + geltona | 95×140×24 | 47 | 1,5 |
| J08 | Lipnių lapelių dėžutė 76×76 | geltona + juoda | 86×105×34 | 69 | 2,5 |
| J09 | Stalo lentelė „Administracija“ | juoda + balta | 210×51×58 | 113 | 5,2 |
| J10 | Telefono stovas | raudona + balta | 78×96×100 | 87 | 3,9 |
| J11 | Brėžinių ritinių stovas | pilka + geltona | 152×105×120 | 307 | 10,7 |
| J12 | Kabelių laikiklis, 5 vietos | juoda + geltona | 120×31×28 | 37 | 1,7 |
| J13 | Raktų pakabukas „Lenta“ | geltona + juoda | 78×24×4 | 5 | 0,2 |
| J14 | Sieninė raktinė, 5 kabliukai | juoda + geltona | 230×78×38 | 67 | 3,2 |
| J15 | Puodelio padėkliukas „Rievės“ | geltona + juoda | 98×98×5 | 24 | 0,9 |
| J16 | Sąvaržėlių dubenėlis | raudona + balta | 125×93×30 | 63 | 2,5 |
| J17 | Sukraunama dėžutė smulkmenoms | pilka + juoda | 110×151×72 | 131 | 3,8 |
| J18 | Dailidės pieštukų stovas | geltona + juoda | 122×66×75 | 201 | 9,4 |
| J19 | Ausinių laikiklis po stalu | juoda + balta | 59×82×34 | 26 | 1,2 |
| J20 | Lentynų etiketės, 3 vnt, | balta + juoda | 110×140×6 | 42 | 1,5 |
| J21 | Durų lentelė „Biuras“ | juoda + geltona | 190×90×5 | 49 | 2,2 |
| J22 | Mini padėklas 150×100 | geltona + juoda | 150×100×19 | 64 | 2,8 |

## Nica

| Kodas | Gaminys | Korpusas + tekstas | Matmenys, mm | g | val. |
|---|---|---|---|---|---|
| N01 | Meniu stovas A5/A4 | balta + mėlyna | 160×57×24 | 74 | 3,2 |
| N02 | Staliukų numeriai 1–6 | turkio + balta | 162×51×72 | 128 | 6,1 |
| N03 | QR kortelės stovas | balta + turkio | 110×62×128 | 74 | 3,0 |
| N04 | Servetėlių laikiklis | mėlyna + balta | 150×62×100 | 98 | 4,3 |
| N05 | Cukraus pakelių dėžutė | turkio + balta | 116×78×52 | 85 | 5,1 |
| N06 | Maišiklių / šiaudelių stovas | geltona + mėlyna | 78×79×96 | 101 | 6,0 |
| N07 | Sąskaitos padėklas | mėlyna + geltona | 210×120×14 | 90 | 3,1 |
| N08 | Arbatpinigių dėžutė su dangčiu | geltona + mėlyna | 199×95×98 | 165 | 9,6 |
| N09 | Puodelio padėkliukas „Banga“ | turkio + balta | 100×100×5 | 22 | 0,9 |
| N10 | Padėkliukų laikiklis | balta + turkio | 112×113×48 | 62 | 2,4 |
| N11 | Lentelė „Rezervuota“ | mėlyna + balta | 160×51×62 | 93 | 4,4 |
| N12 | Durų lentelė „Atidaryta / Uždaryta“ | turkio + balta | 190×84×5 | 46 | 1,9 |
| N13 | Wi-Fi lentelė | balta + mėlyna | 116×48×124 | 67 | 2,8 |
| N14 | Užsakymų lapelių laikiklis | raudona + balta | 216×62×42 | 144 | 6,1 |
| N15 | Sąskaitų rūšiuoklė, A5 | turkio + balta | 180×100×132 | 158 | 6,7 |
| N16 | Rašiklių stovas „Banga“ | violetinė + balta | 83×84×100 | 103 | 3,2 |
| N17 | Lojalumo kortelių stovas | geltona + mėlyna | 102×65×46 | 77 | 3,3 |
| N18 | Raktų pakabukas „Puodelis“ | mėlyna + balta | 53×36×4 | 4 | 0,2 |
| N19 | Planšetės stovas užsakymams | balta + mėlyna | 170×129×131 | 213 | 9,9 |
| N20 | Stalo dėtuvė su rankena | turkio + balta | 190×118×132 | 211 | 8,6 |
| N21 | Vazelė sausoms gėlėms | violetinė + balta | 85×85×120 | 102 | 2,8 |
| N22 | Erdvinis stalo ženklas | turkio + geltona | 190×58×50 | 82 | 3,5 |

## Ribojimai

- PLA minkštėja maždaug nuo 55 °C. Padėkliukus karštiems puodeliams (J15, N09) geriau spausdinti iš PETG.
- Gaminiai neskirti tiesiogiai liesti maistą. Cukrus ir maišikliai turi būti supakuoti.
- N21 nėra sandari vandeniui.
- J03, J14 ir J19 tvirtinami 4 mm varžtais. J14 skirta tik raktams.

Šriftai: Alfa Slab One ir Josefin Sans (SIL OFL licencija, `sriftai/`).
