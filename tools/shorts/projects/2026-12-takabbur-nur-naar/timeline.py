"""Takabbur: the first sin (Al-A'raf 7:12), with Hazrat Azam Pasha R.A. on the diseases of the heart.
Prequel to "Shaytan kis taraf se aata hai" (7:16-17). The narration is generated in the Daro voice from a script
written for this Short, so the dars portrait cards are NOT used (patch_shorts.py is not run) - nothing in the
narrated half is attributed to Hazrat. Times are positions in audio/combined.wav.
Windows snapped to silence: NAF004 1194.41-1272.51, NAF005 1178.87-1189.57 and 1215.90-1229.13, each
level-matched to the narration. Artwork for Hazrat's parts is reused from the reviewed part-4 and part-5 sets."""
FULL = []
SHORTS = {
    "Takabbur_Aag_Aur_Mitti": ("TAKABBUR: AAG AUR MITTI", [
        ("voice",  0.00,  33.20, "clip:sujood"),        # the command, the refusal, the reason he gave
        ("voice", 33.20,  50.08, "clip:naar"),          # what takabbur is; fire rises and burns
        ("voice", 50.08,  61.35, "clip:teen"),          # clay receives its shape; the sajda was a command
        # --- the voice changes here: Hazrat Azam Pasha R.A.
        ("pause", 2.6, "calm", ("stars", "\u062d\u0636\u0631\u062a \u0627\u0639\u0638\u0645 \u067e\u0627\u0634\u0627")),
        ("voice",  61.80,  88.35, "clip:heart_whisper"),  # takabbur and ujb - the whisper in the heart
        ("voice",  88.35, 113.20, "clip:hasad_crowd"),    # hasad - envy of what others were given
        ("voice", 113.20, 139.90, "clip:snake"),          # a wish in the heart to harm
        ("pause", 1.2, "calm", ("stars", "")),
        ("voice", 140.35, 151.05, "clip:N5S1-03"),        # the devil outside, the nafs inside
        ("voice", 151.50, 164.73, "clip:N5S1-06"),        # turn toward Allah and His Messenger
        ("endcard", 5.5)]),
}
