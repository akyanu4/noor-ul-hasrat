"""Wajan aur noor: weight, and what lifts it. Third in the takabbur set.
Opens with an accurate relativity parallel, labelled MISAL on screen - a likeness, not a proof, and no claim
that the dars teaches physics. E=mc^2 is deliberately NOT used: removing m gives zero, not c^2.
Narration generated in the Daro voice; the dars portrait cards are NOT used (patch_shorts.py is not run).
Windows snapped to silence: dars-1 158.81-174.97 and 80.81-95.93, NAF005 1142.43-1165.19, each level-matched.
Times are positions in audio/combined.wav."""
FULL = []
SHORTS = {
    "Wajan_Aur_Noor": ("WAJAN AUR NOOR", [
        ("voice",  0.00, 25.03, "clip:light_burst"),     # only what has no mass travels at light speed
        ("voice", 25.03, 37.11, "clip:heart_whisper"),   # the weight we add ourselves: takabbur, hirs
        ("voice", 37.11, 42.50, "clip:noor_beam"),       # the taleemat are for this: the burden off, noor in
        # --- the voice changes here: Hazrat Azam Pasha R.A.
        ("pause", 2.6, "calm", ("stars", "\u062d\u0636\u0631\u062a \u0627\u0639\u0638\u0645 \u067e\u0627\u0634\u0627")),
        ("voice", 42.95, 59.11, "clip:teen"),            # bound by weight and time - because of the soil
        ("pause", 1.2, "calm", ("stars", "")),
        ("voice", 59.56, 82.32, "clip:N5S1-01"),         # dhikr and shaghal, to purify the nafs
        ("pause", 1.2, "calm", ("stars", "")),
        ("voice", 82.77, 97.89, "clip:above_clouds"),    # the soul, when the world's weight is not on it
        ("endcard", 5.5)]),
}
