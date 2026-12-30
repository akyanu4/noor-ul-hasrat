# -*- coding: utf-8 -*-
"""Nizam-ul-Amal-e-Fuqara part 10. Seven Shorts.

The dars is two dars in one: the first half on the Prophet (s.a.w.) as the veil through which
Allah's light is seen, and on tawajjuh; the second half on Imam Hussain R.A. and the Ahl al-Bayt.

DEPICTION: the Holy Prophet (s.a.w.) is never shown - only light, the Green Dome, or calligraphy.
Imam Hussain R.A. and the Ahl al-Bayt are likewise not depicted. The shaykh appears only through
the `tasawwur` scene, whose face is hidden in light. No figure is drawn for any of them.

Windows are snapped to silence (floor=p15, speech=p75, thr=floor+0.22*span) against audio/NAF010.mp3.
Nothing is taken from 0:38-6:17 or 18:13-28:02 in the ORIGINAL transcript; both were recovered on
29 Dec and the recovered text is in source/*_raw.txt.
"""
FULL = []

BRIDGE = ("pause", 1.2, "calm", ("stars", "\u062d\u0636\u0631\u062a \u0627\u0639\u0638\u0645 \u067e\u0627\u0634\u0627"))

SHORTS = {
    # B - 123s. The stations of travelling: beyond the shaykh, to the Prophet, to Allah.
    "Maqamat_e_Sayr": ("MAQAMAT-E-SAYR", [
        ("voice", 377.49, 418.0, "tasawwur"),      # passing beyond the shaykh
        ("voice", 418.0, 467.0, "straight_path"),  # the heights of the elders
        ("voice", 467.0, 500.80, "arsh"),          # sayr lillahi fillah
        BRIDGE,
        ("endcard", 5.5)]),

    # A - 128s. The clear glass. The strongest passage in the dars.
    "Tu_Aye_Nur_e_Khuda": ("TU AYE NUR-E-KHUDA", [
        ("voice", 536.23, 577.0, "arsh"),          # light descending
        ("voice", 577.0, 625.0, "glory"),          # the splendours shown through him
        ("voice", 625.0, 663.94, "straight_path"), # the veil upon the face of Oneness
        BRIDGE,
        ("endcard", 5.5)]),

    # C - 95s. The lion and the deer. Trimmed to end before the lizard story begins.
    "Sher_Aur_Hiran": ("SHER AUR HIRAN", [
        ("voice", 713.17, 748.0, "clip:lion_deer"),  # the stare that freezes
        ("voice", 748.0, 777.0, "heart"),            # even animals have will
        ("voice", 777.0, 808.0, "misal"),            # the wave of thought going out
        BRIDGE,
        ("endcard", 5.5)]),

    # D - 58s. The lizard on the wall: tasarruf demonstrated.
    "Girgit_Deewar_Par": ("GIRGIT DEEWAR PAR", [
        ("voice", 810.21, 838.0, "heart"),      # the name of using that will
        ("voice", 838.0, 868.25, "tasawwur"),   # Moosa sahab stopping it by looking
        BRIDGE,
        ("endcard", 5.5)]),

    # G - 77s. Why Imam Hussain R.A. refused. Both doubtful lines resolved by the 29 Dec re-run.
    "Sar_e_Taslim_Kham_Nahi": ("SAR-E-TASLIM KHAM NAHI", [
        ("voice", 1683.39, 1725.0, "masjid"),   # had he accepted, for the sake of his own
        ("voice", 1725.0, 1760.83, "tasleem"),  # taqwa would have ended; he did not bow
        BRIDGE,
        ("endcard", 5.5)]),

    # E - 101s. "Hussain is from me, and I am from Hussain."
    "Hussain_Mujhse_Hai": ("HUSSAIN MUJHSE HAI", [
        ("voice", 1896.69, 1917.0, "glory"),    # the hadith itself
        ("voice", 1917.0, 1958.0, "masjid"),    # what was fought for, and at what cost
        ("voice", 1958.0, 1997.79, "grace"),    # leaders of the youth of Paradise
        BRIDGE,
        ("endcard", 5.5)]),

    # F - 98s. The hadith of Thaqalayn. `arsh` literally draws "arsh se farsh tak" - the rope
    # stretched from the sky to the earth, which is the hadith's own image.
    "Hadith_e_Thaqalayn": ("HADITH-E-THAQALAYN", [
        ("voice", 2038.17, 2071.0, "masjid"),   # Jabir R.A. at the farewell Hajj
        ("voice", 2071.0, 2116.0, "book"),      # the Book of Allah, and the Ahl al-Bayt
        ("voice", 2116.0, 2136.07, "arsh"),     # a rope from the sky to the earth
        BRIDGE,
        ("endcard", 5.5)]),
}
