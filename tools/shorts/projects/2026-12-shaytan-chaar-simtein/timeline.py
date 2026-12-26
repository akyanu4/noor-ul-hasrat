"""Shaytan kis taraf se aata hai (Al-A'raf 7:16-17).
Not a dars: the narration is generated in the Daro voice from a script written for this Short, so the opening/closing
portrait cards of the dars Shorts are deliberately NOT used (patch_shorts.py is not run) - nothing here is attributed
to Hazrat Azam Pasha R.A. Times are positions in audio/narration.wav.
Scene cuts fall inside pauses; the two long pauses at 27.886-28.994 and 54.115-55.149 are the narration's own
section breaks. Each direction's picture starts as that direction is named."""
FULL = []
SHORTS = {
    "Shaytan_Chaar_Simtein": ("SHAYTAN KIS TARAF SE AATA HAI", [
        ("voice",  0.00, 16.64, "clip:path"),      # the promise + 7:16 - the straight path
        ("voice", 16.64, 28.44, "clip:four"),      # 7:17 - the four directions named
        ("voice", 28.44, 35.26, "clip:aage"),      # 1. from before - doubt about the Hereafter
        ("voice", 35.26, 43.18, "clip:peeche"),    # 2. from behind - eagerness for this world
        ("voice", 43.18, 49.70, "clip:daayein"),   # 3. from the right - confusion inside religion
        ("voice", 49.70, 54.63, "clip:baayein"),   # 4. from the left - plain sin
        ("voice", 54.63, 76.52, "clip:four"),      # Ibn Kathir; not from above - light from above
        # --- the voice changes here: Hazrat Azam Pasha R.A., two teachings on khatrat, in the order that
        #     follows the narration's close ("Allah ki panaah"): first the dua, then the practical method.
        #     NAF007 192.97-232.85 and 816.91-849.91, each level-matched to the narration; artwork reused
        #     from the published Shorts "Ask Allah for Good Thoughts" and "Stand Up and the Thought Leaves".
        ("pause", 2.6, "calm", ("stars", "\u062d\u0636\u0631\u062a \u0627\u0639\u0638\u0645 \u067e\u0627\u0634\u0627")),
        ("voice",  76.97,  89.20, "clip:N7S1-05"),
        ("voice",  89.20,  95.40, "clip:N7S1-06"),
        ("voice",  95.40, 112.60, "clip:N7S1-07"),
        ("voice", 112.60, 116.85, "clip:N7S1-08"),
        ("pause", 1.2, "calm", ("stars", "")),
        ("voice", 117.30, 122.99, "clip:N7S3-02"),
        ("voice", 122.99, 135.39, "clip:N7S3-03"),
        ("voice", 135.39, 150.30, "clip:N7S3-04"),
        ("endcard", 5.5)]),
}
