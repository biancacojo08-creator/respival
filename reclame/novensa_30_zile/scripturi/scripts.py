# Diabexum Forte / Prosta Complex / NovoKids Somn Liniștit — format "30 de zile", hook-uri tari, cadre care arată exact ce spune vocea.
# Cadre: lib/<id> (video-urile urcate azi R.. + UGC-uri vechi cu produsul în mână) și C_<nume> (clipurile noastre generate). '@x' = de la secunda x.
KW = ['zi', 'sear', 'noapt', 'zahăr', 'glicemi', 'dulce', 'frigider', 'pofta', 'pofte', 'energie', 'diabexum', 'prosta', 'complex', 'toalet', 'baie', 'pipi',
      'jet', 'prostat', 'soți', 'pern', 'novokids', 'linguriț', 'tei', 'pasiunii', 'miere', 'doarme', 'adoarme', 'dormi', 'obosit', 'link', 'livrar', 'novensa',
      'zero', 'unu', 'trei', 'șapte', 'paisprezece', 'treizeci', 'plante', 'analize', 'celul', 'liniș', 'discret']
CTA = "COMANDĂ ACUM · PLATA LA LIVRARE"
def S(persona, mood=''):
    return ("Native Romanian speaker born and raised in Romania, authentic everyday Romanian accent and intonation, absolutely no foreign accent. "
            + persona + " Natural and conversational, " + mood + " Not an announcer, not a TV commercial. "
            "Relaxed pace around 135 words per minute, natural Romanian rhythm, short natural pauses between sentences.")
V = {}; VOICES = {}

# ================= DIABEXUM FORTE =================
VOICES['d30_frigider'] = ('Pulcherrima', S("A real Romanian woman in her mid fifties, talking frankly to a friend about her evenings and her sugar levels.", "a bit guilty and tired at the start, then relieved and warm."))
V['d30_frigider'] = dict(hook="MĂNÂNCI NOAPTEA DIN FRIGIDER?\\NNU E FOAME. E ZAHĂRUL.", hook_t=4.2, cta=CTA, segs=[
 dict(t="Mănânci noaptea din frigider? Nu e foame. E zahărul. Uite ce se întâmplă dacă iei asta treizeci de zile.", shots=['R11_02', 'C_d_fridge', 'R12_01']),
 dict(badge="ZIUA 0", t="Ziua zero. E unsprezece seara. Ai mâncat la cină, și totuși te ridici și deschizi frigiderul.", shots=['R12_05', 'C_d_night', 'R12_07']),
 dict(t="Zahărul urcă repede, apoi coboară brusc. Și corpul îți cere iar dulce.", shots=['R18_03', 'C_d_vessel']),
 dict(t="Dimineața te trezești obosită, cu gura uscată, și la analize glicemia e iar mare.", shots=['C_d_yawn', 'R18_08', 'C_d_doctor']),
 dict(t="Ai încercat să renunți la dulce. Rezişti două zile, apoi cedezi la prima prăjitură.", shots=['C_d_vitrine', 'C_d_cake', 'R18_01']),
 dict(badge="ZIUA 1", t="Ziua unu. Începi Diabexum Forte, în fiecare zi, cum scrie pe cutie.", shots=['diadiaoscileaza_00@9', 'C_d_capsule']),
 dict(t="E un supliment din plante, de la Novensa, care susține echilibrul glicemic și metabolic.", shots=['diadia2luni_00@13', 'C_d_cell_open']),
 dict(badge="ZIUA 7", t="Ziua șapte. Poftele de seară nu mai sunt atât de puternice. Frigiderul rămâne închis.", shots=['C_d_tea_fade', 'R12_08']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. După masă nu mai pici pe canapea. Ai energie să ieși cu nepoții.", shots=['C_d_football', 'R20_13']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Te simți mai ușoară, mai plină de energie, și poftele sunt sub control.", shots=['C_d_mirror', 'diadiaignori_00@11']),
 dict(t="Tratamentul de la medic nu se întrerupe. Dar ca sprijin natural, în fiecare zi, merită să-i dai treizeci de zile.", shots=['diadianuignora_00@18', 'C_d_lunch']),
 dict(t="Apasă pe link și comandă Diabexum Forte. Plătești la livrare.", shots=['diadiapofte_01@0', 'C_d_courier']),
])
VOICES['d30_glicemie'] = ('Schedar', S("A real Romanian man around sixty, a retired engineer, explaining simply to a neighbour what he learned about blood sugar.", "worried and serious at first, then calm and optimistic."))
V['d30_glicemie'] = dict(hook="GLICEMIA MARE DIMINEAȚA,\\NDEȘI N-AI MÂNCAT NIMIC?", hook_t=4.2, cta=CTA, segs=[
 dict(t="Glicemia e mare dimineața, deși n-ai mâncat nimic de aseară? Uite ce se întâmplă în corpul tău. Și ce se schimbă în treizeci de zile.", shots=['C_d_face', 'R18_08', 'R18_09']),
 dict(t="Zahărul din sânge trebuie să intre în celule, ca să-ți dea energie. Insulina e cheia care le deschide.", shots=['C_d_cell_closed', 'R18_06', 'C_d_cell_open']),
 dict(t="Dar când celulele nu mai răspund bine, zahărul rămâne în sânge. Celulele flămânzesc, și tu te simți mereu obosit.", shots=['C_d_cells_hungry', 'C_d_vessel', 'R20_01']),
 dict(badge="ZIUA 0", t="Ziua zero. Analizele ies iar proaste. Medicul îți spune să ai grijă la ce mănânci.", shots=['C_d_doctor', 'R18_17', 'R18_14']),
 dict(t="Tu deja ai grijă. Ai renunțat la pâine albă, la prăjituri. Și totuși, cifrele urcă.", shots=['R18_02', 'C_d_tried', 'R18_03']),
 dict(badge="ZIUA 1", t="Ziua unu. Începi Diabexum Forte. În fiecare zi, cum scrie pe cutie.", shots=['C_d_capsule', 'diadianuignora_00@18']),
 dict(t="E un supliment din plante, de la Novensa, care susține echilibrul glicemic și metabolismul normal al glucozei.", shots=['C_d_flow', 'R18_35', 'R18_42']),
 dict(badge="ZIUA 7", t="Ziua șapte. Nu mai ai somnul acela greu după prânz.", shots=['C_d_lunch', 'C_d_table_bg']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. Te ridici din pat mai ușor, și ai chef de o plimbare.", shots=['C_d_mirror', 'R18_12']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Mergi la control mai liniștit decât oricând.", shots=['R18_18', 'diadia2luni_00@20']),
 dict(t="Tratamentul de la medic nu se întrerupe. Diabexum Forte e un sprijin natural, în fiecare zi.", shots=['diadiaoscileaza_00@9', 'diadiaignori_00@21']),
 dict(t="Apasă pe link și comandă Diabexum Forte. Plătești la livrare.", shots=['diadiapofte_01@0', 'C_d_courier']),
])
VOICES['d30_zile'] = ('Kore', S("A real Romanian woman in her early sixties, a grandmother, telling her friend over coffee what changed for her.", "a bit amused and honest at the start, then proud and warm."))
V['d30_zile'] = dict(hook="CE SE ÎNTÂMPLĂ DACĂ IEI\\NASTA 30 DE ZILE?", hook_t=4.2, cta=CTA, segs=[
 dict(t="Ce se întâmplă cu glicemia ta dacă iei asta, în fiecare zi, timp de treizeci de zile? Hai să-ți arăt. Zi cu zi.", shots=['diadia2luni_00@13', 'C_d_capsule', 'R18_37']),
 dict(badge="ZIUA 0", t="Ziua zero. Îți vine să dormi după fiecare masă, și pofta de dulce nu te lasă.", shots=['C_d_yawn', 'R12_06', 'R12_07']),
 dict(t="Cureaua strânge tot mai tare, iar la analize glicemia oscilează.", shots=['C_d_belt', 'R18_03']),
 dict(t="Ai citit despre ceaiuri, scorțișoară, oțet de mere. Ai încercat câte ceva, fără să vezi o schimbare reală.", shots=['R18_42', 'R18_41', 'C_d_tea_fade']),
 dict(badge="ZIUA 1", t="Ziua unu. Începi Diabexum Forte, cu micul dejun.", shots=['diadiaoscileaza_00@9', 'R18_57']),
 dict(t="Plantele din Diabexum Forte susțin echilibrul glicemic și un metabolism normal.", shots=['C_d_cell_open', 'C_d_flow']),
 dict(badge="ZIUA 3", t="Ziua trei. Pofta de dulce de după masă e mai mică.", shots=['C_d_vitrine', 'R17_00']),
 dict(badge="ZIUA 7", t="Ziua șapte. Te ridici de la masă fără greutatea aceea în corp.", shots=['C_d_lunch', 'C_d_table_bg']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. Ai energie toată ziua. Te joci cu nepoții, fără să cauți canapeaua.", shots=['C_d_football', 'R20_13']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Te simți mai ușoară, mai stăpână pe pofte, și mergi la control mai liniștită.", shots=['C_d_mirror', 'R18_18']),
 dict(t="Diabexum Forte e de la Novensa, fabricat în România. Nu înlocuiește tratamentul, dar e un sprijin natural în fiecare zi.", shots=['diadiaignori_00@11', 'diadianuignora_00@18']),
 dict(t="Apasă pe link și comandă Diabexum Forte. Plătești la livrare.", shots=['diadiapofte_01@0', 'C_d_courier']),
])

# ================= PROSTA COMPLEX =================
VOICES['p30_noapte'] = ('Alnilam', S("A real Romanian man in his mid sixties from a small town, talking honestly to a friend about his nights.", "tired and a bit embarrassed at the start, then relieved and content."))
V['p30_noapte'] = dict(hook="TE TREZEȘTI DE 4 ORI\\NPE NOAPTE SĂ FACI PIPI?", hook_t=4.2, cta=CTA, segs=[
 dict(t="Te trezești de patru ori pe noapte să faci pipi? Uite ce se schimbă dacă iei asta treizeci de zile.", shots=['C_n_clock', 'proV01_00@0', 'C_n_slippers']),
 dict(badge="ZIUA 0", t="Ziua zero. Te culci la zece. La unu, prima dată la baie. La trei, a doua oară.", shots=['C_n_door', 'C_s_bath', 'R15_02']),
 dict(t="Te întorci în pat și nu mai adormi. Te uiți în tavan până se luminează.", shots=['R15_01', 'C_n_glass']),
 dict(t="Ziua, la drum, cauți o toaletă la fiecare benzinărie.", shots=['C_n_drive', 'proV03_00@0']),
 dict(t="Iar jetul e tot mai slab. Stai și aștepți. Și tot simți că n-ai terminat.", shots=['C_n_hose', 'C_p_flow']),
 dict(t="Prostata, glanda cât o nucă de sub vezică, se mărește cu anii și apasă pe canal.", shots=['C_p_prob', 'C_n_xray']),
 dict(badge="ZIUA 1", t="Ziua unu. Prima doză de Prosta Complex. Zece mililitri dimineața, zece seara.", shots=['C_n_drops', 'proV07_00@14']),
 dict(t="Palmier pitic, urzică și semințe de dovleac. Plante care susțin sănătatea prostatei și funcția urinară.", shots=['C_p_ingr', 'proV01_00@6']),
 dict(badge="ZIUA 7", t="Ziua șapte. Te mai trezești o dată. Dar adormi la loc imediat.", shots=['C_n_sleep', 'C_s_pillow']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. Pleci la pescuit dimineața devreme, fără grija toaletei.", shots=['C_n_fish_early', 'C_n_fish_happy']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Dormi toată noaptea, și te trezești odihnit.", shots=['C_n_window', 'proV09_00@14']),
 dict(t="Prosta Complex e un supliment lichid din plante, de la Novensa, fabricat în România.", shots=['proV08_00@6', 'proV02_00@10']),
 dict(t="Apasă pe link și comandă Prosta Complex. Plătești la livrare, colet discret.", shots=['proV06_00@10', 'C_n_courier']),
])
VOICES['p30_sotia'] = ('Rasalgethi', S("A real Romanian man around sixty, telling in first person, a little ashamed, how his night problem pushed his wife out of the bedroom.", "honest and slightly ashamed at the start, then warm, with a smile at the end."))
V['p30_sotia'] = dict(hook="SOȚIA DOARME ÎN ALTĂ CAMERĂ.\\NDIN CAUZA PROSTATEI MELE.", hook_t=4.4, cta=CTA, segs=[
 dict(t="Soția doarme în altă cameră. Din cauza prostatei mele. Așa a început. Uite ce s-a schimbat în treizeci de zile.", shots=['C_n_wife_leave', 'C_n_wife_pillow', 'R15_01']),
 dict(t="Mă trezeam de trei, patru ori pe noapte. Aprindeam lumina, trânteam ușa de la baie. Și o trezeam și pe ea.", shots=['C_s_light', 'C_s_bath', 'C_n_door']),
 dict(t="Într-o seară și-a luat perna și a zis: așa nu mai pot dormi.", shots=['C_s_pillow', 'C_s_worried']),
 dict(badge="ZIUA 0", t="Ziua zero. Dimineața, la micul dejun, aproape că nu ne mai vorbeam.", shots=['C_s_breakfast', 'C_s_shrug']),
 dict(t="În mașină, la fiecare drum mai lung, o rugam să oprim. Se uita la mine cu milă.", shots=['C_s_car', 'C_s_map']),
 dict(t="Ea a găsit Prosta Complex. L-a comandat fără să-mi spună.", shots=['C_s_phone', 'C_s_courier']),
 dict(badge="ZIUA 1", t="Ziua unu. Zece mililitri dimineața, zece seara. Palmier pitic, urzică, semințe de dovleac.", shots=['C_s_drops', 'C_p_ingr']),
 dict(badge="ZIUA 7", t="Ziua șapte. Mă trezeam o singură dată. Și mă întorceam în pat în liniște.", shots=['C_s_night', 'C_s_sleep']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. Am mers la teatru. Două ore, fără să ies o dată.", shots=['C_s_theatre', 'C_s_watch']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Ea și-a adus perna înapoi.", shots=['C_s_smile', 'C_s_sofa']),
 dict(t="Prosta Complex susține sănătatea prostatei și funcția urinară. E un supliment lichid din plante, de la Novensa.", shots=['proV05_00@8', 'proV04_00@10']),
 dict(t="Dacă și voi dormiți separat din cauza asta, apasă pe link și comandă. Plătești la livrare, colet discret.", shots=['proV06_00@10', 'C_s_picnic']),
])
VOICES['p30_zile'] = ('Sadaltager', S("A real Romanian truck driver in his mid fifties, plain-spoken, telling a colleague at a truck stop what changed.", "rough and tired at the start, then relieved and upbeat."))
V['p30_zile'] = dict(hook="CE SE ÎNTÂMPLĂ CU PROSTATA\\NDACĂ IEI ASTA 30 DE ZILE?", hook_t=4.4, cta=CTA, segs=[
 dict(t="Ce se întâmplă cu prostata ta dacă iei asta, zece mililitri dimineața și seara, timp de treizeci de zile? Hai să-ți arăt. Zi cu zi.", shots=['proV07_00@4', 'C_p_drops', 'C_t_hold']),
 dict(badge="ZIUA 0", t="Ziua zero. Ești șofer. Patru sute de kilometri pe zi. Și oprești la fiecare parcare.", shots=['C_t_wheel', 'C_t_highway', 'C_t_gps']),
 dict(t="Noaptea, în cabină, te trezești de trei ori.", shots=['C_t_cab', 'C_t_door']),
 dict(t="Jetul e slab, și după ce termini, tot simți presiune.", shots=['C_t_hose', 'C_p_bladder']),
 dict(t="Prostata mărită strânge canalul, ca un furtun pe care calci.", shots=['C_t_xray', 'C_s_hose']),
 dict(t="Ai încercat ceaiuri de la plafar. Ajută puțin. Apoi totul revine.", shots=['C_t_tea', 'C_n_plafar']),
 dict(badge="ZIUA 1", t="Ziua unu. Prima doză de Prosta Complex, în paharul cu apă, în cabină.", shots=['C_t_drops', 'proV03_00@10']),
 dict(t="Palmierul pitic, urzica și dovleacul susțin sănătatea prostatei și o funcție urinară normală.", shots=['C_t_xray_sol', 'proV02_00@6']),
 dict(badge="ZIUA 7", t="Ziua șapte. Faci o oprire mai puțin pe zi.", shots=['C_t_map', 'C_t_dispatch']),
 dict(badge="ZIUA 14", t="Ziua paisprezece. Dormi în cabină o noapte întreagă.", shots=['C_t_seat', 'C_t_sunset']),
 dict(badge="ZIUA 30", t="Ziua treizeci. Ajungi acasă, și ai chef de familie, nu doar de somn.", shots=['C_t_hug', 'C_t_phone']),
 dict(t="Prosta Complex e un supliment lichid din plante, de la Novensa, fabricat în România.", shots=['proV08_00@10', 'proV10_00@6']),
 dict(t="Apasă pe link și comandă Prosta Complex. Plătești la livrare, colet discret.", shots=['proV04_00@20', 'C_t_courier']),
])

# ================= NOVOKIDS SOMN LINIȘTIT =================
VOICES['k30_ora'] = ('Leda', S("A real Romanian mom in her early thirties, talking to another mom at the playground, a bit tired but warm.", "exhausted and a little exasperated at the start, then relieved and smiling."))
V['k30_ora'] = dict(hook="E 23:47 ȘI COPILUL TĂU\\NÎNCĂ NU DOARME?", hook_t=4.2, cta=CTA, segs=[
 dict(t="E unsprezece și patruzeci și șapte. Și copilul tău încă nu doarme? Uite ce se schimbă dacă îi dai treizeci de seri o linguriță din asta.", shots=['kidV1_00@0', 'R14_00@0']),
 dict(badge="SEARA 0", t="Seara zero. Pijamaua e pe el, lumina e stinsă. Dar el sare în pat, cere apă, cere încă o poveste.", shots=['R13_05', 'R13_04', 'R13_06']),
 dict(t="Tu ești terminată. Ai muncit toată ziua, și mai ai vase, haine, iar mâine devreme la birou.", shots=['R13_09', 'R23_08', 'R24_37']),
 dict(t="La două noaptea se trezește iar. Și o iei de la capăt.", shots=['R14_00@6', 'R24_18']),
 dict(t="Ai încercat de toate. Fără ecrane, ceai, program fix. Merge o seară, două.", shots=['R24_33', 'R23_12']),
 dict(badge="SEARA 1", t="Seara unu. O linguriță de NovoKids Somn Liniștit, cu jumătate de oră înainte de culcare.", shots=['kidV2_00@6', 'kidA4_00@10']),
 dict(t="E un sirop din plante: tei, floarea pasiunii și miere. Fără coloranți, cu un gust pe care copiii îl iau singuri.", shots=['kidV5_00@10', 'kidV3_00@8']),
 dict(badge="SEARA 3", t="Seara trei. Se liniștește mai repede. Povestea se termină, și el deja doarme.", shots=['kidA5_00@10', 'R13_10']),
 dict(badge="SEARA 7", t="Seara șapte. Nu se mai trezește la două. Dormiți toată noaptea, toți.", shots=['R14_01', 'R23_22']),
 dict(badge="SEARA 14", t="Seara paisprezece. Dimineața se trezește odihnit, și pleacă vesel la grădiniță.", shots=['kidV4_00@10', 'R23_19']),
 dict(badge="SEARA 30", t="Seara treizeci. Ai iar serile tale. O carte, un ceai, liniște în casă.", shots=['R23_23', 'R23_21']),
 dict(t="NovoKids Somn Liniștit e de la Novensa, făcut în România. Ajută la relaxarea naturală a copilului, seară de seară.", shots=['kidA1_00@20', 'kidA3_00@14']),
 dict(t="Apasă pe link și comandă NovoKids Somn Liniștit. Plătești la livrare.", shots=['kidV1_00@22', 'kidV3_00@20']),
])
VOICES['k30_obosita'] = ('Erinome', S("A real Romanian working mom in her mid thirties, honest and a bit self-ironic, talking to a close friend.", "drained and self-ironic at the start, then lighter and happy."))
V['k30_obosita'] = dict(hook="DORMI 4 ORE PE NOAPTE\\NDIN CAUZA COPILULUI?", hook_t=4.2, cta=CTA, segs=[
 dict(t="Dormi patru ore pe noapte din cauza copilului? Și te miri de ce ești mereu obosită? Uite ce se schimbă în treizeci de seri.", shots=['R24_37', 'R24_01', 'kidA1_00@0']),
 dict(t="Toată lumea îți spune că arăți obosită. Că trebuie să te odihnești mai mult.", shots=['R24_27', 'R24_26', 'R24_35']),
 dict(t="Dar cum să te odihnești, când copilul nu adoarme înainte de miezul nopții?", shots=['R14_00@0', 'R13_03']),
 dict(badge="SEARA 0", t="Seara zero. Îl culci la nouă. La zece încă se joacă. La unsprezece plânge.", shots=['R13_00', 'R13_06', 'R13_05']),
 dict(t="Tu adormi pe canapea, cu el în brațe, îmbrăcată.", shots=['R13_10', 'R13_09']),
 dict(t="A doua zi, la birou, abia îți ții ochii deschiși.", shots=['R23_10', 'R23_09']),
 dict(badge="SEARA 1", t="Seara unu. O prietenă ți-a zis de NovoKids Somn Liniștit. O linguriță seara, înainte de culcare.", shots=['kidA3_00@6', 'kidV2_00@14']),
 dict(t="Tei, floarea pasiunii, miere. Plante pe care le știm de la bunici, într-un sirop pentru copii.", shots=['kidV5_00@4', 'kidA5_00@14']),
 dict(badge="SEARA 7", t="Seara șapte. Adoarme la nouă și jumătate. Tu ai, în sfârșit, o oră doar pentru tine.", shots=['R23_22', 'R23_23']),
 dict(badge="SEARA 14", t="Seara paisprezece. Dormi șapte ore. Te trezești înaintea alarmei.", shots=['R23_19', 'R24_52']),
 dict(badge="SEARA 30", t="Seara treizeci. Colegii te întreabă ce ai schimbat.", shots=['R24_48', 'R14_01']),
 dict(t="NovoKids Somn Liniștit, de la Novensa. Susține relaxarea și un somn liniștit, natural.", shots=['kidA1_00@20', 'kidV4_00@16']),
 dict(t="Apasă pe link și comandă. Plătești la livrare. Și diseară, dormiți amândoi.", shots=['kidV1_00@22', 'kidV3_00@20']),
])
VOICES['k30_zile'] = ('Zephyr', S("A real Romanian mom of a four year old, late twenties, cheerful and down to earth, talking straight to the camera like a friend.", "a bit overwhelmed at the start, then relieved, bright and warm."))
V['k30_zile'] = dict(hook="CE SE ÎNTÂMPLĂ DACĂ ÎI DAI\\N30 DE SERI O LINGURIȚĂ DIN ASTA?", hook_t=4.4, cta=CTA, segs=[
 dict(t="Ce se întâmplă dacă îi dai copilului tău, treizeci de seri la rând, o linguriță din siropul ăsta? Hai să-ți arăt. Seară de seară.", shots=['kidV2_00@6', 'R13_04', 'kidA4_00@4']),
 dict(badge="SEARA 0", t="Seara zero. E zece, și el încă aleargă prin casă.", shots=['R13_06', 'R13_03']),
 dict(t="E agitat, plânge din nimic, și nu vrea în pat.", shots=['R13_05', 'R13_00']),
 dict(t="Tu ești la capătul puterilor. Simți că nu mai faci față.", shots=['R24_15', 'R13_09']),
 dict(badge="SEARA 1", t="Seara unu. Prima linguriță de NovoKids Somn Liniștit, după baie.", shots=['kidV1_00@10', 'kidA3_00@14']),
 dict(t="Teiul și floarea pasiunii ajută la relaxare. Mierea îl face dulce, așa că îl ia singur din linguriță.", shots=['kidV5_00@10', 'kidA5_00@10']),
 dict(badge="SEARA 3", t="Seara trei. Se așază mai repede în pat. Mai cere o poveste, dar adoarme la jumătatea ei.", shots=['R13_10', 'kidV4_00@6']),
 dict(badge="SEARA 7", t="Seara șapte. Nu mai e nevoie să stai lângă el o oră, până adoarme.", shots=['R14_01', 'R23_22']),
 dict(badge="SEARA 14", t="Seara paisprezece. Dimineața nu mai e luptă. Se trezește odihnit, și mănâncă tot.", shots=['kidA4_00@20', 'R23_19']),
 dict(badge="SEARA 30", t="Seara treizeci. Casa e liniștită la nouă și jumătate. Și tu ai, în sfârșit, timp de tine.", shots=['R23_23', 'R23_25']),
 dict(t="NovoKids Somn Liniștit e de la Novensa, fără coloranți, făcut în România.", shots=['kidA1_00@20', 'kidV3_00@10']),
 dict(t="Apasă pe link și comandă. Plătești la livrare.", shots=['kidV1_00@22', 'kidV3_00@20']),
])
