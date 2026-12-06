"""Nizam-ul-Amal-e-Fuqara, part 5 (NAF005.mp3). Times are in the original recording.
FULL is empty: the transcript covers only 02:07-04:28, 04:52-07:43, 08:13-09:59 and 19:04-25:16. No Short crosses a gap.
SHORTS are the clips. Each Short's voice is cut in the quiet before its first word and after its last (engine/transcripts.py
pauses, then checked against RMS dips in the audio). Scenes are "clip:N5S<short>-<nn>": clips/<CODE>.mp4 or .png and
slides.py are still to be made (nothing is rendered yet)."""
FULL = []
SHORTS = {
    "NAF5_Short1_The_Devil_Outside_The_Nafs_Inside": ("THE DEVIL OUTSIDE, THE NAFS INSIDE", [
        ("voice", 1143.80, 1166.10, "clip:N5S1-01"),
        ("voice", 1166.10, 1178.60, "clip:N5S1-02"),
        ("voice", 1178.60, 1191.00, "clip:N5S1-03"),
        ("voice", 1191.00, 1200.00, "clip:N5S1-04"),
        ("voice", 1200.00, 1213.80, "clip:N5S1-05"),
        ("voice", 1213.80, 1230.00, "clip:N5S1-06"),
        ("voice", 1230.00, 1236.70, "clip:N5S1-07"),
        ("endcard", 5.5)]),
    "NAF5_Short2_The_Devils_Khatra": ("THE DEVIL'S KHATRA", [
        ("voice", 1238.35, 1247.90, "clip:N5S2-01"),
        ("voice", 1247.90, 1255.00, "clip:N5S2-02"),
        ("voice", 1255.00, 1264.70, "clip:N5S2-03"),
        ("voice", 1264.70, 1273.80, "clip:N5S2-04"),
        ("voice", 1273.80, 1284.30, "clip:N5S2-05"),
        ("voice", 1284.30, 1293.80, "clip:N5S2-06"),
        ("voice", 1293.80, 1307.00, "clip:N5S2-07"),
        ("voice", 1307.00, 1319.60, "clip:N5S2-08"),
        ("endcard", 5.5)]),
    "NAF5_Short3_The_Nafs_Wants_Comfort": ("THE KHATRA OF THE NAFS", [
        ("voice", 1321.70, 1333.00, "clip:N5S3-01"),
        ("voice", 1333.00, 1339.60, "clip:N5S3-02"),
        ("voice", 1339.60, 1347.50, "clip:N5S3-03"),
        ("voice", 1347.50, 1359.90, "clip:N5S3-04"),
        ("voice", 1398.90, 1407.80, "clip:N5S3-05"),
        ("voice", 1407.80, 1413.00, "clip:N5S3-06"),
        ("voice", 1414.50, 1420.90, "clip:N5S3-07"),
        ("voice", 1420.90, 1425.40, "clip:N5S3-08"),
        ("endcard", 5.5)]),
    "NAF5_Short4_The_Nafs_Is_Like_a_Horse": ("TRAIN THE NAFS LIKE A HORSE", [
        ("voice", 1429.40, 1433.30, "clip:N5S4-01"),
        ("voice", 1433.30, 1448.80, "clip:N5S4-02"),
        ("voice", 1448.80, 1456.40, "clip:N5S4-03"),
        ("voice", 1456.40, 1467.30, "clip:N5S4-04"),
        ("voice", 1467.30, 1476.65, "clip:N5S4-05"),
        ("voice", 1476.65, 1485.00, "clip:N5S4-06"),
        ("voice", 1505.20, 1507.90, "clip:N5S4-07"),
        ("endcard", 5.5)]),
    "NAF5_Short5_The_Angels_Khatra": ("THE KHATRA OF THE ANGEL", [
        ("voice", 502.00, 512.50, "clip:N5S5-01"),
        ("voice", 521.00, 525.90, "clip:N5S5-02"),
        ("voice", 539.40, 547.40, "clip:N5S5-03"),
        ("voice", 547.40, 555.70, "clip:N5S5-04"),
        ("voice", 561.00, 564.70, "clip:N5S5-05"),
        ("voice", 584.30, 586.20, "clip:N5S5-06"),
        ("endcard", 5.5)]),
    "NAF5_Short6_The_Khatra_of_Rahmani": ("THE KHATRA OF RAHMANI", [
        ("voice", 620.40, 626.60, "clip:N5S6-01"),
        ("voice", 630.80, 632.90, "clip:N5S6-02"),
        ("voice", 640.20, 645.70, "clip:N5S6-03"),
        ("voice", 657.80, 672.50, "clip:N5S6-04"),
        ("voice", 709.90, 720.00, "clip:N5S6-05"),
        ("voice", 720.00, 732.30, "clip:N5S6-06"),
        ("voice", 732.30, 738.20, "clip:N5S6-07"),
        ("voice", 738.20, 749.30, "clip:N5S6-08"),
        ("endcard", 5.5)]),
    "NAF5_Short7_Four_Khatras_in_One_Minute": ("FOUR KHATRAS IN ONE MINUTE", [
        ("voice", 772.80, 776.20, "clip:N5S7-01"),
        ("voice", 776.20, 786.30, "clip:N5S7-02"),
        ("voice", 800.00, 814.00, "clip:N5S7-03"),
        ("voice", 847.90, 855.00, "clip:N5S7-04"),
        ("voice", 855.00, 868.70, "clip:N5S7-05"),
        ("voice", 981.60, 997.50, "clip:N5S7-06"),
        ("voice", 997.50, 1007.00, "clip:N5S7-07"),
        ("endcard", 5.5)]),
}
