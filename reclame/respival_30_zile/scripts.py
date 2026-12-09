# Respival — "Ce se întâmplă dacă folosești licoarea asta 30 de zile". Fiecare segment: t (voce), shots (cadre care arată exact ce spune vocea).
# Cadrele: lib/<id> (tăiate din video-urile urcate + reclamele vechi Respival) și C_<nume> (rsp/clip). '@x' = pornește de la secunda x.
KW = ['respival', 'zi', 'tuș', 'tus', 'flegm', 'mucus', 'gât', 'răco', 'respir', 'plămân', 'noapt', 'scăr', 'cafea', 'link', 'livrar', 'liniș', 'aer', 'pufuri', 'novensa', 'lacrim', 'clei', 'ceai', 'nepoț', 'treizeci', 'unu', 'trei', 'șapte', 'paisprezece', 'zero']
V = {}
V['rsp_30_zile'] = dict(
 hook="CE SE ÎNTÂMPLĂ DACĂ FOLOSEȘTI<br>LICOAREA ASTA 30 DE ZILE?".replace('<br>', '\\N'), hook_t=4.6,
 cta="COMANDĂ ACUM · PLATA LA LIVRARE",
 segs=[
 dict(t="Ce se întâmplă cu gâtul și cu plămânii tăi dacă folosești licoarea asta, câteva pufuri pe zi, timp de treizeci de zile? <short pause> Hai să-ți arăt. Zi cu zi.",
      shots=['O12_00', 'O1_06', 'C_s_throat_mist']),
 dict(badge="ZIUA 0", t="Ziua zero. Te trezești, și primul lucru pe care-l faci e să tușești. Tușești până îți dau lacrimile.",
      shots=['C_h_bedcough', 'O3_00']),
 dict(t="Scuipi flegmă în chiuvetă. Gâtul e zgâriat, uscat, iritat.",
      shots=['R22_00', 'C_h_mucus', 'O1_03']),
 dict(t="Peste noapte, mucusul s-a adunat și s-a lipit de căile respiratorii. Ca un clei.",
      shots=['R09_00@13', 'O4_03']),
 dict(t="Ai încercat ceai cu lămâie, cu ghimbir, cu miere. Ajută o oră, două. <short pause> Și a doua zi, o iei de la capăt.",
      shots=['R08_03', 'R08_05', 'R08_23', 'O6_01']),
 dict(badge="ZIUA 1", t="Ziua unu. Primele pufuri de Respival, direct pe gât.",
      shots=['O12_09', 'C_s_spray']),
 dict(t="Simți răcoarea pe loc. Spray-ul ajunge exact acolo unde gâtul e iritat.",
      shots=['O2_05', 'O1_08']),
 dict(badge="ZIUA 3", t="Ziua trei. Gâtul e mai liniștit. Respival ajută la curățarea căilor respiratorii și a mucusului.",
      shots=['O12_02', 'O12_07', 'R08_17']),
 dict(t="Dimineața, mucusul se desprinde mai ușor. Și tusea nu mai ține chiar atât.",
      shots=['R09_00@6', 'O12_08']),
 dict(badge="ZIUA 7", t="Ziua șapte. Nopțile se liniștesc. Nu te mai trezești din tuse la trei dimineața.",
      shots=['O6_05', 'R22_17']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. Ieși la plimbare, ții pasul cu nepoții, și nu mai rămâi fără aer.",
      shots=['O5_05', 'C_s_park', 'R22_18']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Te trezești, tragi aer adânc în piept… și aerul chiar intră. Bei cafeaua liniștit, fără criza de tuse.",
      shots=['C_s_balcony_breath', 'O12_10', 'O3_05']),
 dict(t="Respival e un spray oral din plante, de la Novensa. Are efect răcoritor, alină tusea și iritația gâtului, și ușurează respirația. Îl ții în buzunar și-l ai mereu la tine.",
      shots=['O5_03', 'O3_03', 'O15_02']),
 dict(t="Fiecare om e diferit, dar merită să-i dai gâtului tău treizeci de zile. Apasă pe link și comandă Respival. Plătești la livrare.",
      shots=['O6_03', 'O2_07']),
])
STYLE = ("Native Romanian speaker born and raised in Romania, authentic everyday Romanian accent and intonation, absolutely no foreign accent. "
         "A warm, real woman in her early fifties telling a close friend what happened to her, over a coffee in the kitchen. "
         "Natural and conversational, a little amused at the start, empathetic when describing the cough, relieved and smiling at the end. "
         "Not an announcer, not a TV commercial. Relaxed pace around 135 words per minute, natural Romanian rhythm, short natural pauses between sentences.")
VOICE = 'Vindemiatrix'

# ---------- 5 variante noi, același format "30 de zile", cu hook-urile propuse ----------
def S(persona, mood=''):
    return ("Native Romanian speaker born and raised in Romania, authentic everyday Romanian accent and intonation, absolutely no foreign accent. "
            + persona + " Natural and conversational, " + mood + " Not an announcer, not a TV commercial. "
            "Relaxed pace around 135 words per minute, natural Romanian rhythm, short natural pauses between sentences, a longer pause where there is a long pause tag.")
VOICES = {'rsp_30_zile': (VOICE, STYLE)}
V['rsp_30_flegma'] = dict(hook="ASTA SCUIPI ÎN\\NFIECARE DIMINEAȚĂ?", hook_t=4.0, cta="COMANDĂ ACUM · PLATA LA LIVRARE", segs=[
 dict(t="Asta scuipi în fiecare dimineață? Atunci uite ce se întâmplă dacă folosești licoarea asta treizeci de zile.", shots=['R22_00', 'C_h_phlegm_cup', 'O12_04']),
 dict(badge="ZIUA 0", t="Ziua zero. Te trezești cu pieptul plin. Fugi la baie și tușești în chiuvetă, minute în șir.", shots=['R22_01', 'C_h_mirror', 'R22_02']),
 dict(t="Flegma e groasă, lipicioasă, și parcă nu se mai termină.", shots=['O4_02', 'C_h_bronchi', 'O3_01']),
 dict(t="Peste zi, gâtul rămâne zgâriat, și îți dregi glasul la fiecare frază.", shots=['C_h_throatred', 'O1_04', 'R22_11']),
 dict(t="Ai luat siropuri. Dar siropul trece pe lângă și ajunge în stomac. Gâtul rămâne tot iritat.", shots=['O12_11', 'O6_02']),
 dict(badge="ZIUA 1", t="Ziua unu. Câteva pufuri de Respival, direct pe gât, imediat după ce te trezești.", shots=['O13_00@24.6', 'O3_04']),
 dict(t="E răcoros, plăcut, și ajunge exact acolo unde gâtul e iritat.", shots=['O6_04', 'C_s_throat_mist']),
 dict(badge="ZIUA 3", t="Ziua trei. Flegma se desprinde mai ușor. Nu mai stai zece minute aplecat peste chiuvetă.", shots=['R09_00@8', 'C_s_morning_ok']),
 dict(badge="ZIUA 7", t="Ziua șapte. Respival ajută la curățarea căilor respiratorii și a mucusului. Pieptul nu mai e atât de încărcat.", shots=['O12_06', 'O5_04', 'O12_03']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. Vorbești la telefon fără să-ți dregi glasul la fiecare frază.", shots=['O15_01', 'O11_02@27']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Te trezești, și primul lucru pe care-l faci… e să-ți bei cafeaua. Liniștit.", shots=['O13_00@31', 'O3_05@4']),
 dict(t="Respival e spray-ul oral din plante de la Novensa. Alină tusea și iritația gâtului, ușurează respirația, și-l ai mereu în geantă.", shots=['O9_02@15', 'O8_02@14.6']),
 dict(t="Dacă și tu începi ziua aplecat peste chiuvetă, dă-i treizeci de zile. Apasă pe link și comandă Respival. Plătești la livrare.", shots=['O10_05', 'O4_09']),
])
VOICES['rsp_30_flegma'] = ('Despina', S("A real Romanian woman in her early forties, a busy mom, talking frankly to a friend about her mornings.", "a bit disgusted and tired when describing the phlegm, then relieved and warm."))
V['rsp_30_fumator'] = dict(hook="FUMEZI? UITE CE SE LIPEȘTE\\NDE PLĂMÂNII TĂI", hook_t=4.0, cta="COMANDĂ ACUM · PLATA LA LIVRARE", segs=[
 dict(t="Fumezi? Uite ce se lipește de plămânii tăi, cu fiecare fum.", shots=['R07_00', 'R07_01', 'R07_02']),
 dict(t="Gudron, fum, mucus. Totul se depune pe căile respiratorii, strat cu strat.", shots=['R07_03', 'C_h_lungs_tar', 'R09_00@3']),
 dict(badge="ZIUA 0", t="Ziua zero. Dimineața e cea mai grea. Tușești până te înroșești, iar nevasta se uită la tine îngrijorată.", shots=['O14_00@0.4', 'C_h_balcony', 'C_h_night']),
 dict(t="Pe scări te oprești la fiecare etaj. Îți lipsește aerul.", shots=['C_h_stairs', 'O5_00']),
 dict(t="Bomboane mentolate, ceaiuri, siropuri. Ajută cinci minute.", shots=['O11_02@0.2', 'R08_16', 'R08_07']),
 dict(badge="ZIUA 1", t="Ziua unu. Câteva pufuri de Respival dimineața, lângă cafea, înainte să ieși din casă.", shots=['O14_00@22.4', 'O12_01']),
 dict(t="Răcoarea se simte pe loc. Gâtul zgâriat se mai liniștește.", shots=['O3_04', 'O14_00@26.6']),
 dict(badge="ZIUA 3", t="Ziua trei. Respival ajută la curățarea căilor respiratorii și a mucusului. Iar flegma începe să iasă mai ușor.", shots=['R09_00@6', 'O12_06']),
 dict(badge="ZIUA 7", t="Ziua șapte. Tusea de dimineață e mai scurtă. Nu mai ține o jumătate de oră.", shots=['C_s_morning_ok', 'O14_00@29.5']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. Alergi după nepot prin parc, și nu mai rămâi fără aer.", shots=['O5_05', 'C_s_grandpa']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Ieși pe balcon, tragi aer adânc în piept… și aerul chiar intră.", shots=['O14_00@33', 'C_s_lungs_clean']),
 dict(t="Cel mai bun lucru pentru plămâni rămâne să te lași de fumat. Dar până atunci, și după, gâtul tău are nevoie de sprijin în fiecare zi.", shots=['R06_00@0.5', 'O4_04']),
 dict(t="Respival, spray-ul oral din plante de la Novensa. Alină tusea și iritația, ușurează respirația. Îl ții în buzunarul gecii, mereu la îndemână.", shots=['O11_02@13', 'O10_05']),
 dict(t="Apasă pe link și comandă Respival. Plătești la livrare.", shots=['O14_00@37']),
])
VOICES['rsp_30_fumator'] = ('Algenib', S("A real Romanian man around fifty-five, a long-time smoker, slightly raspy voice, talking honestly to a buddy on the balcony.", "a bit rough and self-ironic at the start, then sincerely relieved."))
V['rsp_30_plaman'] = dict(hook="DACĂ PLĂMÂNII TĂI\\NAR PUTEA VORBI…", hook_t=4.0, cta="COMANDĂ ACUM · PLATA LA LIVRARE", segs=[
 dict(t="Salut. Sunt plămânii tăi. Și vreau să-ți spun ce s-ar întâmpla dacă mi-ai da treizeci de zile de ajutor.", shots=['R22_05', 'R06_00@0.5']),
 dict(t="În fiecare zi filtrez aerul pe care-l respiri. Praf, fum, aer rece, aerul uscat de la calorifer.", shots=['R22_06', 'O1_01', 'O2_02']),
 dict(badge="ZIUA 0", t="Ziua zero. Sunt obosit. Mucusul s-a adunat peste noapte, și nu-l mai pot curăța singur.", shots=['R22_12', 'R22_04', 'R22_08']),
 dict(t="Tu tușești dimineața… iar eu mă sufoc.", shots=['R22_03', 'R22_14']),
 dict(badge="ZIUA 1", t="Ziua unu. Îmi dai primele pufuri de Respival. Simt cum coboară răcoarea pe gât.", shots=['O8_02@14.6', 'O5_04']),
 dict(badge="ZIUA 3", t="Ziua trei. Respival ajută la curățarea căilor respiratorii și a mucusului. Respir puțin mai ușor.", shots=['O12_04', 'R22_24']),
 dict(badge="ZIUA 7", t="Ziua șapte. Noaptea e liniște. Nu te mai trezesc din tuse.", shots=['O6_05', 'R22_17']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. Urci, alergi, te joci cu nepoții. Și eu țin pasul cu tine.", shots=['R22_18', 'O5_05']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Tragi aer adânc în piept… și chiar intră.", shots=['C_s_balcony_breath', 'O12_10']),
 dict(t="Respival e un spray oral din plante, de la Novensa. Are efect răcoritor, alină tusea și iritația gâtului, și ușurează respirația.", shots=['O5_03', 'O12_09']),
 dict(t="Eu nu pot să-ți cer ajutorul. Așa că ți-l cer acum. Apasă pe link și comandă Respival. Plătești la livrare.", shots=['R22_13', 'O2_07']),
])
VOICES['rsp_30_plaman'] = ('Achird', S("The voice of a person's own lungs as a friendly animated character: a warm Romanian man in his forties, gentle and a little tired, speaking directly to his owner.", "tired and a bit sad at first, then grateful and lighter, with a soft smile."))
V['rsp_30_mucus'] = dict(hook="DE CE NU SCAPI DE MUCUS\\NORICÂT AI TUȘI?", hook_t=4.0, cta="COMANDĂ ACUM · PLATA LA LIVRARE", segs=[
 dict(t="De ce nu scapi de mucus, oricât ai tuși? Uite ce se întâmplă înăuntru. Și ce se schimbă în treizeci de zile.", shots=['C_h_mucus', 'R09_00@13.5']),
 dict(t="Căile respiratorii sunt căptușite cu mii de perișori mici. Ei împing mucusul în sus, ca să-l poți elimina.", shots=['R09_00@6', 'R08_13']),
 dict(t="Dar fumul, frigul și răcelile îi obosesc. Mucusul se îngroașă și rămâne lipit acolo.", shots=['R22_07', 'O2_03']),
 dict(badge="ZIUA 0", t="Ziua zero. Tușești, tușești, și tot simți ceva care stă acolo, în gât.", shots=['C_h_mirror', 'R22_01']),
 dict(badge="ZIUA 1", t="Ziua unu. Primele pufuri de Respival, direct pe gât. Răcoarea se simte de la primul puf.", shots=['O9_02@15', 'O12_01']),
 dict(badge="ZIUA 3", t="Ziua trei. Respival ajută la curățarea căilor respiratorii și a mucusului. Și se simte.", shots=['O12_06', 'O12_02']),
 dict(badge="ZIUA 7", t="Ziua șapte. Dimineața, mucusul iese mai ușor. Nu mai tușești minute în șir.", shots=['C_s_morning_ok', 'O13_00@31']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. Vorbești, râzi, și nu te mai îneci în tuse la fiecare frază.", shots=['O10_08', 'O4_07']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Pieptul e ușor. Respiri adânc, fără nodul ăla din gât.", shots=['O12_03', 'C_s_balcony_breath']),
 dict(t="Respival e spray-ul oral din plante de la Novensa. Alină tusea și iritația gâtului, ușurează respirația, și încape în orice buzunar.", shots=['O15_01', 'O11_02@13']),
 dict(t="Dă-i corpului tău treizeci de zile. Apasă pe link și comandă Respival. Plătești la livrare.", shots=['O10_05', 'O6_03']),
])
VOICES['rsp_30_mucus'] = ('Autonoe', S("A real Romanian woman in her late thirties who explains things clearly, like a friend who works in a pharmacy, simple words.", "curious and clear when explaining, warm and encouraging at the end."))
V['rsp_30_raceala'] = dict(hook="RĂCEALA A TRECUT.\\NTUSEA A RĂMAS?", hook_t=4.0, cta="COMANDĂ ACUM · PLATA LA LIVRARE", segs=[
 dict(t="Răceala a trecut de mult. Dar tusea… tusea a rămas. Uite ce se întâmplă dacă folosești licoarea asta treizeci de zile.", shots=['O6_00', 'O12_04']),
 dict(t="Știu cum e. Trei săptămâni după gripă, și tot tușești la birou. Colegii se uită la tine.", shots=['O6_01', 'O2_01']),
 dict(t="În autobuz, toată lumea se ferește când începi să tușești.", shots=['O2_02']),
 dict(badge="ZIUA 0", t="Ziua zero. Gâtul e iritat, zgâriat, iar seara tusea se pornește din nou.", shots=['O6_02', 'O7_01', 'O9_01']),
 dict(t="Ceai, miere, lămâie. Le-ai încercat pe toate.", shots=['R08_02', 'R08_23']),
 dict(badge="ZIUA 1", t="Ziua unu. O prietenă ți-a dat Respival. Câteva pufuri, direct pe gât.", shots=['O6_03', 'O6_04']),
 dict(t="Răcoarea se simte imediat, și gâtul se mai liniștește.", shots=['O11_02@13', 'O2_05']),
 dict(badge="ZIUA 3", t="Ziua trei. Tusea vine mai rar. Respival alină tusea și iritația gâtului.", shots=['O12_03', 'O15_01@4']),
 dict(badge="ZIUA 7", t="Ziua șapte. Dormi toată noaptea, și dimineața nu te mai trezești tușind.", shots=['O6_05', 'C_s_morning_ok']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. La birou, ședința trece fără nicio criză de tuse.", shots=['C_h_clear']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Ieși afară, în frig, și respiri adânc.", shots=['O2_07', 'C_s_park']),
 dict(t="Respival e un spray oral din plante, de la Novensa. Ușurează respirația, alină tusea și iritația gâtului, și ajută la curățarea mucusului.", shots=['O3_02', 'O10_05']),
 dict(t="Dacă și la tine tusea a rămas după răceală, dă-i treizeci de zile. Apasă pe link și comandă Respival. Plătești la livrare.", shots=['O6_06', 'O4_09']),
])
VOICES['rsp_30_raceala'] = ('Laomedeia', S("A real Romanian woman in her early thirties, an office worker, talking to a colleague she trusts.", "a little embarrassed and fed up when describing the cough, then relieved and upbeat."))
