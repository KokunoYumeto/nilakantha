# -*- coding: utf-8 -*-
"""printed.py        the glossary of the book: the words of his world with what the old authors say (words_1.txt, words_2.txt, words_3.txt) and the technical words (tr/terms.py, with the changes of 29 December).
Used by book/back.py and to_repo.py.  python -B -X utf8 printed.py  shows all of it as text.          Claude Opus 5.6 at effort max, 29 December 2026"""
import glob, os, re, sys
R = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [R + '/../tr', R + '/../../tools']
import iast, terms
# the English of the book for each group ; the sections
P = {'brahman, paraṃ brahma': ('A', 'brahman; the highest brahman'), 'Brahmā, the four-faced one': ('A', 'Brahmā; the four-faced one'), 'svayambhū, svāyambhuva': ('A', 'the Self-existent'), 'ka, aja': ('A', 'Ka; the Unborn'),
 'satyā devatā': ('A', 'the deity that is real'), 'prasāda, devatāprasāda': ('A', 'kindness'), 'deva, devatā, sura, amara, divya': ('A', 'gods; those who do not die; of the gods'), 'asura, preta, naraka, baḍavāmukha': ('A', 'asuras; the departed; the world below; the Mare’s Mouth'),
 'pitṛ, pitrya': ('A', 'the ancestors'), 'Manu, manvantara': ('A', 'Manu; the time of a Manu'), 'ṛṣi, muni': ('A', 'seer; sage'), 'vyāsa': ('A', 'Vyāsa'), 'īśvara, parameśvara': ('A', 'the highest ruler'), 'bhagavat, śrīmat': ('A', 'honored'),
 'sṛj, sṛṣṭi, sarga; pralaya, saṃhāra': ('B', 'to bring forth; the time when everything has sunk back'), 'brahmāṇḍa, jagadaṇḍa, kaṭāha': ('B', 'the egg of the world; Brahmā’s egg; its shell'), 'the power that holds the Earth': ('B', 'the power that holds'), 'svarga, svar, div': ('B', 'the world of the gods'),
 'meru, himavat, hemakūṭa, bhārata': ('B', 'Meru; Himavat; Hemakūṭa; Bhārata'), 'kusumapura': ('B', 'Kusumapura'),
 'yuga': ('C', 'cycle; age'), 'kalpa, brāhma divasa, pralaya': ('C', 'a day of Brahmā'), 'nāḍikā, ghaṭikā; vināḍikā; prāṇa': ('C', 'nāḍikā; vināḍikā; breath'), 'tithi, nakṣatra': ('C', 'lunar day; asterism, star'), 'yojana, muhūrta': ('C', 'yojana; muhūrta'),
 'Veda, śruti, śākhā': ('D', 'the Veda'), 'smṛti; aitihya; pratyakṣa; anumāna': ('D', 'the remembered teachings; what has been handed down; perception, what one sees; inference'), 'purāṇa, itihāsa': ('D', 'the Purāṇas, the old accounts; accounts of what happened'),
 'mantra, vidhi, arthavāda': ('D', 'mantra; instruction; words of praise'), 'sūtra': ('D', 'rule, verse'), 'śāstra; siddhānta; tantra; karaṇa': ('D', 'science, treatise; system of astronomy; treatise; handbook'), 'āpta, āgama, upadeśa, sampradāya': ('D', 'a person whose word can be relied on; what has been handed down; teaching; handed on without a break'), 'āropa': ('D', 'reading into things'),
 'guru, ācārya, śiṣya': ('E', 'teacher, the master; pupil'), 'dvija, svādhyāya': ('E', 'twice-born; studying one’s own Veda'), 'svādhyāya, vedāṅga, rahasya': ('E', 'studying one’s own Veda; limb of the Veda; the Upaniṣads'), 'sāvitrī': ('E', 'Sāvitrī'), 'upāsana, sandhyā': ('E', 'contemplation; to keep the twilight'),
 'karman, yajña, kratu, soma': ('E', 'rite; offering; great offering; soma'), 'prāyaścitta': ('E', 'putting things right'), 'dharma; sukṛta, puṇya; pāpa': ('E', 'what does good; the good one has done; bad'), 'tapas, vrata, śraddhā, bhakti, virakti': ('E', 'hard discipline; resolve; trust; devotion; losing the taste for it'),
 'namas, praṇāma, maṅgala, āśis': ('E', 'to bow to; something of good promise; a good wish'), 'gotra, saptarṣi, agastya': ('E', 'line; the Seven Seers; Agastya'), 'daṇḍa; bheda': ('E', 'punishment; sowing fear'), 'daivajña, sāṃvatsara; nakṣatrasūcaka; paṅktidūṣaka': ('E', 'astronomer; one who only points at the stars; one who spoils the row at the meal'),
 'pravaha, āvaha': ('F', 'Pravaha; Āvaha'), 'vyatīpāta, vaidhṛta, gaṇḍānta': ('F', 'vyatīpāta; Vaidhṛta; gaṇḍānta'), 'svarbhānu, rāhu, ketu': ('F', 'Svarbhānu, Rāhu; Ketu'), 'sparśa, mokṣa; hanubheda': ('F', 'the touch; the release; a breach at the jaw'), 'grahayuddha': ('F', 'battles of planets'), 'kuhū': ('F', 'Kuhū'),
 'dṛkkṣepa; dṛggati': ('F', 'ecliptic zenith distance; zenith distance in longitude')}
SECT = dict(A='Brahman, the gods, and other beings', B='The world', C='Time and measures', D='What is taught, and how one knows', E='Study, rites, and conduct', F='The sky')
# words that the texts on disk write in their own way
FIX = [('vinihsṛtah', 'viniḥsṛtaḥ'), ('aharahah', 'aharahaḥ'), ('dakṣiṇāśritah', 'dakṣiṇāśritaḥ'), ('udakṣtho', 'udakstho'), ('bhārgavah', 'bhārgavaḥ'), ('purānam.kasmāt,.purā.navam.bhavati', 'purāṇaṃ kasmāt, purā navaṃ bhavati'), ('narakam.nyarakam.nīcair.gamanam', 'narakaṃ nyarakaṃ nīcairgamanam'),
 ('asurā.asuratā.sthānesv,.astā.sthāna5bhya.iti.vā', 'asurā asuratāḥ sthāneṣu, astāḥ sthānebhya iti vā'), ('sākṣāt.kṛta.dharmāṇa.ṛṣayo.babhūvuḥ', 'sākṣātkṛtadharmāṇa ṛṣayo babhūvuḥ'), ('ṛṣir.darśanāt', 'ṛṣirdarśanāt'), ('mantrā.mananāt', 'mantrā mananāt'), ('kaḥ.kamano.vā.kramano.vā.sukho.vā', 'kaḥ kamano vā kramano vā sukho vā'),
 ('devo.dānād.vā.pīpanād.vā.dyotanād.vā.dyu.sthāno.bhavati.iti.vā', 'devo dānādvā dīpanādvā dyotanādvā dyusthāno bhavatīti vā'), ('yo.devaḥ.sā.devatā', 'yo devaḥ sā devatā'), ('saṃ(pā? pra)dāyā', 'sampradāyā'), ('lagnā(da)dha', 'lagnādadha'), ('madhya^antayoś', 'madhyāntayoś'), ('tāūbhau', 'tāvubhau'), ('rājāyatāv', 'rājāyattāv'),
 ("nityaśuddhatvādayor'thāḥ", "nityaśuddhatvādayo'rthāḥ"), ('dvādaśabhis tithih', 'dvādaśabhis tithiḥ'), ('pauliśa-romaka-vāsiṣṭha-sauryeṣu', 'pauliśaromakavāsiṣṭhasauryeṣu'), ('savitā.sarvasya.prasavitā', 'savitā sarvasya prasavitā'), ('ācāryaḥ.kasmād.ācārya.ācāram.grāhayaty.ācinoty.arthān.ācinoti.buddhim.iti.vā', 'ācāryaḥ kasmāt, ācārya ācāraṃ grāhayati, ācinotyarthān, ācinoti buddhimiti vā'), ('(na) ', 'na '), ('nṛṣi yojana', 'nṛṣi yojanam'),
 ('brāhmaṇena niṣkāraṇaḥ dharmaḥ ṣaḍaṅgaḥ vedaḥ adhyeyaḥ jñeyaḥ iti', "brāhmaṇena niṣkāraṇo dharmaḥ ṣaḍaṅgo vedo 'dhyeyo jñeya iti"), ('dakṣiṇata', 'dakṣiṇataḥ'), ('āpekṣatvāt evaṃ', 'āpekṣatvāt, evaṃ'), ('kācid kasyacid', 'kācit kasyacid'), ('tat upanayanaṃ', 'tad upanayanaṃ'), ('sthita-dhīḥ sthita-prajño', 'sthitadhīḥ sthitaprajño'), ('rātry-āgame brahmaṇaḥ svāpa-kāle pralīyante sarvā vyaktayas', 'rātryāgame brahmaṇaḥ svāpakāle pralīyante sarvā vyaktayaḥ'),
 ('samoparigatatvād', 'samoparigatatvāt'), ('grahāṇāmabhāvād', 'grahāṇāmabhāvāt'), ('sarpadhārādibhir bhāvais', 'sarpadhārādibhir bhāvaiḥ'), ('yanmayāsṛṣṭaṃ', 'yanmayā sṛṣṭaṃ'), ('āgatiṃ gatim vetti', 'āgatiṃ gatim / vetti'), ('samanvitaḥ śabdo', 'samanvitaḥ / śabdo'), ('pāṭaliputraṃ', 'pāṭaliputram'), ('prajāpater virājo', 'prajāpater virājaḥ'),
 ('gaṇitanyāyakalāpaḥ kārtsnyena nibaddha', 'gaṇitanyāyakalāpaḥ kārtsnyena nibaddhaḥ')]
def words():
    out = []
    for f in sorted(glob.glob(R + '/words_*.txt')):
        for l in open(f, encoding='utf-8').read().split('\n'):
            if l.startswith('## '): a = [x.strip() for x in l[3:].split('|')]; out.append(dict(lat=a[0], deva=a[1], what=a[2], W=[], D=[], S=[], E='', X='')); continue
            if l[:2] == 'W ': out[-1]['W'].append([x.strip() for x in l[2:].split('¦')])
            elif l[:2] in ('D ', 'S '): out[-1][l[0]].append(l[2:].strip())
            elif l[:2] in ('E ', 'X '): out[-1][l[0]] = l[2:].strip()
    miss = [x['lat'] for x in out if x['lat'] not in P] + [k for k in P if k not in {x['lat'] for x in out}]; assert not miss, miss
    for x in out: x['sect'], x['en'] = P[x['lat']]
    return sorted(out, key=lambda x: (x['sect'], list(P).index(x['lat'])))
def deva(s):
    for a, b in FIX: s = s.replace(a, b)
    s = re.sub(r'[\^*]', '', s); s = re.sub(r'\s*/\s*', ' | ', s); s = s.replace('. ', ' | ').rstrip('. '); s = re.sub(r"(?<=[eoāḥ])'", " '", s) if False else s
    return iast.deva(terms.joined(s)).replace('।', ' ।').replace('  ', ' ')
def curl(s): s = re.sub(r'"([^"]*)"', '“\\1”', s); s = re.sub('”([,.])', r'\1”', s); return s.replace("'", '’')
LETTERS = 'a-zāīūṛṝḷṅñṭḍṇśṣṃḥ'
NAMES = set('brahman the one four-faced power that holds ka meru himavat agastya kusumapura vyāsa svarbhānu rāhu ketu kuhū sāvitrī pravaha āvaha'.split())      # no italics for these
def ital(s, x):      # Sanskrit words that are being explained, in italics ; names and brahman stay as they are
    H = {w for w in re.split(r'[;, ]+', x['lat']) if w and w[0].islower()} - NAMES
    f = lambda m: '*%s*' % m[0] if m[0] in H or re.search('[āīūṛṝḷṅñṭḍṇśṣṃḥ]', m[0]) else m[0]
    P = re.split(r'(\*[^*]+\*)', s); s = ''.join(p if p.startswith('*') else re.sub('(?<![A-Za-zĀĪŪṚŚṢṬḌṆāīūṛṝḷṅñṭḍṇśṣṃḥ])[%s]+(?![A-Zāīūṛṝḷṅñṭḍṇśṣṃḥa-z-])' % LETTERS, f, p) for p in P)
    m = re.match('([A-ZĀĪŪṚŚṢṬḌṆ][%s]*)(?=[:,])' % LETTERS, s); return '*%s*%s' % (m[1], s[m.end():]) if m and m[1][0].lower() + m[1][1:] in H else s
def said(s, x): s = curl(s.strip()); s = re.sub('^([“*]*)(.)', lambda m: m[1] + m[2].upper(), s); return ital(s if re.search('[.?!][”’)]*$', s) else s + '.', x)
TITLE = [('Śvetāśvatara Upaniṣad', '*Śvetāśvatara Upaniṣad*'), ('Taittirīyāraṇyaka', '*Taittirīya Āraṇyaka*'), ('Taittirīya Upaniṣad', '*Taittirīya Upaniṣad*'), ('Taittirīya ', '*Taittirīya Upaniṣad* '), ('Muṇḍaka ', '*Muṇḍaka Upaniṣad* '), ('Bṛhadāraṇyaka ', '*Bṛhadāraṇyaka Upaniṣad* '), ('Chāndogya ', '*Chāndogya Upaniṣad* '), ('on Manu ', 'on the *Laws of Manu* '), ('Gītā ', '*Bhagavadgītā* ')] + [(x, '*%s*' % x) for x in ('Brahmasūtra', 'Ṛgveda', 'Nirukta', 'Viṣṇupurāṇa', 'Mahābhārata', 'Jyotirmīmāṃsā', 'Siddhāntadarpaṇa', 'Yogasūtra', 'Mīmāṃsāsūtra', 'Nyāyabhāṣya', 'Ślokavārttika', 'Kālanirṇaya', 'Mahābhāṣya', 'Āgamaśāstra', 'Bṛhatsaṃhitā', 'Sūryasiddhānta', 'Siddhāntaśiromaṇi', 'Śabdakalpadruma', 'Vācaspatya', 'Matsyapurāṇa', 'Bhāgavatapurāṇa')]
def source(w):      # who and where, for the reader ; {{G01.22}} becomes the page of the print
    who, pl, src = w[0], w[1], w[2]; who = {'Nīlakaṇṭha himself': 'Nīlakaṇṭha', 'Parameśvara, the father of his teacher': 'Parameśvara', 'Bhāskara I': 'Bhāskara', 'Bhāskara I, a verse he quotes': 'a verse that Bhāskara quotes', 'Bhāskara II': 'the younger Bhāskara'}.get(who, who)
    m = re.match(r'scan: (Śabdakalpadruma \d|Vācaspatya), (p\. \d+)', src); d = re.match(r'(Śabdakalpadruma|Vācaspatya)(?:, (.*))?$', who)
    if src == 'bhaskara': pl = re.sub(r',? ?\b[AGKL]\d\d\.\d+(?:-\d+)?', '', pl)
    pl = re.sub(r'\b([GKL]\d\d\.\d+)\b', r'{{\1}}', pl).replace('the same place', 'at the same place')
    if who.startswith('Amara and'): t = '%s, %s, after Amara' % (m[1], m[2])
    elif d: t = ('%s, ' % d[2] if d[2] else '') + ('in the ' if d[2] else '') + '%s, %s' % (m[1], m[2]) + ('' if d[2] and d[2].startswith('an old verse') else ', under *%s*' % pl.split(',')[0]) + (', ' + pl.split(', ', 1)[1] if ', ' in pl else '')
    elif m and 'quoted in the Vācaspatya' in who + pl: t = re.sub(r', quoted in the Vācaspatya', '', who) + (', ' + pl.split(', quoted')[0] if ', quoted' in pl else '') + ', quoted in the Vācaspatya, ' + m[2]
    else: t = who + (', ' + pl if pl else '') + (', in the %s, %s' % (m[1], m[2]) if m else '')
    if t.startswith('Manu, '): t = 'Laws of Manu ' + t[6:]
    t = re.sub(r'^(Amara|Āryabhaṭa|Bṛhaspati), (?=\d)', r'\1 ', t)
    for a, b in TITLE: t = t.replace(a, b) if '*' + a not in t else t
    t = t.replace('Upaniṣad* Upaniṣad', 'Upaniṣad*')
    t = t.replace('Laws of Manu ', '*Laws of Manu* ') if t.startswith('Laws') else t; t = re.sub(r'^(\*[^*]+\*), (\d)', r'\1 \2', t); t = t.replace(', on *', ', on the *')
    return curl(re.sub(r'^\s+', '', t))
# the technical words: the list that the translator had, without the words that stand above, and with what was changed on 29 December
GONE = ['ब्रह्मन्; परं ब्रह्म; स्वयम्भू', 'सत्या देवता', 'देवता; देव, अमर, सुर; असुर; पितृ; ऋषि, मुनि', 'प्रसाद', 'नरक; स्वर्', 'सुकृत; पाप', 'वेदाङ्ग; विद्यास्थान; द्विज', 'जगदण्ड; ब्रह्माण्ड']
NOW = {'उपपत्ति; वासना': ('उपपत्ति; वासना', 'proof', 'Two words for the same thing: what shows why a rule is right. वासना is literally what stays behind in the mind, like a scent. It is mostly the word of Nārāyaṇa, who explains verses 15 to 26 ({{G20.6}}).'),
 'त्र्यश्र; जात्यत्र्यश्र; समचतुरश्र; आयतचतुरश्र; चतुरश्र': ('त्र्यश्र; जात्यत्र्यश्र; समचतुरश्र; आयतचतुरश्र; विषमचतुरश्र; चतुरश्र', 'triangle; right triangle; square; rectangle; irregular quadrilateral; quadrilateral', 'The names speak of the sides only: equal, long, unequal. That the angles are right is said by the diagonals ({{G08.3}}). चतुरश्र alone is often a square or a rectangle, as the place shows.'),
 'सूत्र': ('सूत्र', 'rule, verse', 'A teaching in its shortest form: rule where it states one, otherwise verse. In a figure सूत्र is a string or a line.'),
 'शास्त्र; सिद्धान्त; तन्त्र; करण': ('शास्त्र; सिद्धान्त; तन्त्र; करण', 'science, treatise; system of astronomy; treatise; handbook', 'करण is also the half of a lunar day.'), 'आचार्य': ('आचार्य', 'the teacher, the master', 'Without a name: Āryabhaṭa.'),
 'श्रुति; स्मृति; आगम; मीमांसा': ('मीमांसा; विद्यास्थान', 'Mīmāṃsā; branch of knowledge', 'मीमांसा finds out by argument what the Veda tells one to do.'), 'योजन; अङ्गुल': ('योजन; हस्त; अङ्गुल', 'yojana; cubit; fingerbreadth', 'A yojana is 8,000 times the height of a man, a cubit is 24 fingerbreadths.'),
 'प्रमाण; प्रत्यक्ष; अनुमान; आप्त': ('प्रमाण; प्रत्यक्ष; अनुमान; आप्त', 'means of knowledge; perception, what one sees; inference; a person whose word can be relied on', 'In the rule of three प्रमाण is the measure.'),
 'नाडिका, घटिका; विनाडिका; प्राण, असु': ('नाडिका, घटिका; विनाडिका; प्राण, असु', 'nāḍikā; vināḍikā; breath', 'A 60th of a day, a 60th of that, a sixth of that. In the time of one breath the sky turns by one minute of arc.'),
 'अहर्गण, द्युगण; भगण; युग; कल्प; मन्वन्तर': ('अहर्गण, द्युगण; भगण; युग; कल्प; मन्वन्तर', 'number of days elapsed; revolution; cycle, age; day of Brahmā; the time of a Manu', ''),
 'विपरीतकर्म; परिकर्म': ('विपरीतकर्म; परिकर्म', 'working backward; operation', ''),
 'मति; वल्ली': ('मति; वल्ली', 'the number found by thinking; creeper', 'मति is insight. The number has to be found by thinking, so that the next division comes out even; where no thinking is needed, Nīlakaṇṭha does not call it so. The creeper is the column of quotients, one hanging below the other.'),
 'चितिघन; वर्गचितिघन; घनचितिघन; चितिवर्ग': ('चिति, उपचिति; चितिघन; वर्गचितिघन; घनचितिघन; चितिवर्ग', 'pile; solid pile; solid pile of squares; solid pile of cubes; square of the pile', 'A pile is 1 + 2 + 3 and so on, laid in layers. The solid pile is the sum of these sums, 1 + 3 + 6 and so on. The square of the pile is that of 1 + 2 + 3 and so on.'),
 'गोल; भूगोल; भगोल; खगोल; वायुगोल; दृग्गोल': ('गोल; भूगोल; भगोल; खगोल; वायुगोल; दृग्गोल', 'sphere; globe of the Earth; sphere of the stars; sphere of the sky; sphere of the wind; sphere of the observer', 'The sphere of the wind turns once a day and has the equator and its poles. It carries the sphere of the stars, which has the ecliptic and its poles.'),
 'प्रवह': ('प्रवह', 'Pravaha', 'The wind that carries the stars around.'),
 'क्षितिज; उन्मण्डल; सममण्डल; दक्षिणोत्तरमण्डल; दृङ्मण्डल; स्वाहोरात्र': ('क्षितिज; उन्मण्डल; सममण्डल; दक्षिणोत्तरमण्डल; दृङ्मण्डल; स्वाहोरात्र', "horizon; six o'clock circle; prime vertical; meridian; vertical circle; day circle", "The six o'clock circle is the horizon of a place on the equator. The prime vertical runs through the east, the zenith, and the west, the vertical circle through the zenith and the planet. On its day circle a body goes around once a day."),
 'द्युज्या; क्षितिज्या; चर; अर्काग्रा': ('द्युज्या; क्षितिज्या; चर, चरदल; अर्काग्रा', 'day radius; Earth Sine; ascensional difference; Sine of the amplitude', "The day radius is the radius of the day circle. The ascensional difference is the time that a body needs from the horizon to the six o'clock circle, and the Earth Sine is its Sine on the day circle. The amplitude is how far from due east a body rises."),
 'शङ्कु; छाया; दृग्ज्या; शङ्क्वग्र': ('शङ्कु; छाया; दृग्ज्या; शङ्क्वग्र', 'gnomon, Sine of the altitude; shadow; Sine of the zenith distance; base of the gnomon', 'The gnomon is a stick, and also the perpendicular from a body in the sky down to the plane of the horizon. Its shadow is then the Sine of the zenith distance.'),
 'लग्न; मध्यलग्न; दृक्क्षेपलग्न': ('लग्न; अस्तलग्न; मध्यलग्न; दृक्क्षेपलग्न', 'ascendant; descendant; the point of the ecliptic on the meridian; the highest point of the ecliptic', 'The ascendant is the point of the ecliptic that is rising, the descendant the one that is setting.'),
 'मध्यज्या; उदयज्या': ('मध्यज्या; उदयज्या', 'middle Sine; rising Sine', 'The middle Sine is the Sine of the distance from the zenith to the point of the ecliptic on the meridian, the rising Sine that of the arc of the horizon from due east to the ascendant.'),
 'लम्बन; नति': ('लम्बन; नति', 'parallax in longitude; parallax in latitude', 'Parallax is how far a body is shifted because we look at it from the surface of the Earth and not from its center.'),
 'वलन; आक्ष; आयन; दृक्कर्म': ('वलन; आक्ष; आयन; दृक्कर्म, दर्शनसंस्कार', 'deflection; from the geographical latitude; from the solstices; correction for the observer', ''),
 'केन्द्र; भुजाफल, दोःफल; कोटिफल; अन्त्यफल; पद': ('केन्द्र; भुजाफल, दोःफल; कोटिफल; अन्त्यफल; पद', 'anomaly; base result; upright result; greatest result; quadrant', 'The anomaly is how far the mean planet is from its apogee. The base result and the upright result are the two sides of the small triangle in the circle of high and low, and the greatest result is the radius of that circle.'),
 'गति, भुक्ति, भोग; वक्र; अनुलोम; प्रतिलोम': ('गति, भुक्ति, भोग; वक्र; अनुलोम; प्रतिलोम', 'motion, daily motion; retrograde; forward; backward', ''),
 'ग्रहण; ग्राह्य, छाद्य; ग्राहक, छादक; ग्रास': ('ग्रहण; ग्राह्य, छाद्य; ग्राहक, छादक; ग्रास', 'eclipse; the one that is seized, covered; the one that seizes, covers; the bite', 'The bite is how far the one disk goes into the other.'),
 'दृक्क्षेप; दृग्गति': ('दृक्क्षेप; दृक्क्षेपमण्डल; दृग्गति', 'ecliptic zenith distance; ecliptic zenith circle; zenith distance in longitude', 'How far the ecliptic passes from the zenith; the circle on which that is measured; the part of a planet’s zenith distance that lies along the ecliptic.')}
def tech():
    used = set(); out = []
    for g, L in terms.TERMS:
        R = []
        for s, e, r in L:
            used.add(s)
            if s in GONE: continue
            R.append(NOW.get(s, (s, e, r)))
        out.append((g, R))
    assert not (set(GONE) | set(NOW)) - used, (set(GONE) | set(NOW)) - used
    # after the comparison of all Sanskrit books, 29 December 2026, 20:05 UTC: words of exactness and proof that had no row
    for g, R in out:
        for i, x in enumerate(R):
            if x[0] == 'स्थूल, स्थौल्य; सूक्ष्म; आसन्न': R[i] = ('स्थूल, स्थौल्य; सूक्ष्म; आसन्न; प्रायः, प्रायिक; वास्तव', 'rough, roughness; exact; close; approximately, approximate; actual', 'आसन्न is what Āryabhaṭa says of his number for the circle. Nīlakaṇṭha asks why the actual number is left aside and only one that is close is given.')
            if x[0] == 'उपपत्ति; वासना': R.insert(i + 1, ('प्रत्यय', 'check; being sure', 'What makes one sure: the five checks of the size of the Earth.')); break
    return out
ABOVE = ['आप्त', 'सम्प्रदाय; संवाद', 'प्रवह', 'नरक; बडवामुख', 'देव; असुर', 'दैवज्ञ; सांवत्सर; नक्षत्रसूचक', 'सोमसुत्वन्', 'द्विज; द्विजाति', 'मङ्गल']      # quotations on these words stand in the first part
def quotes(): L = terms.quotes(); assert not set(ABOVE) - {w for w, _ in L}; return [(w, R) for w, R in L if w not in ABOVE]
if __name__ == '__main__':
    last = None
    for x in words():
        if x['sect'] != last: last = x['sect']; print('\n=====', SECT[last])
        print('\n##', x['deva'], '|', x['lat'], '|', x['en'], '|', x['what'])
        for w in x['W']: print('   ', deva(w[3]), '\n        =', said(w[4], x), '(%s)' % source(w))
        for k in 'DS':
            for d in x[k]: print('   ', k, ital(curl(d), x))
