# Respival — 2 VSL ~2 min pentru pagina de informare (personajul din bucătărie). Vocea B (Sulafat).
KW = ['respival', 'nod', 'gât', 'mucus', 'piept', 'tuș', 'tus', 'clei', 'apă', 'apa', 'aburi', 'calorifer', 'spray', 'plante', 'link', 'livrar', 'transport', 'gratuit', 'plămân', 'fum', 'gudron', 'țigar', 'perișor', 'respir', 'aer', 'mici', 'geantă', 'buzunar', 'răcor', 'dimineaț', 'minute', 'ore', 'săptămân', 'luni', 'zile']
def S(persona, mood=''):
    return ("Native Romanian speaker born and raised in Romania, authentic everyday Romanian accent and intonation, absolutely no foreign accent. "
            + persona + " Natural and conversational, " + mood + " Not an announcer, not a TV commercial. "
            "Relaxed pace around 140 words per minute, natural Romanian rhythm, short natural pauses between sentences.")
PERSONA = "A real Romanian woman around fifty, warm, motherly and expressive, talking to the camera in her kitchen like advising a good friend or neighbour."
V = {}; VOICES = {}
CTA = "3 LA 139 LEI · TRANSPORT GRATUIT"
V['rsp_nod_mucus'] = dict(hook="NOD ÎN GÂT ȘI MUCUS\\NÎNTĂRIT ÎN PIEPT?", hook_t=4.5, cta=CTA, segs=[
 dict(t="Simți un nod în gât care nu trece, oricât ai înghiți? Și dimineața tușești, tușești… și nimic nu iese din piept?", shots=['C_av_nod_gat', 'R22_14', 'R22_00']),
 dict(t="Stai puțin. Nu ești singurul. Iarna, asta pățesc foarte mulți oameni. Și cei mai mulți fac exact ce nu trebuie.", shots=['R22_03', 'C_av_tuse']),
 dict(badge="DE CE?", t="Uite ce se întâmplă. Căile respiratorii sunt căptușite cu mii de perișori mici, care împing mucusul afară, ca o mătură.", shots=['R22_07', 'R08_13', 'R08_15']),
 dict(t="Dar aerul uscat de la calorifer, frigul și răcelile îi obosesc. Mucusul se îngroașă, se lipește, și stă acolo. Ca un clei.", shots=['R22_04', 'R22_12', 'R08_17']),
 dict(t="De aici vine senzația de nod în gât. Și tusea aia seacă, care te zgârie, dar nu scoate nimic.", shots=['R22_11', 'R08_25']),
 dict(badge="GREȘEALA 1", t="Prima greșeală: îți dregi glasul toată ziua. Fiecare dres irită gâtul și mai tare.", shots=['R22_13', 'R22_01']),
 dict(badge="GREȘEALA 2", t="A doua greșeală: bei prea puțină apă. Mucusul gros are nevoie de apă ca să se înmoaie.", shots=['R16_20', 'R08_08']),
 dict(badge="CE AJUTĂ", t="Ce ajută cu adevărat? Apă călduță, toată ziua, nu doar o cană de ceai seara.", shots=['R08_22', 'R08_23']),
 dict(t="Aburi: cinci minute deasupra unui castron cu apă fierbinte, cu un prosop pe cap. Mucusul se înmoaie și se desprinde mai ușor.", shots=['C_av_aburi', 'R08_07']),
 dict(t="Aerisește camera de două ori pe zi, și nu lăsa aerul din casă prea uscat.", shots=['C_av_geam', 'R22_05']),
 dict(t="Iar pentru gât, există un ajutor natural: Respival. Uite, e cam atât de mic. Încape în orice geantă.", shots=['C_av_produs_fata', 'C_av_produs_mana']),
 dict(t="E un spray oral din plante, fabricat în România. Îl pulverizezi direct pe gât, acolo unde e iritația. Răcorește, alină tusea și iritația, și ajută la curățarea căilor respiratorii.", shots=['R22_06', 'R08_19', 'R08_18', 'R22_23']),
 dict(t="Siropul trece pe lângă gât și ajunge în stomac. Sprayul ajunge exact unde trebuie.", shots=['R08_24', 'R08_21']),
 dict(t="Acum îl găsești în oferta: trei produse la o sută treizeci și nouă de lei, cu transport gratuit. Apasă pe link și comandă. Plătești la livrare.", shots=['R22_18', 'C_oferta']),
])
VOICES['rsp_nod_mucus'] = ('Sulafat', S(PERSONA, "concerned and empathetic at the start, clear when explaining, warm and encouraging at the end."))
V['rsp_plamani_fumator'] = dict(hook="AȘA ARATĂ PLĂMÂNII\\NUNUI FUMĂTOR", hook_t=4.5, cta=CTA, segs=[
 dict(t="Dacă fumezi de zece, douăzeci de ani… știi cum arată acum plămânii tăi?", shots=['R07_00', 'R08_26']),
 dict(t="Uite. În stânga, plămânii unui om care n-a fumat. În dreapta, ce lasă în urmă anii de fum.", shots=['C_av_plamani_negri', 'R07_11']),
 dict(t="Gudron, fum, mucus. Totul se depune pe căile respiratorii, strat cu strat, cu fiecare țigară.", shots=['R07_01', 'R07_02', 'R07_03']),
 dict(t="Iar perișorii care ar trebui să curețe plămânii? Fumul îi paralizează. De asta tușești cel mai tare dimineața: corpul încearcă singur să scoată ce s-a adunat peste noapte.", shots=['R07_12', 'R07_13', 'R22_14', 'R08_25']),
 dict(badge="VESTEA BUNĂ", t="Dar vestea bună e asta: corpul începe să se repare din prima zi în care nu mai fumezi.", shots=['C_av_plamani_roz']),
 dict(badge="20 DE MINUTE", t="După douăzeci de minute, pulsul și tensiunea încep să scadă.", shots=['R08_11']),
 dict(badge="12 ORE", t="După douăsprezece ore, monoxidul de carbon din sânge revine la normal.", shots=['R07_06']),
 dict(badge="2-12 SĂPTĂMÂNI", t="În două până la douăsprezece săptămâni, circulația se îmbunătățește și respiri mai ușor.", shots=['R08_19', 'R08_18']),
 dict(badge="1-9 LUNI", t="Iar în primele luni, tusea și lipsa de aer se reduc, pe măsură ce perișorii din plămâni se refac.", shots=['R08_13', 'R22_23']),
 dict(t="Nu e ușor, știu. Dar fiecare țigară pe care n-o aprinzi contează.", shots=['C_av_tigara']),
 dict(badge="CE AJUTĂ", t="Până atunci, ajută-ți plămânii: bea multă apă, ieși zilnic la plimbare în aer curat, și nu fuma în casă.", shots=['R16_20', 'R22_18', 'R22_05']),
 dict(t="Fă exerciții de respirație: tragi aer pe nas patru secunde, și-l dai afară pe gură, încet, șase secunde.", shots=['C_av_geam', 'R22_16']),
 dict(t="Iar pentru gâtul iritat de fum și tusea de dimineață, există un ajutor natural: Respival. Uite, e cam atât de mic. Încape în buzunar.", shots=['C_av_produs_fata', 'C_av_produs_mana']),
 dict(t="E un spray oral din plante, fabricat în România. Câteva pufuri direct pe gât: răcorește, alină tusea și iritația, și ajută la curățarea căilor respiratorii.", shots=['R22_06', 'R08_15', 'R08_17']),
 dict(t="Nu e un miracol peste noapte. Dar te ajută să treci mai ușor peste diminețile grele.", shots=['R22_17', 'R08_22']),
 dict(t="Acum îl găsești în oferta: trei produse la o sută treizeci și nouă de lei, cu transport gratuit. Apasă pe link și comandă. Plătești la livrare.", shots=['R22_24', 'C_oferta']),
])
VOICES['rsp_plamani_fumator'] = ('Sulafat', S(PERSONA, "serious and a little worried at the start, hopeful on the good news, warm and encouraging at the end."))
