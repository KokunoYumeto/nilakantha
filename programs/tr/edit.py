# -*- coding: utf-8 -*-
"""The text of the book from the translation and what was decided about it.
  python -B -X utf8 nilakantha/tr/edit.py [NAME]      NAME = nila (default) or nila_trial for a test      reads NAME.json, NAME_notes.tsv, verses.json, units.json and the lists below (a line that begins with # is a remark)
    edits.tsv        place | old English | new English | why              place = G10.3 (any sentence of the piece) or H:G17.5 (the heading before the piece with G17.5); the old words stand once in the piece
    verses_other.tsv place | why                                          verses of Aryabhata for which the translator's English is kept instead of ours
    manuscripts.tsv  place | words of the print | our text | why        where the editor of 1957 put in a word of his own: the word of the manuscripts, or our own correction; nothing = the piece is left out
    slips.tsv        place | words of the print | right words | p or x or - | why      p = slip of the print: the text gets the right words and the list of the readings the place;  x = our typing: put right in text/ and out of here;  - = no slip
    notes_say.tsv    place | kind | the translator's words | text, y or - | words it hangs on      what the note says (written by choose.py); y = as say() makes it; - = no note (numbers need no line)
    notes_own.tsv    place | English words it hangs on, or nothing | text  notes of our own
  writes final.json [[passage, first, last, kind, English]], notes.json {place: [[words it hangs on, text]]}, units_final.json (the Sanskrit with our corrections as (old?!new))
Claude Opus 5.6 at effort max, 28 December 2026"""
import collections, json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; sys.path[:0] = [str(R.parent.parent / 'tools')]; import iast
def tsv(f, n):
    p = R / f; out = []
    if p.exists():
        for i, l in enumerate(p.read_text(encoding='utf-8').split('\n'), 1):
            if l.strip() and not l.startswith('#'): c = l.split('\t'); assert len(c) >= n, (f, i, l[:90]); out.append([x.strip() for x in c])
    return out
def lat(s): return iast.lat(s).strip()
def sent(k): p, n = k.split('.'); n = re.split('[-–]', n); return p, int(n[0]), int(n[-1])
ALIKE = [('Mañjula', 'Muñjāla'), ('day radius of the complementary point', 'complementary day radius'), ('converged (slow |fast )?hypotenuse', r'final \1hypotenuse'), (r"(^|[\s(“—])'(?=\w)", r'\1‘'), ("'", '’')]      # one word for one thing over the whole book
def alike(t):
    for x, y in ALIKE: t = re.sub(x, lambda m, y=y: re.sub(r'\\1', lambda _: m[1] or '', y), t)
    return t
def fit(t):      # places of the text as links to the page of the print; curly apostrophes; not inside formulas
    P = re.split(r'(\\\(.+?\\\)|\{\{.*?\}\})', t)
    one = lambda m: '{{%s}}%s' % (m[1], re.sub(r'^ (make|indicate|identify|show|explain|give|state|imply|describe|distinguish)\b', lambda v: ' ' + {'identify': 'identifies', 'imply': 'implies'}.get(v[1], v[1] + 's'), m[3] or '') if m[2] else m[3] or '')      # a range becomes its first place, and its verb singular
    return ''.join(x if i % 2 else re.sub(r'\b([GKL]\d\d\.\d+)([–-]\d+(?:\.\d+)?)?( [a-z]+\b)?', one, alike(x)).replace('ℓ', r'\(\ell\)') for i, x in enumerate(P))
ARY = 'G04.35 G04.44 G04.54 G11.63 G11.69 G11.77 G12.28 G12.30 G12.993 G12.995 G12.1000 G12.1117 G17.328 G17.329 G17.330 K04.15 K06.45 K07.55 K08.118 K10.8 K10.82 K10.88 K10.116 K10.118 K10.119 K10.120 K10.121 K10.122 K10.123 K10.125 K10.144 K10.145 K12.42 K13.109 K13.115 L01.47 L03.102 L04.15 L09.1 L18.22 L27.97 L33.182 L39.8 L44.40 L47.167'.split()      # numbers in the syllables of Aryabhata
LETTERS = 'G12.250 G12.251 G12.252 G12.253 G12.254 G12.255 G12.313 G17.335'.split()      # katapayadi, where the remark does not say so
THINGS = 'dasra aśvin kha rudra śūnya ṣaṭ arṇava bhujaga'.split()      # words for things: then it is no number in syllables
GLOSS = set('fires mountains openings elephants tastes qualities twins void serpents horses notes arrows breaths elements eyes hands limbs moon sun earth sky space unit pair king kings teeth nails musical meter meters shining ones suns ages oceans senses strings scales principles asterisms directions names modes patterns combined sapphire clouded nonzero digits half month months lunar days throw marked four empty finger toenails fingernails flavors ascending bodily sacrificial objects vital great numbered class consonant places place units tens hundreds multiplier explicit printed separate quantities forms number root cube square'.split())
NAMES = set('Kāma’s Aśvins Vasus Rudras Rudra Manus Jinas Jain Rāmas Ādityas Indra Indras Brahmā Nandas Nanda Tīrthaṅkaras Vedas Kṛta Moon Sun Suns Earth Āryabhaṭa’s Manu Śakra Īśa Kings Nine Five Six Eight Unit Hands Shining Principles Notes Thirty There The A An Each In Said Sky Vasus Jina'.split())
def number(w, why, place):
    t = why.rstrip('. '); own = lat(w).replace(' ', '').lower(); thing = any(re.search(r'(?<!\w)%s(?!\w)' % x + (r'(?!\s*(?:=|is|)\s*[1-9])' if x == 'kha' else ''), t, re.I) for x in THINGS)
    k = re.search('kaṭapay', why, re.I) or place in LETTERS; ary = not k and not thing and (place in ARY or '+' in why or re.search('Āryabhaṭa[’\']s (?:notation|syllables|letters)', why))
    t = re.sub(r'^Kaṭapayādi[:,] *|^In Āryabhaṭa[’\']s (?:notation|syllables)[:,]? *|,? in Āryabhaṭa’s notation$', '', t, flags=re.I); t = re.sub(r'^Instrumental of makhi in Āryabhaṭa’s notation: ', '', t)
    for _ in range(2): t = re.sub(r'(?:[;,.]| with| from) *(?:lowest places? first|(?:the )?units?(?: of thirds)?(?: come)? first|from units? upwards?|(?:the )?places are (?:given|read) from [^.;]*|the words give the lowest place first|the units come first|units upwards?|the lowest place is[^.;]*|given in ascending place order|the last comes first[^.;]*)$', '', t, flags=re.I).rstrip('. ;,')
    t = re.sub(r'^(?:In kaṭapayādi|(?:Read(?:ing)?|Reverse|The) [^:;]*)[:;,] *', '', t, flags=re.I) if not ary else t; t = re.sub(r'[;,.] *(?:read|reading|reversing|reverse|in reverse|taken|the blocks)\b[^;.]*$', '', t, flags=re.I)
    def it(m):
        x = m[0]; y = x.lower()
        if k and re.match(r' (?:= )?\d', m.string[m.end():]): return '*%s*' % y
        if x in NAMES or y in GLOSS or m[0].endswith('’s') or (y not in own and not re.search('[āīūṛṝḷṅñṭḍṇśṣḥṃ]', y) and re.search('(?:ing|ings|ed|ly|ers|oes|ison|ical|uster)$', y)): return x
        if y in ENG and not (len(y) > 3 and y in own and y not in ('three', 'four')) : return x
        if x[0].isupper() and not (y in own or re.search('[āīūṛṝḷṅñṭḍṇśṣḥṃ]', y) or y in ('nava', 'rasa', 'veda', 'manu', 'adri', 'abdhi', 'dasra', 'randhra', 'bhava', 'aja', 'yuga', 'dvi', 'tri', 'vasu', 'nakha', 'svara', 'kha', 'ambara', 'abhra', 'akṣa')): return x
        return '*%s*' % y
    P = re.split(r'(\\\(.*?\\\)|\*[^*]+\*|“[^”]*”)', t); t = ''.join(p if n % 2 else re.sub(r'(?<![\w’])[A-Za-zĀĪŪṚṬḌṆŚṢṄÑāīūṛṝḷṅñṭḍṇśṣḥṃ]+(?:’s)?(?![\w’(])', it, p) for n, p in enumerate(P))
    many = not ary and len(re.findall(r'\d+', t)) > 1 and not re.match('(?:There|The|A|An|Each) ', t) and 'separate' not in t
    return '%s%s: %s.' % ('In letters' if k else 'In Āryabhaṭa’s syllables' if ary else 'Said in words', ', the last digits first' if many else '', t.rstrip('.') if not t.endswith('.”') else t[:-2] + '”')
def say(kind, w, said, why, place=''):
    """the note for the reader, made from the translator's remark"""
    why = why.strip()
    if kind == 'number': return number(w, why, place)
    if kind == 'formula': return 'In today’s notation: %s. %s' % (re.sub(r'\.\s*\\\)$', r'\\)', said.rstrip('. ')), why)
    if kind == 'term' and w and not re.search('[A-Za-z]', w): return '*%s*: %s' % (lat(w), why)
    return why
ENG = {w for w, n in collections.Counter(re.findall(r'(?<![*\w])[a-z]+(?![*\w])', ' '.join(r[4] for r in json.load(open(R / 'nila.json', encoding='utf-8'))))).items() if n > 1 or len(w) > 3}      # English words of the translation: they are not set in italics
if __name__ == '__main__':
    name = (sys.argv[1:] or ['nila'])[0]; L = json.load(open(R / (name + '.json'), encoding='utf-8')); V = {k: e for k, e in json.load(open(R / 'verses.json', encoding='utf-8'))}; U = json.load(open(R / 'units.json', encoding='utf-8')); I = {u['id']: u for u in U}
    at = {(r[0], n): i for i, r in enumerate(L) if r[0] for n in range(r[1], r[2] + 1)}; bad = []; C = collections.Counter()
    # ---- Aryabhata's verses in the English that was settled for them
    other = {r[0] for r in tsv('verses_other.tsv', 1)}
    for i, r in enumerate(L):
        if r[3] != 'a': continue
        k = ['%s.%d' % (r[0], n) for n in range(r[1], r[2] + 1)]; ours = ' '.join(V.get(x, '') for x in k).strip()
        if not ours: bad.append(('no verse', k)); continue
        if ours != r[4] and not other & set(k): C['verses put in'] += 1; r[4] = ours
    # ---- corrections
    for q in tsv('edits.tsv', 3):
        head = q[0].startswith('H:'); p, a, b = sent(q[0][2:] if head else q[0]); i = at.get((p, a))
        if i is not None and head: i = i - 1 if L[i - 1][0] is None else None
        if i is None or L[i][4].count(q[1]) != 1: bad.append(('edit', q[0], L[i][4].count(q[1]) if i is not None else 'no piece', q[1][:70])); continue
        L[i][4] = L[i][4].replace(q[1], q[2]); C['corrections'] += 1
    for r in L: r[4] = alike(r[4])
    # ---- words of the editor of volume III: the manuscripts have the word, or we correct for a reason of our own
    for q in tsv('manuscripts.tsv', 3) if name == 'nila' else []:
        p, a, b = sent(q[0]); X = [x for x in I[p]['items'] if x['n'] == a]; assert len(X) == 1 and X[0]['t'].count(q[1]) == 1, q
        if q[2]: X[0]['t'] = X[0]['t'].replace(q[1], q[2])
        else: assert X[0]['t'] == q[1]; I[p]['items'].remove(X[0]); L.pop(at.pop((p, a))); at = {(r[0], n): i for i, r in enumerate(L) if r[0] for n in range(r[1], r[2] + 1)}
        C['words of the editor of 1957 left out'] += 1
    # ---- slips of the print
    seen = {}
    for q in tsv('slips.tsv', 4):
        seen[q[0], q[1]] = q[3]
        if q[3] != 'p': C['slip ' + q[3]] += 1; continue
        p, a, b = sent(q[0]); X = [x for x in I[p]['items'] if a <= x['n'] <= b and q[1] in x['t']]
        if len(X) != 1 or X[0]['t'].count(q[1]) != 1: bad.append(('slip', q[0], q[1], len(X))); continue
        X[0]['t'] = X[0]['t'].replace(q[1], '(%s?!%s)' % (re.sub('[()]', '', q[1]), q[2])); C['slips of the print'] += 1
    # ---- notes
    N = collections.defaultdict(list); T = {(r[0], r[1], r[2]): r[3] for r in tsv('notes_say.tsv', 4)}; AT = {(r[0], r[1], r[2]): r[4] for r in tsv('notes_say.tsv', 4) if len(r) > 4 and r[4]}; used = set(); f = R / (name + '_notes.tsv')
    for l in f.read_text(encoding='utf-8').split('\n'):
        c = l.split('\t')
        if len(c) < 5: continue
        k = (c[0], c[1], c[2]); t = T.get(k); used.add(k)
        if c[1] == 'slip' and t in (None, '-'): continue
        if t == '-' or (t is None and c[1] != 'number'):      # only what was looked at goes into the book; the source of a verse stands behind it, from books.json
            C['notes left out' if t == '-' or c[1] == 'source' else 'notes undecided (%s)' % c[1]] += 1; continue
        p, a, b = sent(c[0]); i = at.get((p, b)); w = AT.get(k) or (alike(c[3]) if c[1] in ('term', 'number', 'slip') else '')
        if i is None: bad.append(('note', c[0])); continue
        if w and L[i][4].count(w) == 0 and k not in AT: w = next((x for x in sorted(re.split(r'\s*(?:;|…|\.\.\.|,)\s*', w), key=len, reverse=True) if len(x) > 3 and L[i][4].count(x)), w)      # one of several words
        if w and L[i][4].count(w) == 0: C['notes at the end of the piece'] += 1; bad += [('anchor', c[0], w)] if k in AT else []; w = ''
        N['%s.%d' % (p, b)].append([w, fit(say(*c[1:5], c[0]) if t in (None, 'y') else t)]); C['notes'] += 1
    bad += [('note not there', *k) for k in T if k not in used]
    for q in tsv('notes_own.tsv', 3):
        p, a, b = sent(q[0]); i = at.get((p, b))
        if i is None or (q[1] and L[i][4].count(q[1]) == 0): bad.append(('own note', q[0], q[1])); continue
        N['%s.%d' % (p, b)].append([q[1], fit(q[2])]); C['notes of our own'] += 1
    for f, d in (('final.json', L), ('notes.json', N), ('units_final.json', U)): json.dump(d, open(R / f, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
    print(dict(C)); print(len(bad), 'to mend'); [print('  ', *b) for b in bad]
