# Baltiškų motyvų kolekcija: 11 produktų 3D spausdinimui

Visi modeliai sukurti nuo nulio (kodas `src/`), be svetimų STL. Telpa į 180 × 180 × 180 mm stalą, atramų nereikia.

![Kolekcija](renders/kolekcija.jpg)

## Kas uždirba daugiausia per spausdintuvo valandą

| Nr. | Produktas | Gijos | Laikas | Kaina (hipotezė) | Savikaina | Lieka | Lieka per spausdinimo val. |
|---|---|---|---|---|---|---|---|
| 02 | Žaltys – vaza (spiral) | 45 g | 1.7 h | 28 € | 2.5 € | 22 € | **13.1 €** |
| 11 | Žirgeliai – namo numeris | 60 g | 3.0 h | 39 € | 2.9 € | 31 € | **10.5 €** |
| 10 | Žalčių raktinė | 21 g | 1.4 h | 18 € | 2.0 € | 14 € | **10.2 €** |
| 06 | Vėtrungė | 53 g | 2.8 h | 25 € | 2.7 € | 19 € | **7.0 €** |
| 07 | Sodas – 3 žaisliukai | 27 g | 1.8 h | 15 € | 2.1 € | 11 € | **6.2 €** |
| 08 | Eglė – papuošalų medis | 78 g | 4.7 h | 28 € | 3.3 € | 21 € | **4.6 €** |
| 04 | Kopos – padėklas | 70 g | 4.0 h | 22 € | 3.2 € | 16 € | **4.1 €** |
| 01 | Saulė – LED žibintas | 71 g | 4.8 h | 22 € | 3.2 € | 16 € | **3.4 €** |
| 09 | Skrynelė su dangteliu | 109 g | 5.8 h | 25 € | 4.1 € | 18 € | **3.1 €** |
| 05 | Raštai – 6 padėkliukai + dėklas | 150 g | 8.1 h | 29 € | 5.0 € | 21 € | **2.5 €** |
| 03 | Rasa – savilaistis vazonas | 216 g | 9.6 h | 32 € | 6.5 € | 22 € | **2.3 €** |

- **Faktas (sliceris):** gramai ir laikas iš „PrusaSlicer 2.7.2“, 0,4 mm antgalis, 0,2 mm sluoksnis, sienelės iki 120 mm/s. Tavo spausdintuve laikas skirsis.
- Raktinei (10) lentelėje skaičiuotas 15 % užpildas; su rekomenduojamu 40 % gijos ir laiko reikės šiek tiek daugiau.
- **Prielaidos:** gija 20 €/kg + 10 % brokui, elektra 0,25 €/kWh, pakuotė 1,5 €, 12 % platformos mokesčiams. Be siuntimo, mokesčių valstybei ir tavo darbo laiko.
- **Hipotezė:** pardavimo kainos. Jų dar niekas nepatvirtino, tikrins pirkėjai.

## Spausdinimas

| Nr. | Failai | Medžiaga | Pastabos |
|---|---|---|---|
| 01 | `01_saule_lantern` | PLA, šviesi | 2 perimetrai. **Tik LED žvakutė** (iki Ø 40 mm), ne tikra ugnis. Pirmą spausdink lėčiau: daug mažų langelių |
| 02 | `02_zaltys_vase_SPIRAL` | PLA, matinė ar šilkinė | „Spiral vase“ režimas, 0,8 mm linijos plotis, 4 apatiniai sluoksniai. Sausoms gėlėms. `02_zaltys_vase` yra storesnė įprasto režimo versija (118 g, apie 10 h) |
| 03 | `03_rasa_planter_outer`, `_inner` | PETG | 3 perimetrai. Vidinis vazonas įsideda iš viršaus, vanduo pilamas pro apvalią angą. Prieš parduodamas palik su vandeniu 24 h ant popieriaus |
| 04 | `04_kopos_tray` | PLA (smėlio, marmuro) | 15 % užpildas. Raktams ir smulkmenoms, ne maistui |
| 05 | 6 × `05_coaster_*`, `05_coaster_holder` | PLA; karštiems puodeliams PETG | Spalvą keisk ties 3,0 mm: gausis dviejų spalvų raštas be AMS |
| 06 | `06_vetrunge_vane`, `06_vetrunge_base` | PLA | Kotas įsistato į pagrindo griovelį. Jei laisva, lašas klijų |
| 07 | `07_sodas_a`, `_b`, `_c` | PLA | Kiekviename faile dvi plokščios pusės, susikiša kryžmai. Siunčiama plokščiame voke |
| 08 | `08_egle_tree_a`, `_b`, `08_egle_base` | PLA | Pusės susikiša, tada į pagrindą. Skylutės auskarams Ø 2,5 mm |
| 09 | `09_skrynele_box`, `09_skrynele_lid` | PLA | Dangtelis spausdinamas raštu žemyn (failas jau taip padėtas) |
| 10 | `10_zalciu_raktine` | PETG | 4 perimetrai, 40 % užpildas. Du Ø 4 mm varžtai. Raktams; apkrovos bandymo neatlikau |
| 11 | `11_zirgeliai_number_27` | PETG ar ASA (laukui) | Spalvą keisk ties 4,0 mm. Du Ø 4 mm varžtai |

Kitas namo numeris: `python src/flat_parts.py house 12A`

Jei jungtys per ankštos ar per laisvos: 06, 07 ir 08 grioveliai turi 0,3 mm tarpą, 09 dangtelis – 0,3 mm spinduliui. Pirmą spausdink `07_sodas_b` (35 min.): jis parodys, ar tavo spausdintuvui tarpas tinka.

## Patikrinta ir nepatikrinta

- Patikrinta programiškai: visi failai uždari (watertight), telpa į stalą, supjaustomi sliceriu, sudėtos detalės nepersidengia (`src/check.py`, `src/fit.py`).
- Sliceris įspėja dėl dviejų failų: 01 (plonos detalės) ir 09 dangtelio (ilgi tilteliai virš 1,5 mm griovelių). Juos spausdink lėčiau ir apžiūrėk pirmus.
- 03 vandens talpa iki dagčio angų viršaus – apie 150 ml.
- **Nepatikrinta: fizinis spaudinys.** Prieš parduodamas kiekvieną modelį išspausdink bent kartą.
- `renders/` yra vizualizacijos. Skelbimui naudok tikro spaudinio nuotraukas.

## Prieš parduodamas

- „Etsy“ reikalauja, kad spaudiniai būtų pagal paties pardavėjo originalų dizainą. Aprašyme nurodyk, kad kuriant naudotas AI. Dabartines taisykles pasitikrink: https://etsy.com/legal/creativity
- ES galioja Bendrosios gaminių saugos reglamentas (GPSR): reikia gamintojo kontaktų ir perspėjimų. Žaislų čia tyčia nėra, nes jiems reikia CE.
- Lietuvoje pardavinėjimui reikia veiklos formos (pvz., verslo liudijimo ar individualios veiklos). Pasitikrink VMI.

## Perdarymas

`pip install numpy scipy trimesh manifold3d shapely matplotlib networkx mapbox-earcut bpy`, tada `python src/round_parts.py`, `python src/flat_parts.py`, `python src/check.py` (reikia `prusa-slicer`), `python src/render.py 01 … 11`. Namo numerio šriftas – Montserrat iš `unwritten-tribes/assets`.
