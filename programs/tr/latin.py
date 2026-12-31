# -*- coding: utf-8 -*-
"""Āryabhaṭa's 108 verses in Latin letters with words set apart, for the Nīlakaṇṭha book: taken from bhaskara1/tr2/latin.tsv where both commentators read the same letters; the others stand in latin_own.tsv (place, text).
  python -B -X utf8 latin.py        -> latin.tsv (place, text); prints the verses that differ and have no line of their own      Claude Opus 5.6 at effort max, 31 December 2026"""
import json, re, sys, difflib; from pathlib import Path
R = Path(__file__).resolve().parent; NB = R.parents[1]; sys.path[:0] = [str(NB / 'tools'), str(R.parent / 'book')]; import iast, readings
F = json.load(open(R / 'final.json', encoding='utf-8')); U = {u['id']: u for u in json.load(open(R / 'units_final.json', encoding='utf-8'))}
bare = lambda s: re.sub(r"[^a-zāīūṛṝḷṃḥṅñṭḍṇśṣ]", '', s.lower().replace('ṁ', 'ṃ'))
def txt(p, a, b): t = ' '.join(x['t'] for x in U[p]['items'] if a <= x['n'] <= b); t = readings.plain(t); return re.sub(r'[॥।]\s*[०-९0-9]*\s*[॥।]?|[()“”‘’]', ' ', t)
B = {l.split('\t')[0]: l.split('\t')[1] for l in (NB / 'bhaskara1/tr2/latin.tsv').read_text(encoding='utf-8').split('\n') if l}; K = {bare(v): (k, v) for k, v in B.items()}
OWN = {l.split('\t')[0]: l.split('\t')[1] for l in (R / 'latin_own.tsv').read_text(encoding='utf-8').split('\n') if l.strip() and l[0] != '#'} if (R / 'latin_own.tsv').exists() else {}
out = []; left = []; src = []
for p, a, b, k, e in F:
    if p is None or k != 'a': continue
    key = '%s.%d' % (p, a) if a == b else '%s.%d-%d' % (p, a, b); s = txt(p, a, b); n = bare(iast.lat(s))
    if key in OWN: assert bare(OWN[key]) == n, (key, bare(OWN[key]), n); out.append((key, OWN[key])); continue
    if n in K: out.append((key, K[n][1])); src.append((key, K[n][0])); continue
    c = max(K, key=lambda x: difflib.SequenceMatcher(None, x, n, autojunk=False).ratio()); left.append((key, s.strip(), K[c][0], K[c][1], [(o, c[i:j], n[x:y]) for o, i, j, x, y in difflib.SequenceMatcher(None, c, n, autojunk=False).get_opcodes() if o != 'equal']))
(R / 'latin.tsv').write_text('\n'.join('\t'.join(x) for x in out) + '\n', encoding='utf-8', newline='\n'); (R / 'latin_from.tsv').write_text('\n'.join('\t'.join(x) for x in src) + '\n', encoding='utf-8', newline='\n')
if __name__ == '__main__':
    print(len(out), 'verses taken,', len(left), 'left')
    for x in left: print(x[0], '~', x[2], '|', x[1][:200].replace('\n', ' / '), '|', x[3][:200], '|', x[4][:6])
