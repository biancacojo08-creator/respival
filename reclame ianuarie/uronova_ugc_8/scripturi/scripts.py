V = {}
EXP = "Eu îți zic din experiență: e un produs natural, fabricat în România, extrem de bun."
EXP2 = "Eu îți zic din experiență: e natural, fabricat în România, extrem de bun."
V['u1_usturime'] = dict(hook="TE USTURĂ CÂND FACI PIPI?", segs=[
 dict(t="Dacă și pe tine te ustură de fiecare dată când mergi la baie, ca și cum ai face pipi pe sticlă pisată… ascultă asta.", shots=['ua_pain', 'vz_fire', 'ua_talk1']),
 dict(t="Ți se pare normal să-ți fie frică să mergi la toaletă? Nu e normal.", shots=['ua_talk2']),
 dict(t="Usturimea vine de la bacteriile care se agață de pereții vezicii și irită totul pe dinăuntru.", shots=['k_bacteria_wall', 'k_bladder_red']),
 dict(t="Soluția e simplă: UroNova Forte. Capsule cu strugurii-ursului, plantă folosită de sute de ani pentru căile urinare. Sută la sută natural, fără antibiotic.", shots=['ua_prod', 'k_uva', 'ua_capsule']),
 dict(t="Usturimea se calmează, nu mai ai senzația de arsură și mergi la baie liniștită.", shots=['ua_relief', 'k_flush', 'vz_happy']),
 dict(t=EXP, shots=['ua_prod_smile'])])
V['u2_antibiotic'] = dict(hook="INFECȚIA REVINE DUPĂ ANTIBIOTIC?", segs=[
 dict(t="Dacă ai luat antibiotic pentru infecție urinară și după două săptămâni a venit înapoi… trebuie să știi asta.", shots=['fm_drawer', 'fm_talk1']),
 dict(t="Ți se pare normal să faci trei, patru infecții pe an? Nu e normal.", shots=['fm_calendar', 'fm_talk2']),
 dict(t="Antibioticul te scapă pe moment, dar bacteriile care rămân agățate de pereții vezicii se înmulțesc iar. Și o iei de la capăt.", shots=['k_bacteria_wall', 'vz_fire', 'k_bladder_red']),
 dict(t="Soluția e foarte simplă: UroNova Forte, capsule cu strugurii-ursului, plantă folosită tradițional pentru curățarea căilor urinare. Natural, fără antibiotic.", shots=['fm_prod', 'k_uva', 'fm_capsule']),
 dict(t="Te simți curată pe dinăuntru și nu mai trăiești cu frica următoarei infecții.", shots=['k_flush', 'fm_calm']),
 dict(t=EXP2, shots=['fm_prod_smile'])])
V['u3_noaptea'] = dict(hook="TE TREZEȘTI NOAPTEA SĂ MERGI LA BAIE?", segs=[
 dict(t="Dacă și tu te trezești de două, trei ori pe noapte ca să mergi la baie… ascultă-mă bine.", shots=['uc_clock', 'sk_night', 'uc_talk1']),
 dict(t="Ți se pare că așa e la vârsta asta? Că toată lumea pățește la fel? Nu e adevărat.", shots=['uc_talk2']),
 dict(t="Vezica iritată îți trimite semnale chiar și când nu e plină. Și ajungi să nu mai dormi o noapte întreagă de ani de zile.", shots=['k_bladder_red', 'vz_run', 'uc_tired']),
 dict(t="UroNova Forte: capsule cu strugurii-ursului, care susțin curățarea naturală a căilor urinare și calmează disconfortul.", shots=['uc_prod', 'k_uva', 'uc_capsule']),
 dict(t="Mergi mai rar la toaletă și dormi din nou liniștită până dimineață.", shots=['uc_sleep', 'k_bladder_calm']),
 dict(t=EXP, shots=['uc_prod_smile'])])
V['u4_scapari'] = dict(hook="ÎȚI E FRICĂ SĂ STRĂNUȚI?", segs=[
 dict(t="Dacă și ție îți e frică să strănuți, să tușești sau să râzi cu poftă… pentru că știi ce urmează, ascultă asta.", shots=['fa_laugh_stop', 'sk_sneeze', 'fa_talk1']),
 dict(t="Ți se pare normal să porți absorbante zi de zi și să cauți toaleta oriunde mergi? Nu e normal. Și nu trebuie să trăiești așa.", shots=['fa_pads', 'fa_talk2']),
 dict(t="Vezica slăbită și iritată nu mai ține cum trebuie.", shots=['vz_full', 'k_bladder_red']),
 dict(t="Soluția e simplă: UroNova Forte, capsule cu strugurii-ursului, plantă folosită tradițional pentru sănătatea vezicii. Sută la sută natural.", shots=['fa_prod', 'k_uva', 'fa_capsule']),
 dict(t="Te simți din nou în siguranță oriunde ești și râzi fără grijă.", shots=['fa_carefree', 'vz_happy']),
 dict(t=EXP2, shots=['fa_prod_smile'])])
V['u5_frig_stres'] = dict(hook="TE APUCĂ USTURIMEA CÂND RĂCEȘTI?", segs=[
 dict(t="Dacă de fiecare dată când răcești sau ai o perioadă stresantă, te apucă iar usturimea… ascultă asta.", shots=['ue_bench', 'vz_cold', 'ue_talk1']),
 dict(t="Ți se pare că e doar ghinion? Că așa ești tu, mai sensibilă? Nu e ghinion.", shots=['ue_talk2']),
 dict(t="Frigul, stresul și apa puțină lasă bacteriile să se înmulțească în vezică. Și de-asta revine mereu în aceleași perioade.", shots=['ue_exams', 'k_bacteria_wall', 'k_bladder_red']),
 dict(t="Soluția e simplă: UroNova Forte. Capsule cu strugurii-ursului, natural, fără antibiotic, care susțin curățarea căilor urinare.", shots=['ue_prod', 'k_uva', 'ue_capsule']),
 dict(t="Treci prin iarnă și prin examene fără drumuri dese la toaletă și fără usturime.", shots=['ue_happy', 'k_flush']),
 dict(t=EXP, shots=['ue_prod_smile'])])
V['u6_mama'] = dict(hook="TE ȚII ORE ÎNTREGI?", segs=[
 dict(t="Dacă și tu te ții ore întregi pentru că n-ai timp să mergi la baie… și bei apă doar când îți aduci aminte, trebuie să știi asta.", shots=['fo_busy', 'vz_full', 'fo_talk1']),
 dict(t="Ți se pare că nu se întâmplă nimic? Ba se întâmplă.", shots=['fo_hold', 'fo_talk2']),
 dict(t="Urina care stă mult în vezică e exact locul unde bacteriile se înmulțesc. Și într-o zi te trezești cu usturime și febră.", shots=['k_bacteria_wall', 'vz_fire', 'k_bladder_red']),
 dict(t="UroNova Forte: capsule cu strugurii-ursului, plantă folosită tradițional pentru căile urinare. Natural, fără antibiotic.", shots=['fo_prod', 'k_uva', 'fo_capsule']),
 dict(t="Usturimea se calmează și nu mai trăiești cu teama că o să te apuce iar.", shots=['fo_kids', 'k_flush']),
 dict(t=EXP2, shots=['fo_prod_smile'])])
V['u7_menopauza'] = dict(hook="INFECȚII DESE LA MENOPAUZĂ?", segs=[
 dict(t="Dacă de când ai intrat la menopauză faci infecție urinară după infecție urinară… ascultă asta.", shots=['ug_hot', 'vz_run', 'ug_talk1']),
 dict(t="Ți se pare că așa trebuie, că e de la vârstă și n-ai ce face? Nu e adevărat.", shots=['ug_doctor_papers', 'ug_talk2']),
 dict(t="Schimbările hormonale fac vezica mai sensibilă, iar bacteriile se agață mai ușor de pereții ei. De-asta revine mereu.", shots=['k_bladder_red', 'k_bacteria_wall']),
 dict(t="Soluția e simplă: UroNova Forte, capsule cu strugurii-ursului, plantă folosită tradițional pentru căile urinare. Sută la sută natural, fără antibiotic.", shots=['ug_prod', 'k_uva', 'ug_capsule']),
 dict(t="Usturimea se calmează, mergi mai rar la baie și te simți din nou stăpână pe corpul tău.", shots=['ug_confident', 'vz_happy', 'k_bladder_calm']),
 dict(t=EXP2, shots=['ug_prod_smile'])])
V['u8_piscina'] = dict(hook="USTURIME DUPĂ PISCINĂ SAU MARE?", segs=[
 dict(t="Dacă după fiecare zi la piscină sau la mare te apucă usturimea… și concediul se termină cu drumuri la farmacie, trebuie să știi asta.", shots=['uh_pool', 'vz_beach', 'uh_pharmacy']),
 dict(t="Ți se pare că e de la apă rece și trece singură? De multe ori, nu trece.", shots=['uh_talk1', 'uh_talk2']),
 dict(t="Costumul ud, frigul și apa puțină băută lasă bacteriile să se înmulțească în vezică.", shots=['k_bacteria_wall', 'k_bladder_red']),
 dict(t="Soluția e foarte simplă: UroNova Forte, capsule cu strugurii-ursului, natural, fără antibiotic.", shots=['uh_prod', 'k_uva', 'uh_capsule']),
 dict(t="Îți savurezi vacanța fără usturime și fără să cauți toaleta la fiecare pas.", shots=['uh_beach_happy', 'vz_happy']),
 dict(t=EXP, shots=['uh_prod_smile'])])
G = {k: [list(range(len(V[k]['segs'])))] for k in V}
TALKS = {k: [s for g in V[k]['segs'] for s in g['shots'] if any(s.endswith(x) for x in ('_talk1', '_talk2', '_prod', '_prod_smile'))] for k in V}
