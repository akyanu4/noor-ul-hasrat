# -*- coding: utf-8 -*-
"""Nizam-ul-Amal-e-Fuqara part 10. Captions are the reviewed English of the TurboScribe transcript.
Times are positions in audio/NAF010.mp3 (recording time).

TRANSCRIPT QUALITY: 0:38-6:17 was dropped and 18:13-28:02 came back as hallucinated filler
("the concept of water as a source of energy", on loop). Nothing is taken from either stretch.
Retry clips for both were cut and sent to the user.

BOTH EARLIER DOUBTS ARE NOW RESOLVED. On 29 Dec the user re-ran part 2 through TurboScribe and it
came back in clean Roman Urdu (source/NAF010_part2_rerun_raw.txt). The two lines that the first
English pass had garbled now read, unambiguously:
  1734.0  "Hazrat Imam-e-Hussain ne jam-e-shahadat nosh farma liya, lekin baatil taqaton ke aage
          sar-e-taslim kham nahi kiya."  -> he drank the cup of martyrdom but did not bow to falsehood.
          (The first pass had him *accepting* Yazid's caliphate, which was plainly wrong.)
  1981.8  "...Rasulullah ke nawase Hazrat Imam-e-Hussain R.A. aur aapke khandan ke afrad ka
          be-dardana qatl kiya."  -> the oppressors killed him and his household, not the reverse.
No unverified lines remain in these captions.
"""

CAPTIONS = [
    # ---------------------------------------------------------------- B: the stations of sayr
    (377.6, 386.0, "When a seeker progresses and passes beyond his shaykh, *sayr lir-rasul* is granted to him."),
    (387.4, 399.0, "And when he goes further still, it becomes *sayr lillahi fin-nabi.*"),
    (401.0, 405.5, "*Without the Prophet \ufdfa nothing happens at all.*"),
    (406.7, 417.0, "Through the Prophet's \ufdfa mediation, the divine manifestations appear."),
    (418.4, 428.4, "This belongs to the great elders \u2014 but we should at least know of it."),
    (428.9, 440.0, "They travel to such heights that we cannot reach them. Still, let it be known."),
    (455.6, 466.1, "Those who pass beyond their own shaykhs of the path \u2014 they are great men."),
    (467.4, 474.0, "When the favour of Allah and of the Prophet \ufdfa comes, they are carried forward."),
    (474.9, 482.5, "Then there remains *sayr lillahi fillah* \u2014 from Allah, to Allah."),
    (483.7, 500.5, "*And that is particular to the Messenger of Allah \ufdfa alone.*"),

    # ---------------------------------------------------------------- A: the clear glass
    (536.5, 542.5, "But remember \u2014 wearing these spectacles, I can see whomever I wish."),
    (547.3, 551.8, "*If there were no glass upon this eye, then light itself would be darkness.*"),
    (552.1, 556.5, "If this glass is not there, we cannot even see the light."),
    (556.9, 565.9, "*This veil between has never been lifted, and it never will be.*"),
    (566.5, 576.5, "The Holy Prophet \ufdfa, being that clear glass, shows us the splendours of Allah."),
    (577.1, 581.8, "*Without him \ufdfa we could never reach Allah at all.*"),
    (582.3, 597.5, "The perfections of Allah that are shown to us \u2014 they are shown through him \ufdfa."),
    (598.0, 606.5, "Take the glass away, and nothing is seen at all."),
    (607.9, 611.2, "It has never lifted, and it never will."),
    (611.7, 624.5, "\u201cTu aye nur-e-Khuda \u2014 beshak hijab-e-ru-e-wahdat hai.\u201d"),
    (625.0, 633.5, "You are the veil upon the face of Allah."),
    (634.2, 639.4, "He \ufdfa is the veil between Allah and us."),
    (639.9, 651.5, "*And it is he \ufdfa who shows us the light of Allah.*"),
    (652.3, 657.0, "Who is the light of God?"),
    (657.7, 663.8, "The light of Allah \u2014 the Holy Prophet \ufdfa."),

    # ---------------------------------------------------------------- C: the lion and the deer
    (713.3, 717.5, "*Tawajjuh.* Attention."),
    (717.9, 735.0, "When the lion fixes his stare on the deer and roars, the deer forgets how to bound away."),
    (735.9, 747.0, "When the cat fixes her stare on the mouse, the mouse forgets how to leap."),
    (748.0, 756.5, "From this we learn that even in animals there is a measure of *will \u2014 quwwat-e-iradi.*"),
    (767.5, 776.0, "*And of all creatures, man is the most distinguished in it.*"),
    (777.0, 795.5, "From every person a wave of his own thoughts goes out, always."),
    (796.1, 808.0, "*And whoever comes into that wave is affected by it.*"),

    # ---------------------------------------------------------------- D: the lizard on the wall
    (810.3, 822.5, "To use that will is called *tawajjuh, tasarruf, himmat* and *ilqa.*"),
    (823.4, 838.0, "My uncle, Dr Moosa Abdur Rahman Siddiqui \u2014 a son of Hazrat Qadir Piya Sarkar."),
    (838.5, 844.5, "We would say to him: that lizard climbing the wall \u2014 stop it."),
    (844.9, 850.0, "*And simply by looking, he would stop it where it was.*"),
    (850.0, 855.0, "We would clap, delighted."),
    (855.2, 864.0, "Then: let it go on. And it would start to move again."),
    (864.8, 868.2, "*Stop it \u2014 and it would stop.*"),

    # ---------------------------------------------------------------- G: why he refused  !CHECK
    (1683.5, 1702.8, "Had he accepted that pledge for the sake of his own life, his children, his loved ones \u2014"),
    (1703.3, 1712.3, "Islam would have been undone in the very name of reform."),
    (1712.6, 1719.5, "And the common Muslims \u2014 what of them? They would have taken it as their excuse."),
    (1720.2, 1724.5, "*The true spirit of Islam would not have remained.*"),
    (1725.1, 1733.0, "*And taqwa would have come to an end.*"),
    (1734.0, 1741.1, "*He drank the cup of martyrdom \u2014 but he did not bow his head before falsehood.*"),
    (1741.5, 1760.8, "*And by that great sacrifice, it was preserved.*"),

    # ---------------------------------------------------------------- E: Hussain is from me
    (1896.7, 1900.5, "*\u201cHussain is from me, and I am from Hussain.\u201d*"),
    (1901.0, 1905.5, "Imam Hussain R.A. is the grandson of the Holy Prophet \ufdfa \u2014 his daughter's son."),
    (1906.2, 1911.5, "Imam Hussain is from him \ufdfa."),
    (1912.1, 1916.5, "*\u201cThen I am from Hussain.\u201d* This is no small thing."),
    (1917.1, 1936.5, "The deen he \ufdfa brought, and the age of disbelief it met \u2014 they fought for it with their lives."),
    (1937.2, 1946.0, "Companions were martyred. Three times there were attempts on his \ufdfa own life."),
    (1946.7, 1957.5, "*Three times. And Allah protected him.*"),
    (1958.2, 1974.5, "Countless companions were martyred. At Uhud his \ufdfa blessed tooth was broken, his forehead wounded."),
    (1975.3, 1980.5, "These people caused great pain."),
    (1981.8, 1985.8, "They killed the Prophet's \ufdfa grandson and the people of his household without mercy."),
    (1986.2, 1991.5, "And they forgot what the Prophet \ufdfa had said of Hasan and Hussain:"),
    (1991.9, 1997.7, "*\u201cHasan and Hussain are the leaders of the youth of Paradise.\u201d*"),

    # ---------------------------------------------------------------- F: the hadith of Thaqalayn
    (2038.5, 2049.0, "Hazrat Jabir bin Abdullah R.A. narrates: he saw the Holy Prophet \ufdfa on the day of Hajj,"),
    (2049.7, 2057.0, "upon his camel Qaswa, delivering the sermon."),
    (2057.7, 2070.5, "*\u201cO people, I leave among you that which, if you hold to it, you will never go astray.\u201d*"),
    (2071.4, 2073.2, "*\u201cOne is the Book of Allah.\u201d*"),
    (2073.6, 2079.5, "*\u201cThe other is my \u2018itrat \u2014 my Ahl al-Bayt.\u201d*"),
    (2079.9, 2095.5, "To hold to them is to keep their love, guard their honour, and follow their way."),
    (2096.2, 2103.5, "This is from Tirmidhi. And another, narrated by Zaid bin Arqam R.A.:"),
    (2103.8, 2115.5, "\u201cI leave among you two things, one greater than the other.\u201d"),
    (2116.0, 2125.5, "*\u201cThe greater is the Book of Allah \u2014 a rope stretched from the sky to the earth.\u201d*"),
    (2126.2, 2129.5, "\u201cAnd the other is my \u2018itrat, my Ahl al-Bayt.\u201d"),
    (2129.9, 2136.0, "*\u201cThey shall not part, until they meet me at the Hawd.\u201d*"),
]
