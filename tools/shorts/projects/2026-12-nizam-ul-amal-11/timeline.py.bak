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
FULL = []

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
