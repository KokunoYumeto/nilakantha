# -*- coding: utf-8 -*-
"""Āryabhaṭa's verses (chapters 2 to 4) as Bhāskara I (629) and Nīlakaṇṭha (sixteenth century) read them, with the English of our two books: verses-in-two-commentaries.tsv for both repositories.
  python -B -X utf8 two_commentators.py OUT.tsv      Claude Opus 5.6 at effort max, 31 December 2026"""
import difflib, json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; NB = R.parents[1]; sys.path[:0] = [str(NB / 'tools'), str(R.parent / 'book')]; import readings
lat = lambda p: {l.split('\t')[0]: l.split('\t')[1] for l in p.read_text(encoding='utf-8').split('\n') if l}
LN, LB = lat(R / 'latin.tsv'), lat(NB / 'bhaskara1/tr2/latin.tsv'); LB['L23.2'] = LB['L23.2'].replace('viṣujjīvā', 'viṣuvajjīvā')      # a misprint of the edition, put right in our text
F = json.load(open(R / 'final.json', encoding='utf-8')); B = json.load(open(NB / 'bhaskara1/tr2/third.json', encoding='utf-8')); UN = {u['id']: u for u in json.load(open(R / 'units_final.json', encoding='utf-8'))}; UB = {u['id']: u for u in json.load(open(NB / 'bhaskara1/tr/units.json', encoding='utf-8'))}
key = lambda r: '%s.%s' % (r[0], r[1] if r[1] == r[2] else '%d-%d' % (r[1], r[2])); bare = lambda s: re.sub(r"[^a-zāīūṛṝḷṃḥṅñṭḍṇśṣ]", '', s.lower()); CH = {'G': 2, 'K': 3, 'L': 4}
vb = [(key(r), r[4], r) for r in B if r[0] and r[3] == 'a' and r[0][0] != 'A']; vn = [(key(r), r[4], r) for r in F if r[0] and r[3] == 'a']
def spell(s):      # the same words: joined or apart, a nasal written either way, the sounds at the end of a word as the next word makes them
    s = re.sub(r'(?:ḥ|s|ś)(?= |$)', 'ḥ', s.replace(' / ', ' ')); s = re.sub(r'd(?= |$)', 't', s); return re.sub(r'[mnñṅṇ](?=[pbtdcjkgṭḍ])', 'ṃ', bare(s))
S = {}      # verse number -> pieces of both
for name, V, U in (('B', vb, UB), ('N', vn, UN)):
    for k, e, r in V:
        v = U[r[0]]['verses']; S.setdefault(r[0][0], {}).setdefault(name, []).append((k, e, v))
out = []; D = 0
for c in 'GKL':
    left = list(S[c]['B'])
    for k, e, v in S[c]['N']:
        n = bare(LN[k]); hit = [x for x in left if bare(LB[x[0]]) in n or n in bare(LB[x[0]])] or sorted(left, key=lambda x: -difflib.SequenceMatcher(None, bare(LB[x[0]]), n, autojunk=False).ratio())[:1]
        if any(k == o[-1] for o in out): continue
        lb = ' / '.join(LB[x[0]] for x in hit)
        if ' / ' in lb and ' / ' not in LN[k] and len(lb.split(' / ')) == 2: lb = max(lb.split(' / '), key=lambda x: difflib.SequenceMatcher(None, bare(x), n, autojunk=False).ratio())      # he explains the two halves one after the other
        same = spell(lb) == spell(LN[k]); parts = []
        num = [int(q) for x in hit for q in x[2]]; verse = '%d.%s' % (CH[c], '%d' % num[0] if len(set(num)) == 1 else '%d-%d' % (min(num), max(num)))
        if not same:
            A, C = lb.replace(' / ', ' ').split(' '), LN[k].replace(' / ', ' ').split(' ')
            for o, i, j, x, y in difflib.SequenceMatcher(None, A, C, autojunk=False).get_opcodes():
                if o != 'equal' and spell(' '.join(A[i:j])) != spell(' '.join(C[x:y])): parts.append('%s : %s' % (' '.join(A[i:j]) or '–', ' '.join(C[x:y]) or '–'))
        out.append([verse, lb, LN[k], '; '.join(parts), ' '.join(re.sub(r'\s+', ' ', x[1]) for x in hit), re.sub(r'\s+', ' ', e), k])
seen = set(); rows = []
for o in out:
    if (o[0], bare(o[2])) in seen: continue      # Nīlakaṇṭha gives four verses twice
    seen.add((o[0], bare(o[2]))); rows.append(o[:6])
Path(sys.argv[1]).write_text('\n'.join('\t'.join(r) for r in [['verse', 'in the commentary of Bhāskara I, 629; from 4.7 on after Someśvara', 'in the commentary of Nīlakaṇṭha, sixteenth century', 'words that differ (older : younger)', 'English in the older book', 'English in the younger book']] + rows) + '\n', encoding='utf-8', newline='\n'); print(len(rows), 'rows;', sum(1 for r in rows if r[3]), 'with other words;', sum(1 for r in rows if r[4] != r[5]), 'with another English')
for r in rows:
    if r[3]: print(r[0], '|', r[3])
