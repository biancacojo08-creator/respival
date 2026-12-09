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
