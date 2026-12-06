# Program de teste creative – Novensa 2027

7 decembrie 2026 · Bianca · [versiunea editabilă (Claude Docs)](https://claude.ai/artifact/S5Z5ySsHtkHPXN1n96mDLY)

## De ce un program

Fiecare produs primește creative noi la un ritm fix, nu doar când campaniile au căzut deja. În decembrie 2026, șase produse (Ceai Hepato, Colon, Prostată, Cardio, Sirop, Vision) au rămas în același timp fără reclame noi care să meargă. Ceai 29 Iun a coborât de la ROAS 3,34 la 2,19, iar Cardio COMBO a ajuns la frecvența 4,3.

Obiectivul: în orice moment, fiecare produs mare are o reclamă câștigătoare care rulează, una în test și una în producție. Programul pornește pe **7–8 ianuarie 2027**, când reîncep livrările, și se leagă de structura deja decisă: o campanie TEST și una SCALE pe fiecare produs.

## Structura în cont

Fiecare produs are două campanii: **„<Produs> – TEST”** și **„<Produs> – SCALE”**. Campaniile vechi se consolidează treptat în SCALE, din ianuarie.

- **TEST:** ABO, câte un ad set pentru fiecare lot de creative, 80–100 lei/zi pe lot. Aici intră doar reclame noi.
- **SCALE:** CBO, bugetul mare al produsului. Aici intră doar reclamele care au câștigat în TEST, adăugate ca reclame noi în același ad set.
- **Bugetul total de test:** 10–15% din cheltuiala zilnică a contului, adică ~700–1.000 lei/zi la ~7.000 lei/zi. Cel mult 6–8 loturi în test în același timp.
- Setările obligatorii la fiecare campanie: destinațiile personalizate pe Off, „Get conversions from all audiences”, website completat la video, „Related media” șters după creare.

## Ritmul pe produse

Cu cât un produs cheltuie mai mult, cu atât reclamele lui obosesc mai repede, deci primește loturi noi mai des.

| Nivel | Produse | Cheltuială actuală | Lot nou la |
| --- | --- | --- | --- |
| **A** | Plămâni / Sirop / Respival, Colon, Ceai Hepato, Diabet (Diabexum), Prostată | peste ~400 lei/zi pe produs | **2 săptămâni** |
| **B** | Cardio, Candida, Vision, UroNova, PowerMan | ~150–400 lei/zi | **3 săptămâni** |
| **C** | Herbal Flora, NovoKids | sub ~150 lei/zi | **4–6 săptămâni** |

Cifrele de cheltuială sunt aproximative, adunate pe toate campaniile produsului la 4–6 decembrie 2026. Un produs urcă în nivelul A când îi crești bugetul.

## Semnalele de alarmă

Pe lângă ritmul fix, un produs primește lot nou imediat ce campania lui SCALE arată unul dintre semnalele de mai jos. Le verifici lunea, pe ultimele 14 zile.

| Semnal | Prag | Exemplu din decembrie 2026 |
| --- | --- | --- |
| Frecvența pe 14 zile | peste 3 | Cardio COMBO 4,3 · Carusel 4,3 · Prostata POZE 3,7 |
| ROAS față de cele 2 săptămâni dinainte | scădere peste 25% | Ceai 29 Iun 3,34 → 2,19 · Colon 31 OCT 3,17 → 2,15 |
| CTR-ul reclamei principale | scădere peste 20% | reclamele „co” și „hp” la Colon și Ceai |
| Cost pe comandă | peste 1,5× media produsului, 7 zile la rând | Prostata 31 Oct: 115 lei |
| Vârsta reclamei câștigătoare | peste 6 săptămâni fără înlocuitor testat | — |

Compari ROAS-ul doar zile cu zile la fel (luni–joi cu luni–joi), pentru că weekendul are mereu ROAS mai mic.

## Regulile unui test

Un lot rulează 7 zile, apoi primește o decizie clară: intră în SCALE, mai primește o șansă sau se oprește.

1. **Lansare marți**, ca primele zile de date să fie zile lucrătoare. 3–4 reclame noi într-un ad set nou, 80–100 lei/zi.
2. **Ziua 3:** dacă Meta a dat peste 80% din buget unei singure reclame, iar celelalte au sub 30 de lei cheltuiți, mută-le pe cele netestate într-un ad set separat (lot B), fără câștigătoare. Altfel nu le vezi niciodată (cum s-a întâmplat cu tir, flegma și toxine).
3. **Oprești o reclamă** când a cheltuit de 2 ori costul mediu pe comandă al produsului fără nicio comandă (de exemplu ~60–90 lei).
4. **Câștigătoare** = cel puțin 5 comenzi în 7 zile și un ROAS cel puțin egal cu al campaniei SCALE în aceleași zile.
5. **A doua șansă:** ROAS între 70% și 100% din cel al campaniei SCALE → încă 4 zile, apoi decizia finală.
6. **Câștigătoarea merge în SCALE** marțea următoare, ca reclamă nouă, iar ad set-ul de test se oprește. Reclamele vechi din SCALE care au căzut sub prag se opresc în aceeași zi.
7. **Nu judeci niciodată pe vineri–duminică singure.** Ia în calcul și comenzile din call center: pixelul vede doar ~70% din vânzări.

## Ce conține un lot

Un lot = 4 reclame care testează unghiuri diferite, nu variante ale aceluiași video.

| Loc în lot | Format | De ce |
| --- | --- | --- |
| 1 | Video 3 min, oameni reali | stilul hep_alcool_frecvent: om real la persoana I + inserturi animate |
| 2 | Video 3 min, oameni reali | al doilea unghi, alt personaj (alt public: femeie / bărbat, altă vârstă) |
| 3 | Video 3 min, animație | stilul Naturvia, cel mai apropiat de Prosta noapte și col_toxine |
| 4 | Video 3 min, animație | al doilea unghi animat |

- **Cel puțin un unghi pleacă de la câștigătoarea actuală** a produsului (același hook, alt personaj sau altă situație). Restul sunt unghiuri noi.
- **Regulile pentru video:** un singur personaj, produsul abia după ~2:10, fără cadre statice cu produsul, cadre de cel mult 2–3 s, niciun cadru repetat, scheletul și scene animate mai vii.
- **Reclame scurte (30–60 s sau poze):** intră în lot doar când ai un hook nou pe care vrei să-l verifici repede, înainte să faci din el un video de 3 minute.
- Ține o listă de unghiuri încercate pe fiecare produs, ca să nu reiei unul care n-a mers (de exemplu Vision UGC și Vision Povești).

## Fluxul săptămânal

Un lot se lucrează cu 2 săptămâni înainte de lansare, așa că în fiecare săptămână ai în paralel un lot în test, unul în producție și unul în brief.

1. **Luni – analiza.** Verifici semnalele de alarmă pe SCALE și decizi pentru loturile lansate cu 7 zile în urmă: câștigătoare, a doua șansă sau stop. Datele: luni–joi + comenzile din call center.
2. **Luni – brief-urile.** Scrii brief-urile pentru loturile care se lansează peste 2 săptămâni.
3. **Marți – lansările.** Pornesc loturile gata produse și câștigătoarele intră în SCALE.
4. **Marți–vineri – producția.** Se fac video-urile pentru lotul din săptămâna următoare. Lotul e gata cel târziu vineri, cu copertă și SRT.
5. **Joi – verificarea de ziua 3.** Muți reclamele netestate în lot B, dacă e cazul.
6. **Vineri seara** scoți bugetele campaniilor mari cu ~20% și **luni dimineața** le pui la loc, ca Meta să nu mai cheltuie peste buget duminica, când ROAS-ul e cel mai mic (3,34 față de 4,0–4,4 în zilele lucrătoare).

## Calendarul ianuarie–martie 2027

Produsele din nivelul A sunt împărțite în două grupe care alternează săptămânal, ca să nu ai peste 5 lansări într-o săptămână. Brief-ul fiecărui lot e gata cu 2 săptămâni înainte de lansare.

| Lansare (marți) | Nivel A | Nivel B | Nivel C |
| --- | --- | --- | --- |
| 7 ian (joi, start) | Ceai L1, Colon L1, Prostată L1 | — | — |
| 12 ian | Respiratorii L1, Diabet L1 | Cardio L1 | — |
| 19 ian | Ceai L2, Colon L2, Prostată L2 | Vision L1 | — |
| 26 ian | Respiratorii L2, Diabet L2 | Candida L1, UroNova L2 | — |
| 2 feb | Ceai L3, Colon L3, Prostată L3 | Cardio L2, PowerMan L1 | — |
| 9 feb | Respiratorii L3, Diabet L3 | Vision L2 | Herbal Flora L1 |
| 16 feb | Ceai L4, Colon L4, Prostată L4 | Candida L2, UroNova L3 | — |
| 23 feb | Respiratorii L4, Diabet L4 | Cardio L3, PowerMan L2 | NovoKids L1 |
| 2 mar | Ceai L5, Colon L5, Prostată L5 | Vision L3 | — |
| 9 mar | Respiratorii L5, Diabet L5 | Candida L3, UroNova L4 | Herbal Flora L2 |
| 16 mar | Ceai L6, Colon L6, Prostată L6 | Cardio L4, PowerMan L3 | — |
| 23 mar | Respiratorii L6, Diabet L6 | Vision L4 | — |
| 30 mar | Ceai L7, Colon L7, Prostată L7 | Candida L4, UroNova L5 | NovoKids L2 |

- **Pauza de livrări (23 dec – 11 ian)** e perioada de producție: loturile pentru 7, 12 și 19 ianuarie trebuie să fie gata până la 4 ianuarie. Brief-urile pentru Ceai L1 și Colon L1 există deja (în acest folder).
- **UroNova L1** = reclamele VSL de 3 minute pornite pe 7 decembrie 2026.
- **PowerMan** e în contul RXBGERMANY, cu bugetul lui de test separat.
- Un semnal de alarmă aduce lotul următor mai devreme. Un lot care a dat câștigătoare puternică poate amâna lotul următor cu o săptămână.

## Situația pe produse la 7 decembrie 2026

Punctul de plecare pentru loturile L1: ce merge acum și ce există deja.

| Produs | Nivel | Situația | Ce merge acum | Gata pentru L1 |
| --- | --- | --- | --- | --- |
| Ceai Hepato | A | obosit: Ceai 29 Iun 3,34 → 2,19, frecvența 3,2 | hep_alcool_frecvent (ROAS 3,94) | brief cu 4 video-uri |
| Colon (Nova Digest) | A | obosit: Colon 31 OCT 3,17 → 2,15 | col_toxine 3 min (ROAS 4,56) | brief cu 4 video-uri |
| Prostată | A | obosit: Prostata POZE frecvența 3,7, 4,08 → 2,73 | nimic sigur; în test: noapte, soția | — |
| Respiratorii (Plămâni, Sirop, Respival) | A | Sirop slab (Sirop POZE 03 Iunie 2,38, SiropWinner 1,31), Carusel frecvența 4,3 | rsp_flegma 3 min (ROAS 3,7), Plămâni 25 Mai (4,21) | — |
| Diabet (Diabexum) | A | stabil (Diabet 09 Sep 3,63) | ddb5 și dax4, video fără 1+1 (ROAS ~3,9) | brief 3 min „Somnul de după masă” + 2 unghiuri |
| Cardio | B | depinde de 1+1; Cardio COMBO frecvența 4,3 | ccw10 (1+1, ROAS 3,47); cbb3 fără 1+1 (3,72) | — |
| Vision | B | slab dar stabil (Vision 04 Nov 2,79); UGC și Povești n-au mers | — | — (e nevoie de unghi nou) |
| Candida | B | Candida 05 Nov bună (4,74), Candida 17 Nov a scăzut (2,26) | Candida 05 Nov | — |
| UroNova | B | bine | uro_ugc_usturime (4,16); VSL 3 min pornite pe 7 dec | VSL usturime, recidivă, mama |
| PowerMan | B | foarte bine (ROAS 5,4 pe 7 zile); Combo frecvența 3,1 | PowerMan 03 Aug (ROAS 7,75) | — |
| Herbal Flora | C | bine | hf_prima_zi 1 min (ROAS ~4) | — |
| NovoKids | C | fără campanie de test recentă | — | — |

ROAS-urile sunt din pixel, pe 4–6 decembrie 2026 sau pe ultimele 14 zile, fără comenzile din call center.
