"""Nizam-ul-Amal-e-Fuqara part 11 - TAWAJJUH: attention, and how the heart is transmitted.

Depiction rules applied here:
  - The Holy Prophet (s.a.w.) appears in A, B and D and is NEVER depicted. Those passages run over
    light ("glory"), calligraphy ("grace") and objects (the Qur'an, the cloth) only.
  - E is Hazrat describing his own shaykh at a gathering in Gulbarga. A shaykh may be shown only with
    the face hidden in light, so E too stays on light and architecture - no figure is drawn at all.
  - The transcriber renders "Sarkar" as "the Prophet" throughout. In E that is his own shaykh, and the
    captions there say "Hazrat". In B and D it genuinely is the Prophet (s.a.w.) and stands.

Windows snapped to silence with the relative-envelope method (floor=p15, speech=p75, thr=floor+0.22*span).
Times are positions in audio/NAF011.mp3; the renderer adds the pause offsets itself.
"""
# FULL: the whole dars, 0:00-56:46. The last 4m45s (56:46-END) is left off: TurboScribe returned only
# "ha ha ha" for it, so there is no transcript to caption and we do not guess. Re-cut for a retry as
# source/NAF011_tail_from_56m20s.mp3 - when that comes back, extend the last segment to 3689.0 and add its captions.
# Segments are contiguous (no audio is dropped) and each scene is chosen for what Hazrat is saying in that stretch.
# No figure is drawn anywhere: light, calligraphy, architecture and the cloth only.
FULL = [
    ("title", 7.0),
    ("voice",     0.0,  175.0, "book"),            # the kitab, page 29: Tawajjuh; the permission to read
    ("voice",   175.0,  300.0, "grace"),           # Abdullah bin Abbas R.A. - the Prophet's du'a (never depicted)
    ("voice",   300.0,  402.0, "clip:rumaal"),     # Abu Huraira R.A.: lay down your handkerchief
    ("voice",   402.0,  500.0, "soul"),            # the servants of Allah, unseen by the shaytan
    ("voice",   500.0,  582.0, "glory"),           # Abdullah - the servant of Allah
    ("voice",   582.0,  672.0, "arsh"),            # Hazrat Baad-Pa: feet upon the air
    ("voice",   672.0,  790.0, "misal"),           # the one you hold in thought takes form
    ("voice",   790.0,  870.0, "soul"),            # Bismillah set down there; the third step
    ("voice",   870.0,  966.0, "glory"),           # the form of love, the form of anger
    ("voice",   966.0, 1131.0, "masjid"),          # (uncaptioned: private names, then a dropped stretch)
    ("voice",  1131.0, 1182.0, "book"),            # the king who tried to stop the train
    ("voice",  1182.0, 1301.0, "grace"),           # Musa Pasha; the flower in the bowl of water
    ("voice",  1301.0, 1417.0, "book"),            # tawajjuh and quwwat-e-iradi; the elders and the hypnotists
    ("voice",  1417.0, 1582.0, "misal"),           # the aalam-e-misaal, the maamool, the rooh
    ("voice",  1582.0, 1678.5, "masjid"),          # Pirani Maa said no, and they left it
    ("voice",  1678.5, 1774.0, "soul"),            # no effect upon a strong and firm will
    ("voice",  1774.0, 1845.0, "glory"),           # whose strength is it? It rose out of his own nafs
    ("voice",  1845.0, 1945.0, "arsh"),            # Mili hai arsh ki zanjeer se, zanjeer-e-maikhana
    ("voice",  1945.0, 2014.0, "tasawwur"),        # Yusuf Pahlwan and his Pir; the matter carried upward
    ("voice",  2014.0, 2225.0, "misal"),           # the hypnotists; the maamool and the aalam-e-misaal
    ("voice",  2225.0, 2297.0, "book"),            # the elder will was stronger; the train went on
    ("voice",  2297.0, 2365.0, "grace"),           # their purpose is not money: all their labour is lillah
    ("voice",  2365.0, 2496.0, "glory"),           # the brazier and the torch; the pebble and the stone
    ("voice",  2496.0, 2599.0, "tasawwur"),        # fana fi'sh-shaykh; accept the teaching wholeheartedly
    ("voice",  2599.0, 2685.0, "grace"),           # Hazrat Umar R.A. pressed to the chest (never depicted)
    ("voice",  2685.0, 2795.0, "clip:rumaal"),     # Abu Huraira memory; the angels would greet you
    ("voice",  2795.0, 2870.0, "tasawwur"),        # the ray from Hazrat heart, at Gulbarga
    ("voice",  2870.0, 2996.0, "enemy"),           # bad company; the shaytan throws his rope
    ("voice",  2996.0, 3256.0, "masjid"),          # Warangal; Hazrat saw it at once
    ("voice",  3256.0, 3406.0, "tasawwur"),        # the murshid is the spring of khair; the single black dot
    ("outro", 8.0)]

BRIDGE = ("pause", 1.2, "calm", ("stars", "\u062d\u0636\u0631\u062a \u0627\u0639\u0638\u0645 \u067e\u0627\u0634\u0627"))

SHORTS = {
    # 22 s - the du'a the Holy Prophet (s.a.w.) made for Abdullah bin Abbas R.A.
    "Qalb_Muntaqil": ("QALB SE QALB TAK", [
        ("voice", 275.10, 286.00, "glory"),   # the embrace and the du'a - light only
        ("voice", 286.00, 297.17, "book"),    # leader of the interpreters of the Qur'an
        BRIDGE,
        ("endcard", 5.5)]),

    # 60 s - Abu Huraira R.A. and the handkerchief: the clearest teaching on tawajjuh in this dars.
    "Rumaal_Aur_Tawajjuh": ("RUMAAL AUR TAWAJJUH", [
        ("voice", 340.39, 357.00, "masjid"),        # he listens, and does not remember
        ("voice", 357.00, 378.00, "clip:rumaal"),   # lay down your handkerchief; put your attention on it
        ("voice", 378.00, 400.65, "book"),          # his memory became strong
        BRIDGE,
        ("endcard", 5.5)]),

    # 47 s - Hazrat Umar R.A. pressed to the chest; the man whose jealousy left him.
    "Seene_Se_Lagaya": ("SEENE SE LAGAYA", [
        ("voice", 2598.95, 2616.00, "glory"),   # the work of the elders is passed on
        ("voice", 2616.00, 2632.00, "grace"),   # kufr changed into Islam
        ("voice", 2632.00, 2645.79, "soul"),    # the jealousy left him
        BRIDGE,
        ("endcard", 5.5)]),

    # 70 s - Gulbarga: a ray coming from the shaykh's heart. Hazrat's own eyewitness account.
    "Dil_Se_Nikalti_Shuaa": ("DIL SE NIKALTI SHUAA", [
        ("voice", 2795.15, 2818.00, "masjid"),   # the gathering at Gulbarga Sharif
        ("voice", 2818.00, 2845.00, "soul"),     # the ray from the heart
        ("voice", 2845.00, 2864.97, "glory"),    # sit with a good person, you become good
        BRIDGE,
        ("endcard", 5.5)]),
}
