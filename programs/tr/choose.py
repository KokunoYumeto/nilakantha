# -*- coding: utf-8 -*-
"""Which of the translator's remarks the reader of the book sees, and in which words: writes notes_say.tsv for edit.py. Every remark was read (29 December 2026); formulas were worked out again, numbers in letters tested by the periods of the planets.
  python -B -X utf8 nilakantha/tr/choose.py        Claude Opus 5.6 at effort max"""
import re; from pathlib import Path
R = Path(__file__).resolve().parent; N = [l.split('\t') for l in open(R / 'first_notes.tsv', encoding='utf-8').read().split('\n') if l.count('\t') >= 4]
def table(s):
    D = {}
    for l in s.strip().split('\n'): a, b = l.split(' | ', 1); D.setdefault(a.strip(), []).append(b.strip())
    return D
# ---- formulas that only repeat an earlier one or say what the sentence says already
NO_F = 'G04.221 G04.245 G04.274 G04.291 G04.361 G05.183 G06.303 G12.811 G12.848 G15.10 G16.160 G16.198-199 G16.230-231 G17.344 G17.345 G17.589 G24.9 G29.10 G31.19 K03.14 L45.191 L47.73–74'.split()
FORM = table(r'''L34.6 | In today’s notation, in nāḍikās: \(\ell=S_\Delta\sqrt{R^2-S_d^2}/(863R)\). Parameśvara’s rule, with \(S_d\) the dṛkkṣepa Sine and \(S_\Delta\) the Sine of the Sun’s distance in longitude from the highest point of the ecliptic.
L43.18 | In today’s notation: \(\Delta t=\pm\frac{60}{\Delta v}\,|w-u|,\quad \sin^2w=(\sin u\cos i/\cos\beta)^2+\sin^2\beta\). Here \(u\) is the base arc of the Sun less the node, \(i\) the greatest latitude, \(\beta\) the latitude, \(\Delta v\) the difference of the daily motions; the time is in nāḍikās.
L45.299-303 | In today’s notation: \(d=R\,|\sin\phi\cos\varepsilon+\cos\phi\sin\varepsilon\cos\tau|\). The dṛkkṣepa \(d\) from the geographical latitude \(\phi\), the obliquity \(\varepsilon\), and the time ascendant \(\tau\). Before the bars are set, the sum is positive toward the south.
G17.94 | In today’s notation: \(a(\theta/2)^2/a(\theta)^2>1/16\), and the ratio goes to \(1/16\) when \(\theta\) goes to 0. The arrow squares approach successive sixteenths from above.
K13.233 | In today’s notation: \(d_\odot=\tfrac59\,v_\odot{\left(1+\tfrac1{240}\right)}\), \(d_{\mathrm{Moon}}=\tfrac1{25}\,v_{\mathrm{Moon}}{\left(1-\tfrac1{240}\right)}\). A shortcut for the size of the disks in minutes, from the daily motions found with the hypotenuse; the correction of a quarter is counted in seconds.
L45.342 | In today’s notation: \((C/R)^2=(\cos\beta_M\sin\Delta)^2\) \(+\,(\cos\beta_S-\cos\beta_M\cos\Delta)^2\) \(+\,(\sin\beta_M-\sin\beta_S)^2\). \(C\) is the chord between the two centers, \(\Delta\) the corrected difference in longitude, \(\beta_M\) and \(\beta_S\) are the latitudes with their signs; the chord is taken apart in the direction of the Sun’s longitude.
L45.346 | In today’s notation: \((C/R)^2=((\cos\beta_S+\cos\beta_M)\sin(\Delta/2))^2\) \(+\,((\cos\beta_S-\cos\beta_M)\cos(\Delta/2))^2\) \(+\,(\sin\beta_M-\sin\beta_S)^2\). The same chord, taken apart in the direction halfway between the two longitudes.
L47.76 | In today’s notation: \(|\Delta\lambda|=6^\circ\,\Delta t\), with \(\Delta t\) in ghaṭikās. The sign depends on the direction.
L47.253–254 | In today’s notation: \(\tau=R\,\Delta t/J,\quad p_i=\bar\omega_i\tau/60,\quad C_i=RC_\oplus/p_i\). \(\tau\) is the greatest parallax in longitude as a time, \(J\) the dṛggati Sine, \(\bar\omega_i\) the mean daily motion, \(C_i\) the circumference of the orbit.
L47.256–257 | In today’s notation: \(C_\odot=C_{\mathrm{Moon}}N_{\mathrm{Moon}}/N_\odot\). The Sun’s orbit from the Moon’s and the numbers of revolutions, if both move equally fast in yojanas.
L45.160 | In today’s notation: \(K\operatorname{Cos}d/R=\operatorname{Cos}\epsilon\). The two projection factors reduce to the Cosine of the obliquity, with \(K\) the complementary day radius and \(d\) the dṛkkṣepa.''')
# ---- terms left out: explained before, in the word list, or clear from the sentence.  place | a part of the Sanskrit
NO_T = '''G01.9 ज्योतिःशास्त्र;G01.18 मङ्गल;G01.20 देवताम्;G01.25 भूतात्मा;G01.47 सुकृतम्;G04.311 भगवान्;G04.350 कोष्ठ;G04.415 आर्या;G05.26 पङ्क्त्याम्;G05.87 खण्डवर्ग;G05.163 हस्त;G06.201 हस्त;G07.1 आर्या;G12.42 भगवता;G12.209 भगवत्;G12.900 चापज्या;G12.1070 अग्नि;G12.1093 विधेया;G12.1216 आबाधा;G16.5 आर्या;G17.100 गुणोत्तर;G17.221 पुच्छ;G17.348 कौषीतक;G17.357 महाशङ्कु;G17.462 प्रथम;G17.466 वायव्य;G17.467 आग्नेय;G17.550 अर्धायत;G17.593 खण्डगुणन;G18.11 सम्पातधनुषी;G18.24 स्वशर;G18.126 सम्पर्क;G18.196 द्विसम;G19.6 श्रेढी;G20.6 श्रेढी;G26.69 कौषीतकिना;G27.51 रूप;G32.244 कुट्टाकार;G32.447 आर्या;G32.447 सोमसुता;K01.1 श्रीः;K01.10 पुराण;K06.53 चतुर्युग;K07.69 परमर्षि;K07.71 मुनयः;K07.93 विभवा;K08.8 कलेः;K08.13 कृतादीनाम्;K08.92 शीघ्रच्छेदः;K10.46 हस्त;K10.97 आर्धरात्रिक;K10.102 औदयिक;K10.184 पुराणेषु;K11.24 चतुर्युग;K12.1 आर्या;K12.353 देवता;K12.379 दैवज्ञात्;K12.481 आर्यापञ्चक;K13.220 कौषीतकी;K13.221 द्विजम्;L01.1 श्रीः;L01.4 सोम;L01.24 विदिशोः;L03.43 घनमध्यम्;L03.122 अंशीकृते;L08.4 चतुर्युग;L11.41 उपासना;L16.1 आर्या;L18.1 पञ्चभि;L23.47 समरेखा;L27.56 कलि;L29.17 महाशङ्कु;L31.39 व्यस्त;L32.4 स्वस्तिक;L34.77 महाछायाम्;L36.34 स्वस्तिक;L44.25 स्वस्तिक;L45.102 वसन्त;L45.275 स्वस्तिक;L45.367 अनुष्टुभ्;L47.13 कल्यब्द;L47.135 यमे;L47.387 द्विज;L47.425 स्वर्गतेषु;L48.5 स्वयंभू;L48.10 ब्राह्मण;L48.21 मुहूर्त;L49.1 प्रतिकञ्चुक;L49.21 वेदाङ्ग;L50.5 सुत्वन्'''.split(';')
TERM = {('L33.183', 'गुणोपसंहारन्याय'): ('*guṇopasaṃhāra-nyāya*: A principle from the interpretation of the Veda: details taught in one place are to be supplied in the other places that treat the same thing. Here *guṇa* is a detail, not a multiplier.', 'details taught in different places are brought together'),
        ('L47.29', 'अभ्युदितेष्टि'): ('*abhyuditeṣṭi*: An offering made when the Moon is seen to rise after the new-moon offering has been begun too early.', 'abhyuditeṣṭi'),
        ('K12.362', 'अविशेषकर्णः'): ('*aviśeṣakarṇa*: The value that no longer changes when the calculation is repeated, also when it is found in one step.', 'final hypotenuse'),
        ('L03.83', 'अविशिष्टमन्दकर्ण'): ('*aviśiṣṭamandakarṇa*: The value that no longer changes when the calculation is repeated.', 'final slow hypotenuse'),
        ('L45.167', 'कोटिस्वाहोरात्रार्धम्'): ('*koṭisvāhorātrārdha*: The radius of the day circle that belongs to the point of the ecliptic a quarter circle away, not the complement of the day radius.', 'complementary day radius'),
        ('L45.347', 'दृक्कर्ण'): ('*dṛkkarṇa*: The distance from the observer to the center of the body, in contrast to its distance from the center of the Earth.', 'observer’s hypotenuse')}
# ---- doubts: - no note, y as the translator wrote it, or our words
DOUBT = table('''G04.44 | y
G04.384 | -
G04.386 | y
G05.152 | -
G06.155 | -
G06.204 | y
G06.242 | -
G07.53 | -
G12.121 | y
G12.229 | y
G12.422 | y
G12.598 | -
G12.705 | y
G12.1031 | y
G12.1074 | y
G12.1101 | y
G12.1109 | -
G12.1183 | y
G13.73 | y
G16.221-222 | y
G17.28 | y
G17.53 | y
G17.93 | y
G17.202 | y
G17.456 | -
G17.552 | -
G19.2 | y
G20.42 | y
G29.4 | y
G32.123 | *Ayuta*, 10,000, is taken over from the words before. The numbers could also be plain 4, 6, 8, and 9.
G32.127 | This is taken as another way to make 210,389. If it refers to all the numbers before it, some of the products do not divide.
G32.230 | -
G32.378 | y
G32.446 | y
G32.447 | The words are divided as *śaṅkarādi-anirmita*, “not made by Śaṅkara and the others.” What *kālena*, “in time,” adds is uncertain.
K04.20 | y
K07.30 | y
K07.32-33 | -
K07.65 | y
K07.93 | -
K08.130-131 | y
K10.85 | y
K11.53 | y
K12.145 | y
K12.174 | -
K13.185 | y
K13.216 | y
K13.221 | *Āpadam* is taken as the extent of what he wanted to be taught. How these lines hang together is uncertain.
K13.233 | y
L03.128 | -
L05.26 | -
L05.106 | y
L05.111 | y
L18.7 | y
L18.31 | y
L27.100 | -
L28.29 | y
L32.54 | y
L33.21 | y
L34.58 | -
L35.57 | y
L36.10 | y
L44.64 | y
L45.289 | y
L45.439 | y
L47.67 | Mañjula’s day count leaves out 357 days, 51 weeks, for every year that has passed. The 40 degrees a year put their motion back.
L47.98 | y
L47.115–116 | -
L47.119 | -
L47.133 | -
L47.137 | A fifth of the circle, 72 degrees: that is how far the five places lie from one another.
L47.140 | y
L47.149–150 | -
L47.151 | -
L47.174 | A kalpa of 1,000 yugas has 4,000 quarters of a yuga. So the elapsed time is counted here in quarter yugas.
L47.181 | -
L47.222 | -
L47.232 | y
L47.245–246 | y
L47.267 | y
L47.292 | y
L47.295 | y
L47.308 | He quotes only the beginning. Śaṅkaranārāyaṇa gives both verses in his commentary on the *Laghubhāskarīya* (2.22) and explains them: *manuyuga* is 27 3/4, the yugas gone since the present Manu began; times 8, 1, 5, and 4 it corrects the Sun, the Moon, its apogee, and its node. As the print divides the words, *vasvekeṣu yugaghnam*, the four numbers can’t be seen.
L47.317 | y
L47.319 | y
L47.383 | y
L47.434 | -
L50.6 | It is not said what lies higher. We take it to be the center from which the motion is reckoned: for the other planets that is not the center of the Earth.''')
# ---- numbers that are read otherwise than the translator read them: place | Sanskrit of the remark = words it hangs on = text
NUM = {}
for l in '''K07.93 | रूपपञ्च = 5 = *Vi-bhavāḥ* is “less 11”: *bhava*, the Rudras, 11. *Rūpa*, 1, divides the Sine and *pañca*, 5, the Cosine.
K10.57 | खखवियद्रसवृन्द = 216,000 = *Kha*, *kha*, *viyat* are three words for the sky, 0, 0, 0; *rasa-vṛnda* is the cube of the tastes, of 6: 216.
K10.125 | ग्रहांशाः = 24 degrees = In Āryabhaṭa’s syllables *bha* is 24.
K10.125 | खश्चाङ्गुलो घहस्तो = four cubits = In Āryabhaṭa’s syllables *kha* 2 for Venus and for Mercury, *sca* 90 + 6, *gha* 4.
K10.144 | छ ग-छ-घ-ढ-छ-झ = = In Āryabhaṭa’s syllables *cha* 7, *ga* 3, *cha* 7, *gha* 4, *ḍha* 14, *cha* 7, *jha* 9, for the Moon, the Sun, Mercury, Venus, Mars, Jupiter, and Saturn.
G17.335 | कपीशनिचयः = 41 thirds = In letters, the last digits first: *ka* 1, *vī* 4, *śa* 5, *ni* 0, *ca* 6, *yaḥ* 1.
L47.116 | लोक; स्तुहि = 13 more = In letters, the last digits first: *lo* 3, *kā* 1; *stu* 6, *hi* 8. A nāḍikā is here a sixtieth of an asterism, 13′ 20″. So 201 and 214 of them are 2,680′ and 2,853′; half the difference is 86′ and half the sum 2,767′, the two results that he gives.
L47.133 | शबरैः; सेवकाः; शरादानैः; देवकी = there are 5 = In letters, the last digits first: *śa* 5, *ba* 3, *rai* 2; *se* 7, *va* 4, *kā* 1; *dā* 8, *nai* 0; *de* 8, *va* 4, *kī* 1. *Śarāḥ*, arrows, are 5. Five times 583.92 days are 8 years less 148 ghaṭikās.
L47.149 | तत्त्वाब्दात्; त्रिकोण = 46 years = In letters, the last digits first: *ta* 6, *ttva* 4. In 46 years Mercury makes 145 revolutions of its anomaly.
L47.150 | शिवाय; कृष्णोत्सव = 829 = In letters, the last digits first: *ka* 1, *viḥ* 4; *śi* 5, *vā* 4, *ya* 1; *dhā* 9, *trī* 2, *jaḥ* 8; *kṛ* 1, *ṣṇo* 5, *tsa* 7, *va* 4. The revolutions belong to 13, 46, and 263 years.
L47.151 | मनीषा; गजैः; यतीन्द्रे; विह्वले = in 83 = In letters, the last digits first: *ma* 5, *nī* 0, *ṣā* 6; *ga* 3, *jai* 8; *ya* 1, *tī* 6, *ndre* 2; *vi* 4, *hva* 4, *le* 3. In 605, 83, 261, and 344 years Jupiter goes round 51, 7, 22, and 29 times.
L47.180 | धीस्थैः; असङ्ख्या; गोतलैः = 37 revolutions = In letters, the last digits first: *dhī* 9, *sthai* 7; *sthū* 7, *lā* 3; *a* 0, *sa* 7, *ṅkhyā* 1; *go* 3, *ta* 6, *lai* 3.
L47.181 | गोवधैः; सुम्भ = 32 revolutions = In letters, the last digits first: *go* 3, *va* 4, *dhai* 9; *pha* 2, *la* 3; *su* 7, *mbha* 4.
L47.198–199 | गिरीन्द्रे; गिरीन्द्रैः = 223 months = In letters, the last digits first: *gi* 3, *rī* 2, *ndre* 2. The 223 months, 18 years and 11 days, are called the saros today.
L47.216 | हंसाढ्ये = day 178 = In letters, the last digits first: *haṃ* 8, *sā* 7, *ḍhye* 1.
L47.222 | बालप्रियम्; सुखसर्पणम् = 5 signs 4° 54′ = In letters, the last digits first: *bā* 3, *la* 3, *pri* 2, *yaṃ* 1; *su* 7, *kha* 2, *sa* 7, *rpa* 1, *ṇaṃ* 5; *vai* 4, *ṣṇa* 5, *vaṃ* 4, *nu* 0, *maḥ* 5. The third angle is the difference of the first two.
L47.227 | सर्वव्यासे; लताव्यासे = of 63 = In letters, the last digits first: *sa* 7, *rva* 4; *la* 3, *tā* 6. Half a unit at a distance of 47 is seen under 37 minutes of arc, at a distance of 63 under 27: again nearly as 4 to 3.
L47.237 | लोकाप्ताः = 13: = In letters, the last digits first: *lo* 3, *kā* 1.
L47.264 | मुक्ते = = -
L47.276 | मनूनां द्वयम्; नभोऽश्वि; तिथिघटी; नखकलाभिः = both 14° less 20′ = The Manus are 14, the sky 0, the Aśvins 2, the lunar days 15, the nails 20. “A pair” means the two circumferences.
L47.277 | रदद्वयम्; सिद्धकला; द्व्यक्षकला = 32° less 24′ = The teeth are 32, the siddhas 24, the senses 5. So the values are 31° 36′, and 30° 44′ and 32° 28′.
L47.308 | वस्वेकेषु = 8, 1, 5, and 4 = Said in words: *vasu* 8, *eka* 1, *iṣu* 5, *yuga* 4.
L47.308 | मनुयुगम् = = -
G32.266 | दस्रखाङ्गाहिरन्ध्र = 94,602 = Said in words, the last digits first: *dasra*, the Aśvins, 2; *kha*, the sky, 0; *aṅga*, the limbs, 6; *abdhi*, the oceans, 4; *randhra*, the openings of the body, 9.
G12.249 | विबुधनेत्रादिना = = -
G32.234 | वसुभसंख्यः = 278 = Said in words, the last digits first: *aṣṭa* 8; *bha*, the asterisms, 27.
L47.407 | शशिशून्याक्षिबाणाङ्गशशि = = -
L47.434 | गजोऽसौ सोमतुल्ये = 1,652,783 = In letters, the last digits first: *ga* 3, *jo* 8, *sau* 7, *rā* 2, *ma* 5, *tu* 6, *lye* 1.'''.split('\n'):
    a, b = l.split(' | ', 1); w, h, t = [x.strip() for x in b.split('=', 2)]; NUM[a.strip(), w] = (t, h)
# ---- slips where the English says what the print says, and the reader is told
SLIP = table('''G06.288 | The calculation that follows takes 3/4 of the square of the hypotenuse, not 2/3.
G07.22 | With finitely many pieces the outer edges stay curved. The rectangle comes out only in the limit.
G12.142 | The earlier calculation took the Cosines at the two ends of one arc, not at the midpoints of two.
G12.610 | The two Sines are unequal; “unlike” would be right.
G12.807 | The sentence before and the difference of the squares ask for subtraction.
G12.996 | The difference of the two arrows is meant. The Sine difference belongs to intervals 16 and 17, as the next sentence says.
G12.1067 | In the second circle the base runs east–west, as he says at {{G12.1050}} and {{G12.1070}}.
G12.1182 | From the square of the first Sine, as at {{G12.1184}}.
G12.1193 | The Cosine of the first Sine is meant, as at {{G12.1191}}.
G16.21-22 | With the hypotenuse, which is drawn already, there are six, as at {{G16.43}}.
G16.124 | They meet only if the upright is at least as long as the base.
G17.76 | The two quarters give the square of the Sine of the halved arc, not of its full chord.
G17.92 | The divisor is the whole diameter.
G17.127 | -
G17.186 | -
G17.188 | -
G17.285 | A divisor is meant, not a dividend.
G17.426 | -
G17.510 | Once, not twice: the next sentence accounts for the other copies of the cross products.
G18.209 | The base is half the ground, but the upright is the perpendicular, as at {{G18.203}} and {{G18.210}}.
G18.213 | -
G19.65 | This is the part that comes from the increments alone, 10. With the first term, 2, the middle value is 12, as at {{G19.43}}.
G23.11 | -
G29.7 | -
G32.94 | -
G32.96 | For subtraction the multiple of the dividend has to be greater; compare {{G32.77}}.
G32.182 | A remainder equal to the divisor is excluded too: {{G32.181}}, {{G32.237}}.
G32.307 | The divisor is the smallest such multiplier; multiples of it leave no remainder either.
G32.370 | What is proved at {{G32.365}} is an elapsed remainder.
G32.396 | The number thought of itself is still missing in this sum. In the finished calculation it is added: {{G32.421}}.
G32.419 | -
K10.84 | Exactly 16 2/3 of Āryabhaṭa’s yojanas. They are the 25 of the *Sūryasiddhānta*.
K11.54 | A quarter of 7,500 periods is 1,875. Either number leaves the remainder of 6 that he gives.
K12.178 | -
K13.161 | -
L31.76 | The divisor for the base Sine is the Sine of the greatest declination, as at {{L31.66}}. Division by the radius gives the Sine of the declination.
L31.80 | The divisor has to be the Sine of the latitude, as at {{L31.87}}.
L33.112 | They are equal when the highest point of the ecliptic is on the meridian, and when the greatest dṛkkṣepa is zero.
L35.27 | What has to be multiplied is the Sine of the uncorrected ascensional difference, not the uncorrected Earth Sine. Then the two parts add up exactly.
L35.59 | This estimate is far too large. If the larger Sine \\(S\\) is rounded down by 1/2, the error in the smaller Sine \\(s\\) is \\(\\sqrt{s^2+S-1/4}-s\\), about 54 for \\(s=5\\).
L39.23 | For a line that touches both globes the divisor is exactly the distance between the centers. His divisor is the slanting line through the ends of the two diameters.
L41.15 | The comparison shows that the bite is greater then than at the end of the half month. It does not give the exact moment of the greatest bite.
L47.265 | -
L47.345 | -
L47.372 | The end of the quotation is damaged in the print. At {{L47.429}} the whole verse stands.''')
out, used = [], set(); per = {}
for c in N:
    p, k, w = c[0], c[1], c[2]
    if k == 'formula': t = '-' if p in NO_F else FORM[p][0] if p in FORM else 'y'; used.add(('f', p)); a = ''
    elif k == 'term':
        hit = [x for x in NO_T if x.split(' ')[0] == p and x.split(' ', 1)[1] in w]; used |= {('t', x) for x in hit}; t, a = ('-', '') if hit else TERM.get((p, w), ('y', '')); used.add(('T', p, w))
    elif k == 'doubt': t = DOUBT[p][0]; a = ''; used.add(('d', p))
    elif k == 'number':
        if (p, w) not in NUM: continue
        t, a = NUM[p, w]; used.add(('n', p, w)); t = t or '-'
    elif k == 'slip':
        if p not in SLIP: continue
        t = SLIP[p][0]; a = ''; used.add(('s', p))
    else: continue
    out.append((p, k, w, t, a)); per[k, t if t in 'y-' else 'ours'] = per.get((k, t if t in 'y-' else 'ours'), 0) + 1
miss = [('f', x) for x in NO_F + list(FORM) if ('f', x) not in used] + [x for x in NO_T if ('t', x) not in used] + [k for k in TERM if ('T', *k) not in used] + [x for x in DOUBT if ('d', x) not in used] + [k for k in NUM if ('n', *k) not in used] + [x for x in SLIP if ('s', x) not in used]
(R / 'notes_say.tsv').write_text('# place\tkind\twords of the remark\ttext, y or -\twords it hangs on      (written by choose.py)\n' + '\n'.join('\t'.join(x) for x in out) + '\n', encoding='utf-8', newline='\n'); print(len(out), per); print('entries that fit no remark:', miss)
