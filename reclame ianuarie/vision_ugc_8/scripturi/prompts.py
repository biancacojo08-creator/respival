import os
D = os.path.dirname(os.path.abspath(__file__))
IDS = dict(l.rstrip('\n').split('\t') for l in open(D + '/ids.tsv') if '\t' in l)
G = 'https://images.segmind.com/generations/288ae3cf-f8ab-4923-a426-f05ea3f3d3f2/'
UP = 'https://images.segmind.com/uploads/288ae3cf-f8ab-4923-a426-f05ea3f3d3f2/'
PROD = UP + '20cdb3ff-8eda-4cb7-aae3-e26f66f20a00-vision_prod2.jpg'
FIXED = {'fa': UP + 'd2df64bb-0da6-421b-ba8e-eb0cc692d0e0-avatar_ana.jpg',
         'md': UP + '7061dd96-1b5f-45c0-ab98-7017a655c2cf-avatar_barbat_ref.jpg',
         'sk': G + 'fc6e8e96c89e5872d5b3408da93b951c.jpeg'}
def REF(k):
    if k in FIXED: return FIXED[k]
    if 'ref_' + k in IDS: return G + IDS['ref_' + k] + '.jpeg'
    return None
PH = "Photorealistic candid vertical smartphone UGC still, natural skin texture, realistic Romanian home or setting. "
DESC = {
 'fo': "Romanian woman, 35, long straight dark brown hair in a low ponytail, light blue shirt",
 'fa': "Romanian woman, 50, dark shoulder-length hair, beige cardigan, white top",
 'fm': "Romanian woman, 40, wavy light brown hair, dark green sweater",
 'fb': "Romanian grandmother, 66, short grey curly hair, burgundy knitted cardigan",
 'ms': "Romanian man, 50, short greying dark hair, stubble, dark fleece jacket",
 'mi': "Romanian man, 44, short brown hair, short beard, navy hoodie",
 'mw': "Romanian man, 55, weathered face, grey moustache, orange work jacket with reflective stripes",
 'md': "Romanian man, about 60, short grey hair, blue checkered shirt",
}
ST = {k: PH + f"Same person as reference ({v}). " for k, v in DESC.items()}
ST['ey'] = "Cute funny Pixar-style 3D animated film still, vertical, expressive. Same cartoon character as reference (a round white eyeball with a big blue iris, expressive eyelids and eyebrows, tiny arms and legs). "
ST['sk'] = "Cute funny Pixar-style 3D animated still, vertical. Same friendly cartoon skeleton as reference (rounded cartoon bones, big cute eyes, goofy grin, striped pastel sweater, purple shorts). "
ST['k'] = "Photorealistic high-end 3D medical animation still, vertical 9:16, macro of the human eye, cinematic rim lighting, dark background, shallow depth of field, no text. "
REFP = {
 'fo': "Photorealistic vertical smartphone portrait, " + DESC['fo'] + ", sitting at her office desk, natural light, looking at camera, natural skin texture.",
 'fm': "Photorealistic vertical smartphone portrait, " + DESC['fm'] + ", in her Romanian apartment living room, looking at camera, natural skin texture.",
 'fb': "Photorealistic vertical smartphone portrait, " + DESC['fb'] + ", in her cozy Romanian kitchen with lace curtains, warm kind face, looking at camera, natural skin texture.",
 'ms': "Photorealistic vertical smartphone portrait, " + DESC['ms'] + ", sitting in the driver's seat of his car, looking at camera, natural skin texture.",
 'mi': "Photorealistic vertical smartphone portrait, " + DESC['mi'] + ", at a home office desk with two monitors, looking at camera, natural skin texture.",
 'mw': "Photorealistic vertical smartphone portrait, " + DESC['mw'] + ", in the hallway of his Romanian apartment after work, looking at camera, natural skin texture.",
 'ey': "Cute funny Pixar-style 3D animated character design, vertical, full body on a plain soft blue background: a round white eyeball character with a big blue iris, expressive eyelids and eyebrows, tiny arms and tiny legs with little sneakers, friendly.",
}
HOLD = (" The person firmly holds the small Vision Elite+ supplement jar from the second reference image in one hand at chest height, fingers around it, label facing camera, "
        "real small size about 8 cm tall fitting in the palm, never floating, jar identical to the reference.")
P = {
# ---- shared 3D medical ----
'k_eye_dry': ("extreme macro of a dry tired human eye, dull cracked tear film on the cornea, thin red blood vessels on the white, irritated.", "slow camera drift across the dry eye surface, the eye blinks slowly"),
'k_eye_red': ("extreme macro of a bloodshot watery human eye, many red veins, irritated, a tear forming.", "the red eye blinks, a tear rolls, slight camera drift"),
'k_carrot_vitA': ("fresh orange carrots dissolving into glowing orange beta-carotene particles that flow like a stream toward a big human eye in the dark.", "glowing orange particles stream into the eye, the iris lights up"),
'k_retina_glow': ("inside the human eye, the retina at the back lighting up with warm golden glowing cells being nourished, beautiful.", "golden light spreads across the retina, cells sparkle"),
'k_eye_clear': ("extreme macro of a healthy bright clear moist human eye, white sclera, vivid iris, glossy tear film, fresh.", "the clear eye opens wide and blinks, light glints"),
'k_night_glare': ("driver's point of view at night through a car windshield, oncoming headlights blurred into huge starbursts and halos, glare, hard to see the road.", "oncoming headlights approach, halos flare across the windshield"),
'k_night_clear': ("driver's point of view at night through a car windshield, crisp sharp road, clear headlights without halos, lane markings sharp.", "the car drives smoothly forward on a clear sharp night road"),
'k_blur_screen': ("point of view of a laptop screen with spreadsheet text that is blurry and doubled, office at evening.", "the text on the screen wobbles in and out of blur"),
# ---- Pixar ----
'ey_tired': ("the eyeball character sits exhausted in a dark bedroom staring at a giant glowing phone, red veins on its white, heavy drooping eyelids, 2 AM.", "the eyeball yawns and its eyelids droop, phone light flickers"),
'ey_sand': ("the eyeball character grimacing while a cartoon sandstorm of tiny grains hits it, it rubs itself with tiny hands.", "sand blows over the eyeball, it rubs itself and grimaces"),
'ey_itch': ("the eyeball character red and watery, frantically scratching itself with both tiny hands, funny.", "the eyeball scratches itself frantically, tears fly"),
'ey_carrot': ("the eyeball character happily munching a giant carrot, orange sparkles around it, its iris glowing.", "the eyeball bites the carrot happily and starts to glow"),
'ey_happy': ("the eyeball character bright, white and shiny, dancing happily with a thumbs up, confetti.", "the eyeball dances happily and gives a thumbs up"),
'ey_glare': ("the eyeball character driving a tiny cartoon car at night, blinded by huge oncoming headlights, squinting hard.", "huge headlights flash, the eyeball squints and covers itself with a tiny hand"),
'sk_screen': ("the cartoon skeleton slumped in front of a glowing laptop at night, eyes red and droopy, many empty coffee cups.", "the skeleton rubs its eyes and slumps lower"),
'sk_book': ("the cartoon skeleton holding a book as far away as its arms allow, squinting hard at the tiny letters.", "the skeleton stretches its arms further, squinting"),
'sk_phone_far': ("the cartoon skeleton with comically stretched long arms holding a phone very far away, squinting, funny.", "its arms stretch even longer, it squints at the phone"),
# ---- v1 fo office ----
'fo_rub_desk': ("the woman at her office desk at evening rubbing her burning eyes with both hands, laptop glowing.", "she rubs her eyes and squeezes them shut"),
'fo_talk_desk': ("the woman at her office desk talking directly to the camera like a friend, tired eyes.", "she talks to the camera naturally with small hand gestures"),
'fo_screens_night': ("empty dark office at night, only the woman still at her desk lit by the monitor, eyes half closed.", "she blinks heavily, the monitor light flickers"),
'fo_talk_serious': ("the woman leaning toward the camera at her desk, serious 'listen to me' expression.", "she leans in and talks seriously"),
'fo_stare_screen': ("close-up of the woman staring at her monitor without blinking, reflection of the screen on her eyes.", "she stares at the screen, barely blinking"),
'fo_prod': ("the woman at her office desk showing a product to the camera, convinced." + HOLD, "she lifts the jar slightly toward the camera and talks, the jar stays rigid and unchanged"),
'fo_capsule': ("the woman at her desk holding one orange capsule between her fingers, a glass of water next to the laptop." + HOLD, "she shows the capsule and puts it in her mouth, drinks water"),
'fo_work_relaxed': ("the woman working on her laptop in the evening, relaxed, fresh eyes, smiling slightly.", "she types relaxed and smiles at the screen"),
'fo_prod_smile': ("the woman smiling sincerely at the camera, recommending like to a friend." + HOLD, "she smiles and nods, the jar stays rigid"),
# ---- v2 fa Ana ----
'fa_wake_bed': ("the woman waking up in bed in the morning, squinting and rubbing her eyes, uncomfortable.", "she sits up and rubs her eyes, grimacing"),
'fa_blink_mirror': ("the woman in her bathroom in front of the mirror pulling her lower eyelid down, red eye.", "she blinks hard in the mirror"),
'fa_talk_kitchen': ("the woman at her kitchen table talking directly to the camera, warm but serious.", "she talks to the camera naturally with small gestures"),
'fa_wake_fresh': ("the woman opening the curtains in the morning, fresh rested eyes, smiling at the sunlight.", "she opens the curtains and smiles"),
# ---- v3 fm ----
'fm_scratch': ("the woman rubbing and scratching her itchy red eye with her knuckle on the sofa.", "she scratches her eye, irritated"),
'fm_talk_stop': ("the woman pointing at the camera with a 'stop!' gesture, serious face.", "she raises her hand and talks firmly"),
'fm_tissue': ("the woman dabbing her watery red eyes with a tissue, a box of tissues next to her.", "she dabs her eyes with the tissue"),
'fm_talk_shake': ("the woman talking to the camera shaking her head 'no', explaining.", "she shakes her head and talks"),
'fm_phone_bed': ("the woman in bed at night staring at her phone, face lit blue, red eyes.", "she scrolls the phone and rubs one eye"),
'fm_prod': ("the woman in her living room showing a product to the camera." + HOLD, "she lifts the jar toward the camera and talks, the jar stays rigid"),
'fm_capsule': ("the woman in her kitchen holding one orange capsule between her fingers with a glass of water." + HOLD, "she shows the capsule then takes it with water"),
'fm_reading_calm': ("the woman reading a book on the sofa in the evening, calm, clear eyes.", "she turns a page calmly and smiles"),
'fm_prod_smile': ("the woman smiling at the camera, recommending like to a friend." + HOLD, "she smiles and nods, the jar stays rigid"),
# ---- v4 fb grandma ----
'fb_book_far': ("the grandmother holding a children's storybook at arm's length, squinting at the letters, grandchildren waiting next to her.", "she moves the book further away, squinting"),
'fb_phone_grandkid': ("the grandmother handing her phone to her grandson so he reads a message for her.", "she hands the phone, the boy reads it"),
'fb_talk_kitchen': ("the grandmother at her kitchen table talking directly to the camera, kind but serious.", "she talks to the camera with small gestures"),
'fb_glasses_drawer': ("a kitchen drawer full of many old reading glasses, the grandmother's hand searching through them.", "her hand rummages through the glasses"),
'fb_talk_serious': ("the grandmother leaning toward the camera, wise serious expression.", "she leans in and talks"),
'fb_prod': ("the grandmother in her kitchen showing a product to the camera." + HOLD, "she lifts the jar toward the camera and talks, the jar stays rigid"),
'fb_capsule': ("the grandmother at the kitchen table holding one orange capsule with a glass of water." + HOLD, "she shows the capsule and takes it with water"),
'fb_read_grandkids': ("the grandmother reading a storybook to two grandchildren on the sofa, holding the book at a normal distance, everyone smiling.", "she reads and turns the page, the kids laugh"),
'fb_prod_smile': ("the grandmother smiling warmly at the camera." + HOLD, "she smiles and nods, the jar stays rigid"),
# ---- v5 ms driver ----
'ms_drive_squint': ("the man driving at night, squinting hard, oncoming headlights blinding his face.", "headlights sweep across his face, he squints"),
'ms_talk_car': ("the man in his parked car talking directly to the camera, serious.", "he talks to the camera with one hand on the wheel"),
'ms_rub_wheel': ("the man at a red light at night rubbing his tired eyes with his fingers.", "he rubs his eyes and blinks"),
'ms_talk_serious': ("the man leaning toward the camera in the car, 'listen' expression.", "he leans in and talks seriously"),
'ms_prod': ("the man in his parked car showing a product to the camera." + HOLD, "he lifts the jar toward the camera and talks, the jar stays rigid"),
'ms_drive_calm': ("the man driving at night relaxed and confident, calm eyes, city lights crisp outside.", "he drives calmly and glances at the road"),
'ms_prod_smile': ("the man smiling at the camera next to his car." + HOLD, "he smiles and nods, the jar stays rigid"),
# ---- v6 mi IT ----
'mi_squint_laptop': ("the man leaning close to his monitor at night, squinting at blurry text.", "he leans closer and squints"),
'mi_glasses_off': ("the man taking off his glasses and pinching the bridge of his nose, exhausted.", "he takes off his glasses and rubs his nose"),
'mi_talk_desk': ("the man at his desk talking directly to the camera like a friend.", "he talks to the camera with small gestures"),
'mi_talk_serious': ("the man leaning toward the camera at his desk, serious.", "he leans in and talks seriously"),
'mi_prod': ("the man at his desk showing a product to the camera." + HOLD, "he lifts the jar toward the camera and talks, the jar stays rigid"),
'mi_capsule': ("the man holding one orange capsule between his fingers next to a mug of water." + HOLD, "he shows the capsule then takes it with water"),
'mi_work_clear': ("the man working at his monitors in the evening, relaxed, sharp focused eyes.", "he types relaxed and nods"),
'mi_prod_smile': ("the man smiling at the camera at his desk." + HOLD, "he smiles and nods, the jar stays rigid"),
# ---- v7 mw worker ----
'mw_wash_face': ("the man splashing cold water on his eyes at the bathroom sink after work.", "he splashes water on his face and eyes"),
'mw_talk_hall': ("the man in the hallway talking directly to the camera, tired red eyes.", "he talks to the camera with small gestures"),
'mw_talk_serious': ("the man leaning toward the camera, serious.", "he leans in and talks seriously"),
'mw_work_site': ("the man working at a construction site in dust and bright sun, squinting.", "he wipes dust from his eyes"),
'mw_prod': ("the man at home showing a product to the camera." + HOLD, "he lifts the jar toward the camera and talks, the jar stays rigid"),
'mw_capsule': ("the man in his kitchen holding one orange capsule with a glass of water." + HOLD, "he shows the capsule and takes it with water"),
'mw_tv_family': ("the man relaxed on the sofa watching TV with his wife in the evening, calm eyes, smiling.", "he laughs at the TV with his wife"),
'mw_prod_smile': ("the man smiling at the camera." + HOLD, "he smiles and nods, the jar stays rigid"),
# ---- v8 md ----
'md_phone_far': ("the man holding his phone at full arm's length in his kitchen, squinting to read a message.", "he stretches his arm further and squints"),
'md_talk_kitchen': ("the man at his kitchen table talking directly to the camera like a friend.", "he talks to the camera with small gestures"),
'md_talk_shake': ("the man talking to the camera shaking his head 'no'.", "he shakes his head and talks"),
'md_rub_eyes': ("the man taking off his reading glasses and rubbing his tired eyes.", "he rubs his eyes slowly"),
'md_prod': ("the man in his kitchen showing a product to the camera." + HOLD, "he lifts the jar toward the camera and talks, the jar stays rigid"),
'md_capsule': ("the man holding one orange capsule with a glass of water at the kitchen table." + HOLD, "he shows the capsule and takes it with water"),
'md_phone_close': ("the man reading his phone at a normal distance, relaxed, smiling.", "he reads and smiles"),
'md_prod_smile': ("the man smiling at the camera in his kitchen." + HOLD, "he smiles and nods, the jar stays rigid"),
}
def img_params(name):
    k = name.split('_')[0]
    refs = [REF(k)] if REF(k) else []
    hold = HOLD in P[name][0]
    if hold: refs = refs + [PROD]
    st = ST.get(k, ST['k'])
    return {"prompt": st + P[name][0] + " No text, no captions.", "image_urls": refs, "aspect_ratio": "9:16"}
P['fa_prod'] = ('', "she talks to the camera naturally holding the jar, small natural head movements, the jar stays rigid")
P['fa_capsule'] = ('', "she shows the capsule to the camera and talks, natural small movements, the jar stays rigid")
P['fa_prod_smile'] = ('', "she smiles and talks to the camera, natural small nods, the jar stays rigid")
