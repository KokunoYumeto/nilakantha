# -*- coding: utf-8 -*-
"""Nilakantha: what the translator is told about the book and its words.   python -B -X utf8 nilakantha/tr/terms.py  checks every quotation against its source
QUOTES: word -> what the old authors say, in Sanskrit. ('file', 'text in Latin letters as it stands in the file', label): from the texts of the Goettingen collection in ../sources, turned into Devanagari by tools/iast.py;
        ('N', 'G13.53', 'words'): Nilakantha himself, by passage and sentence (tr/units.json).
TERMS: group -> (Sanskrit, English, remark).      Claude Opus 5.6 at effort max, 28 December 2026"""
import json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent.parent / 'tools')); import iast

BOOK = """This is the commentary on the Āryabhaṭīya by Nīlakaṇṭha of Kerala, who had pressed the soma, written in the early sixteenth century, when he was an old man. A thousand years before, Āryabhaṭa had put mathematics and astronomy into 108 short verses. Nīlakaṇṭha had learned the science from Dāmodara, the son of that Parameśvara who tested eclipses and meetings of planets with instruments for fifty-five years. He explains three chapters: mathematics, the reckoning of time with the motion of the planets, and the sphere. What he wants is that the reader sees why every rule is right. He cuts figures apart and lays the pieces together again, piles up series like bricks, builds the sphere from hoops and strings, says what has to be looked at in the sky, because old numbers drift away from it, and what later generations will have to test again. He writes as he taught, in talk: he says something, somebody objects, he answers; "Why?" "How then?" "True, but ..."; he takes up the words of the verse and says what each is there for. He is at home in grammar, logic and the reading of the Veda, and he quotes with pleasure, among others Mādhava of Saṅgamagrāma, many of whose verses are known only through this book. The text is that of the prints of Trivandrum (1930, 1931, 1957)."""

A, T, NB, SB, SO, MB, MA, NI = 'amara', 'annaMbhatta', 'nyAyasUtra-comm', 'jaimini', 'AryabhaTIya-comm', 'vyAkaraNamahAbhASya', 'manusmRti', 'nirukta'
QUOTES = [
 ('ज्या; चाप; शर; कोटि', [(A, "lastakastu dhanurmadhyaṃ morvī jyā śiñjinī guṇaḥ", 'अमरकोशः 2'), (A, 'koṭirasyāṭanī', 'अमरकोशः 2, धनुषः')]),
 ('न्याय; युक्ति; उपपत्ति; वासना', [(NB, 'pramāṇair arthaparīkṣaṇaṃ nyāyaḥ', 'वात्स्यायनः, न्यायभाष्यम् 1.1.1'), ('N', 'L47.2', 'अयं न विप्रतिपत्तियोग्यः, स्वसंवेद्यत्वाद् युक्तीनाम् ।'), ('N', 'L49.7', 'अतोऽर्थात्मना सदा सत्यमेवेदं न्यायानां कदाचिदप्यबाध्यत्वात् ।')]),
 ('अनुमान; लिङ्ग; व्याप्ति', [(T, 'yatra yatra dhūmas tatrāgnir iti sāhacaryaniyamo vyāptiḥ', 'अन्नम्भट्टः, तर्कसङ्ग्रहः'), ('N', 'K09.6', None)]),
 ('आप्त', [(NB, 'āptaḥ khalu sākṣātkṛtadharmā yathādṛṣṭasyārthasya cikhyāpayiṣayā prayukta upadeṣṭā', 'वात्स्यायनः, न्यायभाष्यम् 1.1.7'), (NB, 'ṛṣyāryamlecchānāṃ samānaṃ lakṣaṇam', 'तत्रैव')]),
 ('सम्प्रदाय; संवाद', [('N', 'G28.8', None), (A, 'āmnāyaḥ saṃpradāyaḥ', 'अमरकोशः 3')]),
 ('अर्थवाद; अन्यपर', [(SB, 'stutiśabdāḥ stuvantaḥ kriyāṃ prarocayamāṇā anuṣṭhātṝṇām upakariṣyanti kriyāyāḥ', 'शबरः, मीमांसाभाष्यम् 1.2.7'), ('N', 'L11.35', None)]),
 ('अतिदेश', [(SB, 'atideśo nāma ye paratra vihitā dharmās tam atītyānyatra teṣāṃ deśaḥ. yathā devadattasya bhojanavidhiṃ kṛtvā', 'शबरः, मीमांसाभाष्यम् 7.1.12'), (SB, "tam eva vidhiṃ yajñadatte 'tidiśati, devadattavad yajñadatto bhojayitavya iti", 'तत्रैव')]),
 ('लोक; वृद्धव्यवहार', [('N', 'L47.38', None), ('N', 'L47.41', None)]),
 ('अधः; गुरुद्रव्य', [('N', 'G13.53', None), ('N', 'G13.56', None)]),
 ('मेधी', [(A, 'puṃsi medhiḥ khale dāru nyastaṃ yat paśubandhane', 'अमरकोशः 2'), (SO, 'medhī iva sthitā', 'सोमेश्वरः, आर्यभटीयभाष्यम् 3.15')]),
 ('प्रवह', [('N', 'K07.50', None)]),
 ('नरक; बडवामुख', [(NI, 'narakam.nyarakam.nīcair.gamanam', 'यास्कः, निरुक्तम् 1.11'), ('N', 'L12.6', None)]),
 ('देव; असुर', [(A, 'śukraśiṣyā ditisutāḥ pūrvadevāḥ suradviṣaḥ', 'अमरकोशः 1, असुराः')]),
 ('तमः; ग्रहण', [(SO, 'chādayati śaśī sūryam, śaśinam mahatī ca bhūcchāyā', 'आर्यभटीयम् 4.37'), ('N', 'L37.16', None)]),
 ('मति', [(SO, 'matiguṇam, svabuddhiguṇam iti arthaḥ', 'भास्करः, आर्यभटीयभाष्यम् 2.32'), ('N', 'G32.27', None)]),
 ('दैवज्ञ; सांवत्सर; नक्षत्रसूचक', [(A, 'sāṃvatsaro jyautiṣiko daivajñagaṇakāvapi', 'अमरकोशः 2'), ('N', 'L48.27', None)]),
 ('सोमसुत्वन्', [(A, 'sutvā tvabhiṣave kṛte', 'अमरकोशः 2')]),
 ('द्विज; द्विजाति', [(MA, "mātur agre 'dhijananaṃ dvitīyaṃ mauñjibandhane", 'मनुस्मृतिः 2.169')]),
 ('मङ्गल', [(MB, 'maṅgalādīni maṅgalamadhyāni maṅgalāntāni hi śāstrāṇi prathante vīrapuruṣāṇi ca bhavanti āyuṣmatpuruṣāṇi ca', 'पतञ्जलिः, महाभाष्यम् 1.3.1')]),
 ('प्रतिकञ्चुक', [(SO, 'asya pratikañcukam pratibimbam yaḥ karoti', 'सोमेश्वरः, आर्यभटीयभाष्यम् 4.50')]),
]

TERMS = [
 ('The talk', [
  ('ननु', 'But ...?', 'An objection from somebody who listens.'),
  ('सत्यम्; मैवम्; नैष दोषः', 'True.; No.; There is nothing wrong with that.', ''),
  ('उच्यते', 'Here is the answer.', 'Or: I will tell you. Vary it as the talk runs, or leave it to the answer itself where that is clear.'),
  ('कुतः; कथम्; कथं पुनः', 'Why?; How?; How then?', ''),
  ('तद्यथा; तथाहि; किञ्च; यद्वा, अथवा; इतरथा, अन्यथा', 'like this; for, you see; besides; or else; otherwise', ''),
  ('इत्यर्थः; इति भावः; एतदुक्तं भवति', 'that is what it means; that is the idea; what this says is', ''),
  ('अत आह; अतएवाह', 'and so he says; that is why he says', 'He is Āryabhaṭa, or whoever is quoted.'),
  ('द्योत्यते; सूचितम्', 'shows; is hinted at', '')]),
 ('The book', [
  ('सूत्र', 'sūtra', 'A teaching in its shortest form, here a verse of Āryabhaṭa. In a figure सूत्र is a string or a line.'),
  ('पाद', 'chapter', 'गणितपादः the chapter on mathematics, कालक्रियापादः the chapter on the reckoning of time, गोलपादः the chapter on the sphere, गीतिकापादः the chapter in gītikā verses. Otherwise पाद is a quarter, of a verse or of a circle.'),
  ('शास्त्र; सिद्धान्त; तन्त्र; करण', 'science, treatise; siddhānta; treatise; handbook', 'शास्त्र is a body of teaching. करण is also the half of a lunar day.'),
  ('आचार्य', 'the master', 'Without a name: Āryabhaṭa.'),
  ('गणित; ग्रहगणित; लौकिकगणित', 'mathematics, calculation; the calculation of the planets; everyday mathematics', ''),
  ('गोलविद्; युक्तिविद्; न्यायविद्', 'one who knows the sphere; one who knows the reasons; one who knows the principles', ''),
  ('ब्रह्मन्; परं ब्रह्म; स्वयम्भू', 'Brahmā; the highest Brahman; the Self-born', ''),
  ('सत्या देवता', 'the truest divinity', 'In the verse with which Āryabhaṭa begins his first chapter.'),
  ('देवता; देव, अमर, सुर; असुर; पितृ; ऋषि, मुनि', 'divinity; the shining ones; the elder ones; the ancestors; sage', 'The Sanskrit word in the notes (kind: term) at its first place.'),
  ('प्रसाद', 'kindness', 'Of a divinity: what it gives because it is well disposed.'),
  ('नरक; स्वर्', 'the world below; the bright world above', 'Never hell or heaven.'),
  ('श्रुति; स्मृति; आगम; मीमांसा', 'the Veda; the remembered teachings; tradition; Mīmāṃsā', 'In a figure श्रुति is the hypotenuse.'),
  ('सुकृत; पाप', 'the good that somebody has done; the bad', ''),
  ('वेदाङ्ग; विद्यास्थान; द्विज', 'limb of the Veda; branch of knowledge; twice-born', ''),
  ('जगदण्ड; ब्रह्माण्ड', "the cosmic egg; Brahmā's egg", 'The world with its shell.'),
  ('योजन; अङ्गुल', 'yojana; fingerbreadth', 'Measures of length.')]),
 ('Reasoning', [
  ('युक्ति', 'reason, reasoning', 'Why a rule is right.'),
  ('उपपत्ति; वासना', 'proof', ''),
  ('न्याय', 'principle', 'त्रैराशिकन्याय the principle of the rule of three, भुजाकोटिकर्णन्याय the principle of base, upright and hypotenuse.'),
  ('प्रमाण; प्रत्यक्ष; अनुमान; आप्त', 'means of knowledge; perception, what one sees; inference; somebody whose word can be relied on', 'In the rule of three प्रमाण is the measure.'),
  ('लिङ्ग; व्याप्ति', 'sign; invariable connection', ''),
  ('अर्थवाद; अन्यपर', 'words of praise; meant for something else', ''),
  ('अतिदेश; उपलक्षण', 'is carried over; stands for others of its kind as well', ''),
  ('अनवस्था; चक्रक', 'a regress without end; going round in a circle', ''),
  ('परीक्षा; परीक्ष्य', 'testing; by testing', 'By looking at the sky, often with an instrument.'),
  ('दृक्; दृक्संवाद, दृक्साम्य; संवाद', 'seeing, the eye; agreement with what one sees; agreement', ''),
  ('विप्रतिपत्ति, विसंवाद', 'disagreement', ''),
  ('छेद्यक', 'drawing', 'A figure drawn to show something.')]),
 ('Numbers', [
  ('त्रैराशिक; प्रमाण, फल, इच्छा, इच्छाफल', 'rule of three; the measure, the fruit, the wish, the fruit of the wish', 'If the measure gives this fruit, what does the wish give? Elsewhere फल is the result.'),
  ('गुण्य; गुणकार, गुणक; संवर्ग, घात, वध, हति, अभ्यास', 'multiplicand; multiplier; product', ''),
  ('हार्य, भाज्य; हारक, हार, भागहार, भाजक; लब्ध, आप्त', 'dividend; divisor; quotient', ''),
  ('वर्ग, कृति; मूल, पद; घन; घनमूल', 'square; square root; cube; cube root', ''),
  ('ओज, विषम; युग्म, सम; वर्गस्थान, अवर्गस्थान', 'odd; even; square place, non-square place', 'Of the places of the digits.'),
  ('करणी', 'surd', 'A number given by its square, because the root does not come out.'),
  ('निरवयव; सावयव; निःशेष', 'with nothing left over; with something left over; without remainder', 'Literally without parts, with parts: whether a measure fits a whole number of times.'),
  ('अंश; छेद; सवर्णन', 'part, numerator; denominator; bringing to one kind', 'To one denominator.'),
  ('योग; अन्तर, विश्लेष, विशेष', 'sum; difference', ''),
  ('धन; ऋण; क्षेप; संस्कार', 'positive, added; negative, subtracted; additive; correction', ''),
  ('स्थूल, स्थौल्य; सूक्ष्म; आसन्न', 'rough, roughness; exact; close', 'आसन्न is what Āryabhaṭa says of his number for the circle.'),
  ('विपरीतकर्म; परिकर्म', 'working backwards; operation', ''),
  ('मूल; मूलफल; फल', 'capital; interest on the capital; interest', 'Only where he speaks of money.')]),
 ('Figures', [
  ('क्षेत्र; फल, क्षेत्रफल; घन; घनफल', 'figure; area; solid; volume', 'क्षेत्र beside काल, time, is space.'),
  ('समवृत्त', 'evenly round circle', ''),
  ('त्र्यश्र; जात्यत्र्यश्र; समचतुरश्र; आयतचतुरश्र; चतुरश्र', 'triangle; right triangle; square; rectangle; quadrilateral', 'चतुरश्र alone is often a square or a rectangle, as the place shows.'),
  ('षडश्रि; द्वादशाश्रि', 'pyramid with six edges; solid with twelve edges', ''),
  ('भूमि, भू; मुख; बाहु, भुजा; पार्श्व', 'ground; face; side; side', 'A triangle or a quadrilateral stands on its ground; the face is the side opposite.'),
  ('भुजा, दोः; कोटि; कर्ण, श्रुति', 'base; upright; hypotenuse', 'Of a right triangle: base and upright are the two sides at the right angle, however they lie. कर्ण in a quadrilateral is the diagonal.'),
  ('लम्ब, अवलम्बक', 'perpendicular; plumb line', 'Plumb line where a weight hangs on a string.'),
  ('आयाम; विस्तार; उत्सेध', 'length; width; height', ''),
  ('केन्द्र; परिधि, परिणाह; व्यास, विष्कम्भ; व्यासार्ध', 'center; circumference; diameter; radius', ''),
  ('सम्पात, पात', 'crossing', 'Where lines or circles meet.'),
  ('तुल्यस्वभाव; तुल्याकार', 'of the same nature; of the same shape', 'He explains himself what he means; today we say similar.'),
  ('व्यस्तदिक्क; तिर्यक्, तिरश्चीन; समतिरश्चीन', 'at right angles; slanting, across; straight across', ''),
  ('विप्रकर्ष; अन्तराल, विवर', 'distance; the space between', ''),
  ('अधः; ऊर्ध्वम्', 'down, below; up, above', ''),
  ('शलाका; बिन्दु; कर्कट; मत्स्य', 'rod; point; compasses; fish', 'The fish is the lens between two circles.')]),
 ('Bow and string', [
  ('चाप, धनुः', 'arc', 'Bow where he explains the words.'),
  ('ज्या, जीवा, गुण, मौर्वी, ज्यार्ध, अर्धज्या', 'Sine', 'With a capital, because it is a length: half the string of the double arc. Where he explains the words, say string and half string.'),
  ('समस्तज्या', 'full chord', ''),
  ('खण्डज्या, ज्याखण्ड; पिण्डज्या', 'Sine difference; tabular Sine', ''),
  ('कोटिज्या; शर, बाण; उत्क्रमज्या', 'Cosine; arrow; Versed Sine', 'The arrow stands between the middle of the string and the bow.'),
  ('त्रिज्या', 'Radius', 'With a capital: the Sine of three signs, 3438 minutes.'),
  ('चापीकरण', 'turning a Sine into its arc', '')]),
 ('Series and the grinding', [
  ('श्रेढी; गच्छ, पद; आदि, मुख; चय, उत्तर; अन्त्यधन; मध्यधन; सर्वधन', 'series; number of terms; first term; common difference; last term; middle term; sum of all terms', ''),
  ('चितिघन; वर्गचितिघन; घनचितिघन; चितिवर्ग', 'the pile; the pile of squares; the pile of cubes; the square of the pile', 'चिति is a pile of bricks in layers. The word चितिवर्ग means the square of 1 + 2 + 3 + ...'),
  ('कुट्टाकार; अग्र; अधिकाग्र, ऊनाग्र', 'the grinding; remainder; the greater remainder, the smaller remainder', 'Note at its first place: usually called pulverizer, after Colebrooke, 1817.'),
  ('अपवर्तन; दृढ', 'reduction; reduced', 'दृढ is firm: nothing divides both any more.'),
  ('मति; वल्ली', 'the number thought of; creeper', 'The creeper is the column of quotients, one hanging below the other.')]),
 ('Time', [
  ('सौर; चान्द्र; सावन; आर्क्ष, नाक्षत्र', 'solar; lunar; civil; sidereal', ''),
  ('तिथि; पर्वन्; अधिमास; अवम, ऊनरात्र, तिथिप्रलय', 'lunar day; new or full moon; intercalary month; omitted lunar day', ''),
  ('नाडिका, घटिका; विनाडिका; प्राण, असु', 'nāḍikā, ghaṭikā; vināḍikā; breath', 'A 60th of a day, a 60th of that, a sixth of that. In the time of one breath the sky turns by one minute of arc.'),
  ('अहर्गण, द्युगण; भगण; युग; कल्प; मन्वन्तर', 'number of days elapsed; revolution; yuga; kalpa; age of a Manu', ''),
  ('शाक, शकाब्द; ध्रुवक', 'Śaka year; epoch constant', 'Śaka years are counted from 78 CE. The epoch constant is the position on the day from which one calculates.'),
  ('अयन; अयनचलन; विषुवत्', 'half of the year, solstice; shift of the solstices; equinox', ''),
  ('प्रतिपत्ति, छेद', 'beginning, end', 'Of a lunar day and the like.')]),
 ('The sphere', [
  ('गोल; भूगोल; भगोल; खगोल; वायुगोल; दृग्गोल', 'sphere; globe of the Earth; sphere of the stars; sphere of the sky; sphere of the wind; sphere of the observer', ''),
  ('ज्योतिश्चक्र, भचक्र; भपञ्जर', 'circle of the stars; cage of the stars', ''),
  ('प्रवह', 'Pravaha', 'The wind that carries the stars round.'),
  ('घटिकामण्डल, विषुवन्मण्डल; अपक्रममण्डल, अपमण्डल; विक्षेपमण्डल', 'equator; ecliptic; inclined circle', 'The inclined circle is the path of the Moon or of a planet.'),
  ('क्षितिज; उन्मण्डल; सममण्डल; दक्षिणोत्तरमण्डल; दृङ्मण्डल; स्वाहोरात्र', "horizon; six o'clock circle; prime vertical; meridian; vertical circle; day circle", ''),
  ('स्वस्तिक', 'cross', 'The point where great circles cross on the sphere. The Sanskrit word in the notes at its first place.'),
  ('खमध्य; ध्रुव; राशिकूट', 'zenith; pole; pole of the ecliptic', 'At the राशिकूट the twelve signs come together.'),
  ('राशि; भाग, अंश; कला, लिप्ता; विकला; तत्परा', 'sign; degree; minute; second; third', 'With numbers राशि is a number or a quantity.'),
  ('अपक्रम, क्रान्ति; विक्षेप; अक्ष; लम्बक', 'declination; latitude; geographical latitude; colatitude', ''),
  ('द्युज्या; क्षितिज्या; चर; अर्काग्रा', 'day radius; Earth Sine; ascensional difference; Sine of the amplitude', ''),
  ('शङ्कु; छाया; दृग्ज्या; शङ्क्वग्र', 'gnomon, Sine of the altitude; shadow; Sine of the zenith distance; base of the gnomon', ''),
  ('लग्न; मध्यलग्न; दृक्क्षेपलग्न', 'ascendant; the point of the ecliptic on the meridian; the highest point of the ecliptic', ''),
  ('दृक्क्षेप; दृग्गति', 'dṛkkṣepa; dṛggati', 'They stay. दृक्क्षेप: how far the ecliptic stands from the zenith; दृग्गति belongs to it as the upright to the base.'),
  ('मध्यज्या; उदयज्या', 'middle Sine; rising Sine', ''),
  ('लम्बन; नति', 'parallax in longitude; parallax in latitude', ''),
  ('वलन; आक्ष; आयन; दृक्कर्म', 'deflection; from the geographical latitude; from the solstices; correction for the observer', '')]),
 ('The circles of the planets', [
  ('ग्रह; ताराग्रह; नक्षत्र, भ', 'planet; star-planet; star, asterism', 'Sun and Moon are planets too; the five others are the star-planets.'),
  ('मध्यम; स्फुट; स्फुटमध्यम', 'mean, mean planet; true, true planet; true mean planet', 'मध्य alone often means the same. The true mean planet is corrected for the slow apogee only.'),
  ('मन्दोच्च; शीघ्रोच्च; उच्च; नीच; पात', 'slow apogee; fast apogee; apogee; perigee; node', 'उच्च is high and नीच low; say so where he explains the words.'),
  ('कक्ष्या; कक्ष्यामण्डल; प्रतिमण्डल; उच्चनीचवृत्त', 'orbit; orbit circle; eccentric circle; circle of high and low', 'The orbit circle has its center in the center of the Earth. The circle of high and low is what is called epicycle today.'),
  ('मन्दवृत्त; शीघ्रवृत्त; कर्णवृत्त', 'slow circle; fast circle; circle of the hypotenuse', ''),
  ('केन्द्र; भुजाफल, दोःफल; कोटिफल; अन्त्यफल; पद', 'anomaly; base result; upright result; greatest result; quadrant', ''),
  ('विपरीतकर्ण; अविशेष; सकृत्', 'inverse hypotenuse; repeating until nothing changes; in one step', ''),
  ('गति, भुक्ति, भोग; वक्र; अनुलोम; प्रतिलोम', 'motion, daily motion; retrograde; forwards; backwards', '')]),
 ('Eclipses and the Moon', [
  ('ग्रहण; ग्राह्य, छाद्य; ग्राहक, छादक; ग्रास', 'eclipse; the one that is seized, covered; the one that seizes, covers; the bite', ''),
  ('स्पर्श; मोक्ष; स्थित्यर्ध; विमर्दार्ध', 'the touch; the release; half the duration; half the totality', ''),
  ('बिम्ब; तमः, भूच्छाया; सित; शृङ्गोन्नति', "disk; the darkness, the shadow of the Earth; the bright part; elevation of the horn", ''),
  ('ग्रहयोग; भेद', 'meeting of planets; one covering the other', '')]),
]

TITLES = [('आर्यभटीय', 'Āryabhaṭīya'), ('सूर्यसिद्धान्त', 'Sūryasiddhānta'), ('महाभास्करीय, लघुभास्करीय', 'Mahābhāskarīya, Laghubhāskarīya (of the older Bhāskara, 7th century)'), ('सिद्धान्तशेखर', 'Siddhāntaśekhara (of Śrīpati)'),
          ('सिद्धान्तशिरोमणि, लीलावती', 'Siddhāntaśiromaṇi, Līlāvatī (of the younger Bhāskara, 12th century)'), ('मानस', 'Mānasa (the Laghumānasa of Muñjāla)'), ('बृहत्संहिता, पञ्चसिद्धान्तिका', 'Bṛhatsaṃhitā, Pañcasiddhāntikā (of Varāhamihira)'),
          ('तन्त्रसङ्ग्रह', 'Tantrasaṅgraha (his own)'), ('गोलदीपिका, दृग्गणित', 'Goladīpikā, Dṛggaṇita (of Parameśvara)')]

EXAMPLES = """Two examples. A grammarian is asked how we know that words, things, and the tie between them are there already (Patañjali, second century BCE):

कथं पुनर्ज्ञायते सिद्धः शब्दोऽर्थः सम्बन्धश्चेति । लोकतः । यल्लोकेऽर्थमुपादाय शब्दान् प्रयुञ्जते । नैषां निर्वृत्तौ यत्नं कुर्वन्ति । ये पुनः कार्या भावा निर्वृत्तौ तावत् तेषां यत्नः क्रियते । तद्यथा । घटेन कार्यं करिष्यन् कुम्भकारकुलं गत्वाह कुरु घटं कार्यमनेन करिष्यामीति । न तद्वच्छब्दान् प्रयोक्ष्यमाणो वैयाकरणकुलं गत्वाह कुरु शब्दान् प्रयोक्ष्य इति । तावत्येवार्थमुपादाय शब्दान् प्रयुञ्जते ।

But how do we know that words, things, and the tie between them are there already? From the way people live. People have something in mind, and they use words for it. They take no trouble to produce the words. With things that do have to be produced, somebody takes the trouble. Say a man has something to do that needs a pot. He goes to the potter's house and says, "Make me a pot, I have a use for it." Nobody who is about to use words goes to the grammarian's house and says, "Make me some words, I am about to use them." He has something in mind, he uses the words for it, and that is all.

Bhāskara, who explained the same book in 629, on whether any stretch of a circle is as long as its string:

वयं तु ब्रूमः । अस्ति काष्ठतुल्यज्येति । यदि काष्ठतुल्यज्या न स्यात् तदा समायामवनौ व्यवस्थानमेवायोगुडस्य न स्यात् । तेनानुमीमहे कश्चित् प्रदेशः सोऽस्ति येनासावयोगुडः समायामवनाववतिष्ठते । स च प्रदेशः परिधेः षण्णवत्यंशः ।

But I say there is one. If no stretch of the circle were as long as its string, an iron ball could not come to rest on level ground at all. From this I infer that there is some spot by which the ball stands still on the level ground. And that spot is a ninety-sixth of the circumference."""

NAMES = 'Āryabhaṭa; Nīlakaṇṭha; Mādhava of Saṅgamagrāma; Parameśvara; Dāmodara; Śaṅkara, his brother; Nārāyaṇa; Bhāskara, with a note which of the two he means where you are certain; Govindasvāmin; Brahmagupta, whom he calls the son of Jiṣṇu; Varāhamihira; Śrīpati; Muñjāla; Lāṭadeva; Garga; Vṛddhagarga; Parāśara; Vyāsa; Manu; Pāṇini; Piṅgala; Kumārila; Prabhākara'


def sentence(place): i, n = place.split('.'); return U[i]['items'][int(n) - 1]['t']
def clean(s): return re.sub(r'\s+', ' ', re.sub(r'\((?:[^()?]*\?\s*)?([^()]*)\)', r'\1', s)).strip().strip('‘’“”« ')
U = {u['id']: u for u in json.load(open(H / 'units.json', encoding='utf-8'))}
_S = {}
def source(w):
    if w not in _S: p = [p for p in (H.parent / 'sources').glob('sa_*.txt') if w in p.name]; assert len(p) == 1, (w, p); _S[w] = re.sub(r'\s+', ' ', re.sub(r'\{\*[^}]*\*\}|\(p_[^)]*\) ka_[^{]*\{\d+/\d+\}|\(pas_[^)]*\) ka_[^{]*\{\d+/\d+\}', ' ', p[0].read_text(encoding='utf-8')))
    return _S[w]
def joined(t):
    t = t.replace('. yathā', ' | yathā').replace('.', ' '); t = re.sub(r'm (?=[kgcjṭḍtdnpbmyrlvśṣsh])', 'ṃ ', t).replace(" '", "'"); return re.sub(r"(?<=[kgṅcjñṭḍṇtdnpbmyrlvśṣsh]) (?=['a-zāīūṛṃḥṅñṭḍṇśṣ])", '', t)
def quotes():
    out = []
    for w, L in QUOTES:
        R = []
        for q in L:
            if q[0] == 'N':
                t = clean(sentence(q[1])).replace('\n', ' '); x = q[2] or t; assert x in t, (q, t); R.append((x, 'नीलकण्ठः, %s' % q[1]))
            else:
                s = source(q[0]); assert q[1] in s, (q[0], q[1]); R.append((iast.deva(joined(q[1])), q[2]))
        out.append((w, R))
    return out


if __name__ == '__main__':
    n = 0
    for w, R in quotes():
        print(w)
        for x, l in R: n += 1; print('   ', x, '(%s)' % l)
    print(n, 'quotations on', len(QUOTES), 'words, all found in their sources;', sum(len(L) for _, L in TERMS), 'lines of technical words')
    T_ = ' '.join(x['t'] for u in U.values() for x in u['items'])
    for g, L in TERMS:
        for sa, en, note in L:
            for w in re.split(r'[;,]\s*', sa):
                k = re.sub(r'[ःम्ंन्]+$', '', w.strip())
                if len(k) > 1 and k[:max(2, len(k) - 1)] not in T_: print('NOT IN THE TEXT:', g, '|', w)
            assert sa.count(';') == en.count(';') or sa.count(';') == 0 or en.count(';') == 0, (sa, en)
