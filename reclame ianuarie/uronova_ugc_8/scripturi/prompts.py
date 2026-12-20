import os
D = os.path.dirname(os.path.abspath(__file__))
IDS = dict(l.rstrip('\n').split('\t') for l in open(D + '/ids.tsv') if '\t' in l)
G = 'https://images.segmind.com/generations/288ae3cf-f8ab-4923-a426-f05ea3f3d3f2/'
UP = 'https://images.segmind.com/uploads/288ae3cf-f8ab-4923-a426-f05ea3f3d3f2/'
PROD = UP + '414bfa04-6110-4825-993b-b5ae3cc4019d-uro_prod.jpg'
FIXED = {'fa': UP + 'd2df64bb-0da6-421b-ba8e-eb0cc692d0e0-avatar_ana.jpg',
         'fm': G + 'ea2878d278251b939b3f77a12441a8ac.jpeg',
         'fo': G + '8d13720e792e76d766a625b99e6dcbbc.jpeg',
         'sk': G + 'fc6e8e96c89e5872d5b3408da93b951c.jpeg'}
def REF(k):
    if k in FIXED: return FIXED[k]
    if 'ref_' + k in IDS: return G + IDS['ref_' + k] + '.jpeg'
    return None
PH = "Photorealistic candid vertical smartphone UGC still, natural skin texture, realistic Romanian home or setting. "
DESC = {
 'ua': "Romanian woman, 30, short dark brown bob haircut, mustard yellow sweater",
 'fm': "Romanian woman, 40, wavy light brown hair, dark green sweater",
 'uc': "Romanian woman, 55, shoulder-length auburn dyed hair, thin glasses, lilac home robe",
 'fa': "Romanian woman, 50, dark shoulder-length hair, beige cardigan, white top",
 'ue': "Romanian young woman, 24, long straight blonde hair, white puffer jacket",
 'fo': "Romanian woman, 35, long straight dark brown hair in a low ponytail, light blue shirt",
 'ug': "Romanian woman, 52, short silver-blonde hair, elegant navy blouse",
 'uh': "Romanian woman, 30, curly black shoulder-length hair, light summer dress",
}
ST = {k: PH + f"Same person as reference ({v}). " for k, v in DESC.items()}
ST['vz'] = "Cute funny Pixar-style 3D animated film still, vertical, expressive. Same cartoon character as reference (a round soft pink bladder character shaped like a balloon, big expressive eyes, small mouth, tiny arms and legs). "
ST['sk'] = "Cute funny Pixar-style 3D animated still, vertical. Same friendly cartoon skeleton as reference (rounded cartoon bones, big cute eyes, goofy grin, striped pastel sweater, purple shorts). "
ST['k'] = "Photorealistic high-end 3D medical animation still, vertical 9:16, inside the human urinary bladder, soft pink mucosa walls, cinematic rim lighting, dark background, shallow depth of field, no text. "
REFP = {
 'ua': "Photorealistic vertical smartphone portrait, " + DESC['ua'] + ", in her modern Romanian apartment living room, looking at camera, natural skin texture.",
 'uc': "Photorealistic vertical smartphone portrait, " + DESC['uc'] + ", in her Romanian bedroom, warm lamp, looking at camera, natural skin texture.",
 'ue': "Photorealistic vertical smartphone portrait, " + DESC['ue'] + ", in her student apartment, looking at camera, natural skin texture.",
 'ug': "Photorealistic vertical smartphone portrait, " + DESC['ug'] + ", in her bright Romanian living room, looking at camera, natural skin texture.",
 'uh': "Photorealistic vertical smartphone portrait, " + DESC['uh'] + ", on the balcony of a seaside hotel room in summer, looking at camera, natural skin texture.",
 'vz': "Cute funny Pixar-style 3D animated character design, vertical, full body on a plain soft lilac background: a round soft pink bladder character shaped like a balloon, big expressive eyes, small mouth, tiny arms and tiny legs with little sneakers, friendly.",
}
HOLD = (" She firmly holds the small UroNova Forte supplement jar from the second reference image in one hand at chest height, fingers around it, label facing camera, "
        "real small size about 8 cm tall fitting in the palm, never floating, jar identical to the reference.")
TALK = "she talks directly to the camera naturally, small natural head movements and small hand gestures, calm"
P = {
'k_bacteria_wall': ("many small rod-shaped bacteria clinging to the irritated red inner wall of the bladder with tiny hooks, multiplying.", "bacteria crawl and multiply on the wall, slow camera drift"),
'k_bladder_red': ("a translucent female body silhouette with the urinary bladder glowing red and inflamed, burning sensation shown as red heat waves.", "the bladder pulses red, heat waves ripple"),
'k_uva': ("green bearberry leaves with small red berries dissolving into glowing green particles that flow down into a translucent urinary tract.", "glowing green particles stream down into the urinary tract"),
'k_flush': ("a clear stream of water washing bacteria off the pink bladder wall, the wall turning calm and healthy pink.", "the stream washes the bacteria away, the wall calms"),
'k_bladder_calm': ("a translucent female body silhouette with a calm healthy pink urinary bladder glowing softly in blue light, peaceful.", "the calm bladder glows softly, gentle light pulse"),
'vz_fire': ("the bladder character with little flames on it, red-faced, hopping in pain and fanning itself with tiny hands.", "the bladder hops and fans the flames, panicking"),
'vz_run': ("the bladder character sprinting frantically down a hallway toward a bathroom door, sweat drops.", "the bladder runs fast toward the door"),
'vz_full': ("the bladder character overinflated like a huge balloon, crossing its tiny legs, sweating, holding it.", "the bladder wobbles, crosses its legs tighter"),
'vz_cold': ("the bladder character shivering on a snowy bench wearing a tiny scarf, teeth chattering, blue face.", "the bladder shivers, snowflakes fall"),
'vz_happy': ("the bladder character calm, pink and happy, dancing with confetti and a thumbs up.", "the bladder dances happily and gives a thumbs up"),
'vz_beach': ("the bladder character sitting on a beach lounger in a wet little swimsuit, shivering, cloud over its head.", "the bladder shivers, a little cloud rains on it"),
'sk_night': ("the cartoon skeleton in pajamas walking to the bathroom at night half asleep, bumping into the door frame, clock showing 3 AM.", "the skeleton bumps into the door and rubs its skull"),
'sk_sneeze': ("the cartoon skeleton sneezing hugely, then freezing with a panicked face, crossing its legs.", "the skeleton sneezes and freezes, panicked"),
# u1 ua
'ua_pain': ("the woman in the hallway near the bathroom door, wincing in pain, one hand on her lower belly.", "she winces and holds her lower belly"),
'ua_talk1': ("the woman sitting on her sofa talking directly to the camera like a friend, honest serious face.", TALK),
'ua_talk2': ("the woman at her kitchen table leaning toward the camera, serious 'listen to me' expression.", TALK),
'ua_prod': ("the woman in her living room showing a product to the camera, convinced." + HOLD, TALK + ", the jar stays rigid"),
'ua_capsule': ("the woman holding one capsule between her fingers with a big glass of water in her kitchen." + HOLD, "she shows the capsule and takes it with water"),
'ua_relief': ("the woman relaxed on a walk in the park, smiling, carefree.", "she walks and smiles, carefree"),
'ua_prod_smile': ("the woman smiling sincerely at the camera, recommending like to a friend." + HOLD, TALK + ", smiling, the jar stays rigid"),
# u2 fm
'fm_drawer': ("a kitchen drawer full of empty antibiotic boxes and blister packs, the woman's hand pulling it open, frustrated.", "she opens the drawer and sighs"),
'fm_talk1': ("the woman in her living room talking directly to the camera, frustrated but serious.", TALK),
'fm_calendar': ("the woman marking a wall calendar with red X marks on several months, tired.", "she draws another red X on the calendar"),
'fm_talk2': ("the woman leaning toward the camera, serious, explaining.", TALK),
'fm_prod': ("the woman in her living room showing a product to the camera." + HOLD, TALK + ", the jar stays rigid"),
'fm_capsule': ("the woman holding one capsule between her fingers with a glass of water." + HOLD, "she shows the capsule then takes it with water"),
'fm_calm': ("the woman relaxed on the sofa with a cup of tea, smiling, peaceful.", "she sips tea and smiles"),
'fm_prod_smile': ("the woman smiling at the camera, recommending like to a friend." + HOLD, TALK + ", smiling, the jar stays rigid"),
# u3 uc
'uc_clock': ("the woman's bedside table at night, a digital clock showing 3:12, the woman sitting up in bed tired in the dark.", "she sits up and rubs her face, the clock glows"),
'uc_talk1': ("the woman sitting on her bed in the morning talking directly to the camera, tired eyes.", TALK),
'uc_tired': ("the woman yawning in the kitchen in the morning, coffee mug, exhausted after a sleepless night.", "she yawns and rubs her eyes"),
'uc_talk2': ("the woman leaning toward the camera in her bedroom, serious.", TALK),
'uc_prod': ("the woman in her bedroom showing a product to the camera." + HOLD, TALK + ", the jar stays rigid"),
'uc_capsule': ("the woman holding one capsule with a glass of water in the kitchen." + HOLD, "she shows the capsule then takes it with water"),
'uc_sleep': ("the woman sleeping peacefully in bed in the morning light, smiling slightly.", "she sleeps peacefully, curtains move gently"),
'uc_prod_smile': ("the woman smiling at the camera, rested." + HOLD, TALK + ", smiling, the jar stays rigid"),
# u4 fa
'fa_laugh_stop': ("the woman laughing with two friends at a cafe table, then suddenly stopping, worried face.", "she laughs then stops suddenly, worried"),
'fa_talk1': ("the woman at her kitchen table talking directly to the camera, warm but serious.", TALK),
'fa_pads': ("the woman putting a pack of pads into her handbag before leaving the house, resigned.", "she slips the pack into her bag and sighs"),
'fa_talk2': ("the woman leaning toward the camera, serious.", TALK),
'fa_carefree': ("the woman laughing freely with her friends at the cafe, relaxed.", "she laughs freely with friends"),
# u5 ue
'ue_bench': ("the young woman sitting on a cold stone bench in winter in a short skirt and puffer jacket, shivering.", "she shivers and hugs herself"),
'ue_talk1': ("the young woman in her student room talking directly to the camera, honest.", TALK),
'ue_exams': ("the young woman stressed at her desk with piles of books during exams, hand on her lower belly.", "she rubs her forehead and winces"),
'ue_talk2': ("the young woman leaning toward the camera, serious.", TALK),
'ue_prod': ("the young woman in her room showing a product to the camera." + HOLD, TALK + ", the jar stays rigid"),
'ue_capsule': ("the young woman holding one capsule with a big bottle of water at her desk." + HOLD, "she shows the capsule and drinks water"),
'ue_happy': ("the young woman walking happily in the snow with friends, warm clothes, laughing.", "she laughs and walks with friends"),
'ue_prod_smile': ("the young woman smiling at the camera." + HOLD, TALK + ", smiling, the jar stays rigid"),
# u6 fo
'fo_busy': ("the woman juggling a phone call, laptop and a child's backpack at home, an untouched full water bottle on the table.", "she talks on the phone and types, rushed"),
'fo_talk1': ("the woman at her desk talking directly to the camera like a friend.", TALK),
'fo_hold': ("the woman in a meeting crossing her legs uncomfortably, glancing at the clock.", "she shifts uncomfortably and looks at the clock"),
'fo_talk2': ("the woman leaning toward the camera at her desk, serious.", TALK),
'fo_prod': ("the woman at her desk showing a product to the camera." + HOLD, TALK + ", the jar stays rigid"),
'fo_capsule': ("the woman holding one capsule with a glass of water at her desk." + HOLD, "she shows the capsule and takes it with water"),
'fo_kids': ("the woman playing happily with her child in the living room, relaxed.", "she laughs and plays with the child"),
'fo_prod_smile': ("the woman smiling at the camera." + HOLD, TALK + ", smiling, the jar stays rigid"),
# u7 ug
'ug_hot': ("the woman fanning herself with her hand, flushed with a hot flash, then standing up hurriedly.", "she fans herself and stands up quickly"),
'ug_talk1': ("the woman in her living room talking directly to the camera, elegant and honest.", TALK),
'ug_doctor_papers': ("the woman at the table looking at a pile of lab test papers and prescriptions, sighing.", "she flips the papers and sighs"),
'ug_talk2': ("the woman leaning toward the camera, serious.", TALK),
'ug_prod': ("the woman in her living room showing a product to the camera." + HOLD, TALK + ", the jar stays rigid"),
'ug_capsule': ("the woman holding one capsule with a glass of water." + HOLD, "she shows the capsule and takes it with water"),
'ug_confident': ("the woman walking confidently in the city, smiling, elegant.", "she walks confidently and smiles"),
'ug_prod_smile': ("the woman smiling at the camera." + HOLD, TALK + ", smiling, the jar stays rigid"),
# u8 uh
'uh_pool': ("the woman getting out of a hotel swimming pool in a swimsuit, then sitting on a lounger in her wet swimsuit, sunny.", "she climbs out of the pool and sits down"),
'uh_talk1': ("the woman on the hotel balcony in a summer dress talking directly to the camera.", TALK),
'uh_pharmacy': ("the woman at a seaside pharmacy counter on vacation, wincing, hand on lower belly.", "she waits at the counter, wincing"),
'uh_talk2': ("the woman leaning toward the camera on the balcony, serious.", TALK),
'uh_prod': ("the woman on the balcony showing a product to the camera." + HOLD, TALK + ", the jar stays rigid"),
'uh_capsule': ("the woman holding one capsule with a bottle of water on the balcony." + HOLD, "she shows the capsule and drinks water"),
'uh_beach_happy': ("the woman laughing on the beach at sunset, carefree.", "she walks on the beach and laughs"),
'uh_prod_smile': ("the woman smiling at the camera on the balcony." + HOLD, TALK + ", smiling, the jar stays rigid"),
}
P['fa_prod'] = ("the woman in her kitchen showing a product to the camera, convinced." + HOLD, TALK + ", the jar stays rigid")
P['fa_capsule'] = ("the woman holding one capsule with a glass of water at the kitchen table." + HOLD, "she shows the capsule and takes it with water")
P['fa_prod_smile'] = ("the woman smiling sincerely at the camera in her kitchen." + HOLD, TALK + ", smiling, the jar stays rigid")
def img_params(name):
    k = name.split('_')[0]
    refs = [REF(k)] if REF(k) else []
    if HOLD in P[name][0]: refs = refs + [PROD]
    st = ST.get(k, ST['k'])
    return {"prompt": st + P[name][0] + " No text, no captions.", "image_urls": refs, "aspect_ratio": "9:16"}
