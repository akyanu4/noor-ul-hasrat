"""Nizam-ul-Amal-e-Fuqara part 5 (NAF005.mp3): the Urdu words for the animated Shorts. Times are in NAF005.mp3.
Every Short is built from "clip:<CODE>" scenes (timeline.py); the pictures are clips/<CODE>.png (library pictures copied
from earlier dars, 9:16 1080x1920) until the clips/<CODE>.mp4 are made. Each beat starts at its scene's start, so
engine/clip_words.py carries its "text" to that clip. Comments: the library picture used; "STAND-IN" = a temporary picture
to be replaced by a new Gemini picture (see clips/Nizam-ul-Amal_Part5_Animated_Prompts.txt).
Rules kept: never the Prophet (peace be upon him); the saint is light with no face (N5S1-07); Shaytan only as dark smoke or
shadow (never a figure); no women; no lamp flames on floors or ledges; no writing in the pictures."""

SLIDES = {
    # ---- NAF5_Short1_The_Devil_Outside_The_Nafs_Inside  "THE DEVIL OUTSIDE, THE NAFS INSIDE"
    "n5_short1": [
        (1143.80, "N5S1-01", "all", {'text': 'سالک'}),                      # N6S5-05: the Salik on the path of Allah
        (1166.10, "N5S1-02", "all", {'text': 'خطرات'}),                      # N7S3-07: dark forest, thin smoke behind
        (1178.60, "N5S1-03", "all", {'text': 'نفس اندر  شیطان باہر'}),         # N-HB5-03: thinking man, smoke above him
        (1191.00, "N5S1-04", "all"),                                         # N6S2-07: prayer, Quran, durood
        (1200.00, "N5S1-05", "all", {'text': 'غفلت'}),                       # N8S6-02: mind distracted
        (1213.80, "N5S1-06", "all", {'text': 'اللہ کی طرف'}),                # N-HB6-03: hand on the rope of light, smoke below
        (1230.00, "N5S1-07", "all", {'text': 'فرشتے'}),                      # N6S4-05: angel as light, no face
    ],
    # ---- NAF5_Short2_The_Devils_Khatra  "THE DEVIL'S KHATRA"
    "n5_short2": [
        (1238.35, "N5S2-01", "all", {'text': 'چار خطرے'}),                   # N7S5-02: four kinds
        (1247.90, "N5S2-02", "all", {'text': 'شیطانی خطرہ'}),                # N7S3-08: running, smoke behind
        (1255.00, "N5S2-03", "all", {'text': 'ایمان'}),                      # N7S2-07: rope of light, dark smoke below
        (1264.70, "N5S2-04", "all"),                                         # NA4-14: reader, smoke shadow behind
        (1273.80, "N5S2-05", "all", {'text': 'غفلت'}),                       # N6S2-01: walks on, no attention
        (1284.30, "N5S2-06", "all", {'text': 'جوا'}),                        # STAND-IN (N6S1-08) for gambling picture
        (1293.80, "N5S2-07", "all", {'text': 'جوا اور شراب'}),               # STAND-IN (N6S1-07) for drunkard picture
        (1307.00, "N5S2-08", "all", {'text': 'اللہ سے دوری'}),               # N6S2-06: head in hands, crowd rushing by
    ],
    # ---- NAF5_Short3_The_Nafs_Wants_Comfort  "THE KHATRA OF THE NAFS"
    "n5_short3": [
        (1321.70, "N5S3-01", "all", {'text': 'نفس اندر'}),                   # N8S6-01
        (1333.00, "N5S3-02", "all", {'text': 'نفس کا خطرہ'}),                # N6S1-03
        (1339.60, "N5S3-03", "all", {'text': 'کھانا پینا'}),                 # N6S5-02
        (1347.50, "N5S3-04", "all", {'text': 'آرام'}),                       # N6S2-01 (man walking through a market); baby stand-in replaced after review
        (1398.90, "N5S3-05", "all", {'text': 'لباس'}),                       # N6S2-08
        (1407.80, "N5S3-06", "all", {'text': 'جوتے'}),                       # STAND-IN (AN1-08 foot crop) for sandals/shoes
        (1414.50, "N5S3-07", "all"),                                         # N6S5-01: feast
        (1420.90, "N5S3-08", "all", {'text': 'نفس'}),                        # N8S1-06
    ],
    # ---- NAF5_Short4_The_Nafs_Is_Like_a_Horse  "TRAIN THE NAFS LIKE A HORSE"
    "n5_short4": [
        (1429.40, "N5S4-01", "all", {'text': 'نفس کی تربیت'}),               # NA2-03
        (1433.30, "N5S4-02", "all", {'text': 'موتی'}),                       # N6S2-09: the pearl
        (1448.80, "N5S4-03", "all", {'text': 'شریر گھوڑا'}),                 # NA2-04
        (1456.40, "N5S4-04", "all", {'text': 'بگل'}),                        # STAND-IN (NA2-03 crop) for the bugle picture
        (1467.30, "N5S4-05", "all", {'text': 'ملک پیٹ'}),                    # STAND-IN (AN1-02) for the Malakpet police lines
        (1476.65, "N5S4-06", "all"),                                         # STAND-IN (NA2-05) for horse lifting its foot at the bugle
        (1505.20, "N5S4-07", "all", {'text': 'کام کے لیے تیار'}),            # NA2-05
    ],
    # ---- NAF5_Short5_The_Angels_Khatra  "THE KHATRA OF THE ANGEL"
    "n5_short5": [
        (502.00, "N5S5-01", "all", {'text': 'نفس امارہ'}),                   # N7S3-08
        (521.00, "N5S5-02", "all"),                                          # N7S3-07
        (539.40, "N5S5-03", "all", {'text': 'ملک'}),                         # N8S1-02: light rising, angel as light
        (547.40, "N5S5-04", "all", {'text': 'برائی سے روکنا'}),              # N8S4-01: the rope of light parts the dark smoke
        (561.00, "N5S5-05", "all", {'text': 'نیکی'}),                        # N6S1-04: path of light
        (584.30, "N5S5-06", "all", {'text': 'ملکی خطرہ'}),                   # N6S2-10: rays of light
    ],
    # ---- NAF5_Short6_The_Khatra_of_Rahmani  "THE KHATRA OF RAHMANI"  (pictures N5S6-nn still to be chosen/made; no Prophet, saint/angel as light)
    "n5_short6": [
        (620.40, "N5S6-01", "all", {'text': 'چوتھا خطرہ'}),                  # NEW: light descending from above
        (630.80, "N5S6-02", "all", {'text': 'رحمانی خطرہ'}),                 # NEW: rays of light on the heart
        (640.20, "N5S6-03", "all", {'text': 'علمِ الٰہی'}),                  # NEW: book / light of knowledge
        (657.80, "N5S6-04", "all"),                                          # NEW: the gathering, light falling on them
        (709.90, "N5S6-05", "all", {'text': 'نفس لوامہ'}),                   # NEW
        (720.00, "N5S6-06", "all", {'text': 'فرشتے'}),                       # N6S4-05: angel as light, no face
        (732.30, "N5S6-07", "all", {'text': 'نیک'}),                         # N6S1-04: path of light
        (738.20, "N5S6-08", "all", {'text': 'نفس مطمئن'}),                   # NEW
    ],
    # ---- NAF5_Short7_Four_Khatras_in_One_Minute  "FOUR KHATRAS IN ONE MINUTE"  (pictures still to be chosen/made)
    "n5_short7": [
        (772.80, "N5S7-01", "all", {'text': 'چار خطرے'}),                    # N7S5-02: four kinds (as N5S2-01)
        (776.20, "N5S7-02", "all", {'text': 'شیطانی خطرہ'}),                 # N7S3-08 (as N5S2-02)
        (800.00, "N5S7-03", "all", {'text': 'نفس کا خطرہ'}),                 # N6S1-03 (as N5S3-02)
        (847.90, "N5S7-04", "all", {'text': 'نفس امارہ'}),                   # N7S3-08 (as N5S5-01)
        (855.00, "N5S7-05", "all", {'text': 'ملکی خطرہ'}),                   # N8S1-02 (as N5S5-03)
        (981.60, "N5S7-06", "all", {'text': 'رحمانی خطرہ'}),                 # NEW (as N5S6-02)
        (997.50, "N5S7-07", "all"),                                          # N8S4-01: rope of light parts the smoke
    ],
}
