V = {}
EXP = "Eu îți zic din experiență: e un produs natural, fabricat în România, extrem de bun."
V['v1_usturime'] = dict(gender='f', hook="TE USTURĂ OCHII SEARA?", segs=[
 dict(t="Dacă și pe tine te ustură ochii la final de zi, ca și cum ai fi tăiat ceapă… ascultă asta.", shots=['fo_rub_desk', 'fo_talk_desk']),
 dict(t="Ți se pare normal că după opt ore la calculator abia îți mai ții ochii deschiși? Nu e normal.", shots=['fo_screens_night', 'sk_screen', 'fo_talk_serious']),
 dict(t="Ochii tăi sunt înfometați. Stai toată ziua în fața ecranului, clipești de trei ori mai rar, iar ei nu mai primesc ce le trebuie.", shots=['h_anat', 'k_eye_dry', 'fo_stare_screen', 'ey_tired']),
 dict(t="Soluția e simplă: Vision Elite Plus.", shots=['fo_prod']),
 dict(t="Capsule cu beta-caroten, pe care corpul le transformă în vitamina A, care ajunge direct la ochi.", shots=['k_carrot_vitA', 'k_retina_glow', 'fo_capsule']),
 dict(t="Usturimea se duce, ochii nu se mai înroșesc seara și poți lucra liniștită până la final.", shots=['fo_work_relaxed', 'k_eye_clear']),
 dict(t=EXP, shots=['fo_prod_smile'])])
V['v2_nisip'] = dict(gender='f', hook="NISIP ÎN OCHI DIMINEAȚA?", segs=[
 dict(t="Te trezești dimineața și simți ca și cum ai avea nisip în ochi? Clipești, te freci, și tot nu trece?", shots=['fa_wake_bed', 'ey_sand', 'fa_blink_mirror']),
 dict(t="Mulți cred că e de la somn sau de la vârstă. Nu e.", shots=['fa_talk_kitchen']),
 dict(t="Ochiul tău e uscat și obosit, pentru că nu primește destui nutrienți. Și cu cât trece timpul, cu atât e mai rău.", shots=['k_eye_dry', 'h_eyemacro', 'h_anat']),
 dict(t="Dacă ai deja senzația asta, nu e nimic: Vision Elite Plus.", shots=['fa_prod']),
 dict(t="Capsule cu beta-caroten, pe care corpul îl transformă în vitamina A, exact ce le lipsește ochilor tăi.", shots=['k_carrot_vitA', 'ey_carrot', 'fa_capsule']),
 dict(t="Senzația de nisip dispare, ochii devin mai odihniți și te trezești cu privirea limpede.", shots=['fa_wake_fresh', 'k_eye_clear']),
 dict(t="Eu îți zic din experiență: e natural, fabricat în România, și chiar funcționează.", shots=['fa_prod_smile'])])
V['v3_mancarime'] = dict(gender='f', hook="TE MĂNÂNCĂ OCHII?", segs=[
 dict(t="Nu te mai scărpina la ochi! Știu că te mănâncă, dar fiecare dată când o faci, îi iriți și mai tare.", shots=['fm_scratch', 'fm_talk_stop', 'ey_itch']),
 dict(t="Ți se pare că e alergie? Că e de la praf? De multe ori, nu.", shots=['fm_tissue', 'fm_talk_shake']),
 dict(t="Ochii obosiți și uscați de la ecrane încep să te mănânce, să se înroșească și să lăcrimeze. Le lipsește vitamina A.", shots=['fm_phone_bed', 'k_eye_red', 'h_anat']),
 dict(t="Soluția e foarte simplă: Vision Elite Plus, capsule cu beta-caroten, pe care corpul le transformă în vitamina A pentru ochi.", shots=['fm_prod', 'k_carrot_vitA', 'fm_capsule']),
 dict(t="Mâncărimea se liniștește, ochii nu mai sunt roșii și uiți că ai avut vreodată problema asta.", shots=['fm_reading_calm', 'ey_happy', 'k_eye_clear']),
 dict(t=EXP, shots=['fm_prod_smile'])])
V['v4_bunica'] = dict(gender='f', hook="ȚII CARTEA TOT MAI DEPARTE?", segs=[
 dict(t="Dacă și tu ții cartea tot mai departe ca să citești… sau îi rogi pe nepoți să-ți citească ei mesajele, ascultă-mă.", shots=['fb_book_far', 'sk_book', 'fb_phone_grandkid']),
 dict(t="Ți se pare că așa e la vârsta asta? Că toată lumea vede prost după șaizeci de ani? Nu e adevărat.", shots=['fb_talk_kitchen', 'fb_glasses_drawer']),
 dict(t="Ochii nu îmbătrânesc din cauza anilor, ci pentru că nu le-am dat niciodată ce le trebuie.", shots=['h_eyemacro', 'fb_talk_serious']),
 dict(t="Vision Elite Plus: capsule cu beta-caroten, care în corp devine vitamina A și ajunge la ochi.", shots=['fb_prod', 'k_carrot_vitA', 'ey_carrot', 'fb_capsule']),
 dict(t="Literele încep să se limpezească, nu mai fug rândurile și poți să le citești din nou poveștile nepoților.", shots=['fb_read_grandkids', 'k_eye_clear']),
 dict(t="Eu îți zic din experiență: e natural, fabricat în România, extrem de bun.", shots=['fb_prod_smile'])])
V['v5_faruri'] = dict(gender='m', hook="FARURILE TE ORBESC NOAPTEA?", segs=[
 dict(t="Dacă și tu vezi farurile ca pe niște stele împrăștiate când conduci noaptea… oprește-te și ascultă.", shots=['k_night_glare', 'ms_drive_squint', 'ey_glare']),
 dict(t="Ți se pare normal să mijești ochii la fiecare mașină care vine din față? Nu e normal. Și e periculos.", shots=['ms_talk_car', 'ms_rub_wheel']),
 dict(t="Ochii tăi nu se mai adaptează la întuneric pentru că le lipsește vitamina A.", shots=['h_anat', 'ms_talk_serious']),
 dict(t="Soluția e simplă: Vision Elite Plus. Capsule cu beta-caroten, pe care corpul le transformă în vitamina A, care ajută ochii să se adapteze la lumină și întuneric.", shots=['ms_prod', 'k_carrot_vitA', 'k_retina_glow']),
 dict(t="Luminile nu mai sunt difuze, nu te mai orbesc farurile și conduci liniștit noaptea.", shots=['ms_drive_calm', 'k_night_clear', 'ey_happy']),
 dict(t=EXP, shots=['ms_prod_smile'])])
V['v6_ceata'] = dict(gender='m', hook="VEZI CA PRIN CEAȚĂ SEARA?", segs=[
 dict(t="Dacă la final de zi totul se încețoșează pe ecran… și te uiți la telefon ca prin ceață, trebuie să știi asta.", shots=['k_blur_screen', 'mi_squint_laptop', 'sk_screen']),
 dict(t="Ți se pare că e doar oboseală? Că ai nevoie de ochelari mai puternici?", shots=['mi_glasses_off', 'mi_talk_desk']),
 dict(t="Ochelarii nu hrănesc ochiul. Doar îl ajută să se descurce. Problema adevărată e că ochiul tău e epuizat de ore întregi în fața ecranului.", shots=['mi_talk_serious', 'h_anat', 'ey_tired', 'k_eye_dry']),
 dict(t="Vision Elite Plus: capsule cu beta-caroten, pe care corpul le transformă în vitamina A, care ajunge direct la ochi.", shots=['mi_prod', 'k_carrot_vitA', 'mi_capsule']),
 dict(t="Imaginea devine mai clară, ochii nu mai obosesc așa repede și termini ziua fără ceață pe ecran.", shots=['mi_work_clear', 'k_eye_clear']),
 dict(t="Eu îți zic din experiență: e natural, fabricat în România, extrem de bun.", shots=['mi_prod_smile'])])
V['v7_ochi_rosii'] = dict(gender='m', hook="OCHI ROȘII ȘI GREI SEARA?", segs=[
 dict(t="Dacă vii acasă de la muncă și primul lucru pe care îl faci e să-ți dai cu apă rece pe ochi… ascultă-mă bine.", shots=['mw_wash_face', 'mw_talk_hall']),
 dict(t="Nu e normal să ai ochii roșii și grei în fiecare seară. Nu e de la vârstă și nu e de la muncă.", shots=['k_eye_red', 'ey_tired', 'mw_talk_serious']),
 dict(t="E pentru că ochii tăi lucrează din greu și nu primesc nimic în schimb.", shots=['mw_work_site', 'h_eyemacro']),
 dict(t="Soluția e simplă: Vision Elite Plus, capsule cu beta-caroten, pe care corpul le transformă în vitamina A.", shots=['mw_prod', 'k_carrot_vitA', 'mw_capsule']),
 dict(t="Ochii nu se mai înroșesc, nu te mai ustură și seara te uiți liniștit la televizor cu familia.", shots=['mw_tv_family', 'ey_happy', 'k_eye_clear']),
 dict(t=EXP, shots=['mw_prod_smile'])])
V['v8_brat_intins'] = dict(gender='m', hook="ÎȚI ÎNTINZI BRAȚUL CA SĂ CITEȘTI?", segs=[
 dict(t="Dacă și tu întinzi mâna cu telefonul cât poți de departe ca să citești un mesaj… trebuie să asculți asta până nu e prea târziu.", shots=['md_phone_far', 'sk_phone_far', 'md_talk_kitchen']),
 dict(t="Ți se pare că așa pățește toată lumea după cincizeci de ani? Ei bine, nu.", shots=['md_talk_shake']),
 dict(t="Ochii slăbesc când nu primesc ce le trebuie, iar ecranele îi obosesc și mai tare.", shots=['h_anat', 'md_rub_eyes']),
 dict(t="Dacă ai deja problema asta, nu e nimic. Vision Elite Plus: capsule cu beta-caroten, care în corp devine vitamina A și ajunge la ochi.", shots=['md_prod', 'k_carrot_vitA', 'ey_carrot', 'md_capsule']),
 dict(t="Vederea începe ușor-ușor să se limpezească și citești din nou fără să-ți întinzi brațul.", shots=['md_phone_close', 'k_eye_clear']),
 dict(t="Eu îți zic din experiență: e natural, fabricat în România, extrem de bun.", shots=['md_prod_smile'])])
G = {k: [list(range(len(V[k]['segs'])))] for k in V}
