# -*- coding: utf-8 -*-
"""Titles of the chapters and of the 95 passages, in English and Sanskrit. They are ours; the print has none.      Claude Opus 5.6 at effort max, 28 December 2026"""
CHAPTERS = {'G': ('Mathematics', 'The second chapter of the *Āryabhaṭīya*', 'गणितपादः', 'आर्यभटीयस्य द्वितीयः पादः'), 'K': ('The Reckoning of Time', 'The third chapter of the *Āryabhaṭīya*', 'कालक्रियापादः', 'आर्यभटीयस्य तृतीयः पादः'), 'L': ('The Sphere', 'The fourth chapter of the *Āryabhaṭīya*', 'गोलपादः', 'आर्यभटीयस्य चतुर्थः पादः')}
T = {l.split('|')[0]: tuple(l.split('|')[1:]) for l in """G01|Bowing to brahman, and what the chapter is about|मङ्गलम्
G02|The places of the numbers|संख्यास्थानानि
G03|Square and cube|वर्गघनौ
G04|The square root|वर्गमूलम्
G05|The cube root|घनमूलम्
G06|The area of a triangle and the volume of a pyramid|त्र्यश्रफलं षडश्रिघनफलं च
G07|The area of a circle and the volume of a sphere|वृत्तफलं गोलघनफलं च
G08|The figure with two parallel sides|विषमचतुरश्रफलम्
G09|The area of any figure, and the chord of a sixth|सर्वक्षेत्रफलं षड्भागज्या च
G10|The circumference of a circle|वृत्तपरिणाहः
G11|The Sines from triangles and quadrilaterals|ज्यार्धानि
G12|The Sines from their differences|खण्डज्याः
G13|Circle, triangle, quadrilateral, level, and plumb line|वृत्तत्रिभुजचतुर्भुजसाधनम्
G14|The circle of the shadow|स्ववृत्तविष्कम्भार्धम्
G15|The shadow in lamplight|प्रदीपच्छाया
G16|Two shadows, and the square of the hypotenuse|छायाद्वयं कर्णवर्गश्च
G17|The arrows of a circle|वृत्तशरसंवर्गः
G18|Two circles that overlap|ग्राससम्पातशरौ
G19|The sum of a series|श्रेढीगणितम्
G20|The number of terms|गच्छानयनम्
G21|The solid pile|चितिघनः
G22|The solid piles of squares and of cubes|वर्गचितिघनो घनचितिघनश्च
G23|A product from squares|संवर्गानयनम्
G24|Two factors from their product and their difference|गुणकारद्वयानयनम्
G25|Interest on interest|मूलफलानयनम्
G26|The rule of three|त्रैराशिकम्
G27|Fractions|सवर्णनम्
G28|Working backward|विपरीतकर्म
G29|Sums with one part missing|गच्छधनानयनम्
G30|Beads and coins|गुलिकामूल्यम्
G31|When two bodies meet|ग्रहयोगकालः
G32|The grinding|कुट्टाकारः
K01|The parts of time and of the circle|कालक्षेत्रविभागः
K02|Meetings and vyatīpātas|योगा व्यतीपाताश्च
K03|High and low, and the years of Jupiter|उच्चनीचपरिवर्ता गुर्वब्दाश्च
K04|Years, months, and days|सौरचान्द्रसावननाक्षत्राणि
K05|Intercalary months and omitted days|अधिमासा अवमदिनानि च
K06|The years of people, of the ancestors, and of the gods|मनुष्यपितृदिव्यवर्षाणि
K07|The rise and the decline of a cycle|उत्सर्पिण्यवसर्पिणी च
K08|When Āryabhaṭa was twenty-three|आर्यभटस्य जन्मकालः
K09|The beginning of time|कालप्रवृत्तिः
K10|The orbits and their order|ग्रहकक्ष्याः
K11|The rulers of the hours and of the days|होरेशा दिनपाश्च
K12|Eccentric circles and circles of high and low|प्रतिमण्डलोच्चनीचवृत्तानि
K13|From the mean planet to the true one|स्फुटीकरणम्
L01|The ecliptic|अपमण्डलम्
L02|What moves on the ecliptic|अपमण्डलचारिणः
L03|The latitudes of the Moon and the planets|विक्षेपः
L04|When a planet can be seen|दृश्यांशाः
L05|Light and shadow on the globes|स्वच्छाया
L06|The globe of the Earth|भूगोलः
L07|Living things all around|भूगोलप्राणिनः
L08|How the Earth grows and shrinks|भूमेर्वृद्धिरपचयश्च
L09|The boat|नौदृष्टान्तः
L10|The wind that turns the stars|प्रवहवायुः
L11|Meru|मेरुः
L12|The two poles|मेरुवडवामुखे
L13|Sunrise in four cities|उदयास्तमयमध्याह्नार्धरात्राणि
L14|Laṅkā and Ujjayinī|लङ्कोज्जयिन्यौ
L15|How much of the sky is seen|भगोलदृश्यार्धम्
L16|The sky at the poles|मेरुवडवामुखयोर्भगोलभ्रमणम्
L17|Day and night at the poles and on the Moon|देवासुरपितृनराणां दिनानि
L18|The circles of the observer|पूर्वापरदक्षिणोत्तरक्षितिजानि
L19|The six o'clock circle|उन्मण्डलम्
L20|Where the observer stands|द्रष्टृमध्यम्
L21|The circles through the zenith|दृङ्मण्डलं दृक्क्षेपमण्डलं च
L22|A sphere that turns by itself|गोलयन्त्रम्
L23|The half shell of the sphere|अक्षावलम्बकौ
L24|The day circle|स्वाहोरात्रार्धम्
L25|The rising of the signs at Laṅkā|लङ्कोदयप्राग्ज्याः
L26|The Earth Sine|क्षितिज्या
L27|The rising of the signs elsewhere|स्वदेशराश्युदयाः
L28|The height of the Sun from the time of day|इष्टशङ्कुः
L29|The base of the gnomon|शङ्क्वग्रम्
L30|Where the Sun rises and sets|अर्काग्रा
L31|The Sun due east or due west|समशङ्कुः
L32|The Sun at noon|मध्याह्नशङ्कुच्छाये
L33|The ecliptic zenith distance|दृक्क्षेपः
L34|The zenith distance in longitude, and the shift of sight|दृग्गतिर्लम्बनं च
L35|The correction for the latitude of the place|आक्षदृक्कर्म
L36|The correction for the solstices|आयनदृक्कर्म
L37|What covers what|ग्राह्यग्राहकौ
L38|The middle of an eclipse|ग्रहणमध्यम्
L39|The shadow of the Earth|भूच्छाया
L40|Half the duration|स्थित्यर्धम्
L41|Half the totality|विमर्दार्धम्
L42|What stays bright|ग्रासशेषः
L43|The bite at a given moment|इष्टग्रासः
L44|The deflection|वलनम्
L45|The colors of the eclipsed Moon|ग्रहणवर्णाः
L46|The eclipse that is not announced|अनादेश्यग्रहणम्
L47|How the planets were established|ग्रहाणां साधनम्
L48|The jewel of true knowledge|सज्ज्ञानोत्तमरत्नम्
L49|The name of the book|आर्यभटीयं नाम
L50|The end of the commentary|भाष्यसमाप्तिः""".split('\n')}
