# -*- coding: utf-8 -*-
"""The whole English of Nilakantha beside the Sanskrit for a reader, with planted mistakes (the list is in tr/keys and not for the reader).
  python -B -X utf8 nilakantha/tr/read.py write     tr/read/part_01.txt ...; tr/keys/part_01.json ...
  python -B -X utf8 nilakantha/tr/read.py score     which planted mistakes the rows (tr/read/rows_01.tsv ...) name; the other rows into tr/read/found.tsv
Reads tr/first.json (rows [passage, first, last, kind, English]) and tr/first_notes.tsv.      Claude Opus 5.6 at effort max, 28 December 2026"""
import json, random, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; D = R / 'read'; K = R / 'keys'; N = 10
P2 = [('greater', 'smaller'), ('north', 'south'), ('northern', 'southern'), ('east', 'west'), ('eastern', 'western'), ('sum', 'difference'), ('added', 'subtracted'), ('multiply', 'divide'), ('multiplied', 'divided'), ('slow', 'fast'), ('more', 'less'), ('longer', 'shorter'), ('apogee', 'perigee'),
      ('mean', 'true'), ('above', 'below'), ('inside', 'outside'), ('even', 'odd'), ('forwards', 'backwards'), ('rises', 'sets'), ('rising', 'setting'), ('solar', 'lunar'), ('zenith', 'horizon'), ('increases', 'decreases'), ('before', 'after')]
SW = [(r'\b%s\b' % x, y) for a, b in P2 for x, y in ((a, b), (b, a))] + [(r'\bbase\b', 'upright'), (r'\bupright\b', 'base'), (r'\bhypotenuse\b', 'upright'), (r'\bnot\b ', ''), (r'\bonly\b ', ''), (r'\bdeclination\b', 'latitude'), (r'\bcircumference\b', 'diameter'), (r'\bdiameter\b', 'circumference'), (r'\barc\b', 'Sine'), (r'\bsquare of\b', 'cube of'),
      (r'\ball\b', 'some'), (r'\bfirst\b', 'second'), (r'\bsecond\b', 'third'), (r'\bhalf\b', 'a quarter of'), (r'\bcolatitude\b', 'latitude'), (r'\bCosine\b', 'Sine'), (r'\bequator\b', 'ecliptic'), (r'\becliptic\b', 'horizon')]
def load():
    L = json.load(open(R / 'first.json', encoding='utf-8')); U = {u['id']: u for u in json.load(open(R / 'units.json', encoding='utf-8'))}; S = {}
    for l in open(R / 'first_notes.tsv', encoding='utf-8'):
        r = l.rstrip('\n').split('\t')
        if len(r) > 4: p, n = r[0].split('.'); S.setdefault(p, []).append((int(re.split('[-–]', n)[0]), r))
    out = []
    for p, a, b, k, e in L:
        if p is None: out.append(dict(id='', k='H', e=e, s='', n=[])); continue
        X = [x for x in U[p]['items'] if a <= x['n'] <= b]; out.append(dict(id='%s.%s' % (p, a if a == b else '%d-%d' % (a, b)), k=k, e=e, s=' '.join(x['t'].replace('\n', ' / ') for x in X), n=[r for n, r in S.get(p, []) if a <= n <= b], page=X[0]['page'], p=p))
    return out
def parts():
    A = load(); w = lambda x: len(x['s']) + len(x['e']); tot = sum(map(w, A)); out = [[]]; s = 0; last = None
    for x in A:
        if s > tot / N * len(out) and x['k'] != 'H' and x['p'] != last: out.append([])
        if x['k'] != 'H': last = x['p']
        out[-1].append(x); s += w(x)
    return out
if __name__ == '__main__':
    P = parts()
    if sys.argv[1] == 'write':
        for n, L in enumerate(P, 1):
            rng = random.Random('nilakantha %d' % n); cand, key, used = [], {}, set()
            for x in L:
                if len(x['e'].split()) < 25 or x['k'] != 's': continue
                for a, b in SW: cand += [(x['id'], m.start(), m.end(), b) for m in re.finditer(a, x['e'])]
                cand += [(x['id'], m.start(), m.end(), None) for m in re.finditer(r'(?<![\d,./])\d{2,5}(?![\d,./]*\d)', x['e'])]
            E = {x['id']: x['e'] for x in L}; rng.shuffle(cand); nl = 0
            for u, s, z, b in cand:
                w = E[u][s:z]
                if len(key) >= 9: break
                if u in key or w in used or (b is None and nl >= 2): continue
                if b is None: i = rng.randrange(len(w)); b = w[:i] + rng.choice([c for c in '123456789' if c != w[i]]) + w[i + 1:]; nl += 1
                key[u] = [s, w, b]; used.add(w)
            t = []
            for x in L:
                e = x['e']
                if x['k'] == 'H': t.append('[heading of ours] ' + e); continue
                if x['id'] in key: s, w, b = key[x['id']]; e = e[:s] + b + e[s + len(w):]
                t.append('\n'.join(['[%s]%s' % (x['id'], {'a': ' verse of Āryabhaṭa', 'v': ' quoted verse'}.get(x['k'], '')), 'S: ' + x['s'], 'E: ' + e] + ['N: %s | %s | %s | %s' % tuple(r[1:5]) for r in x['n']]))
            (D / ('part_%02d.txt' % n)).write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n'); json.dump(key, open(K / ('part_%02d.json' % n), 'w', encoding='utf-8'), ensure_ascii=False); print(n, len(L), 'pieces', L[0]['id'], 'to', L[-1]['id'], sum(map(len, t)), 'characters', sum(len(x['s'].split()) for x in L), 'Sanskrit words', sum(len(x['e'].split()) for x in L), 'English', len(key), 'planted')
        s = (R / 'instructions.txt').read_text('utf-8'); (D / 'GLOSSARY.txt').write_text(s[s.index('THE GLOSSARY'):s.index('Two examples.')].strip() + '\n', encoding='utf-8', newline='\n')
    else:
        rest = []; tot = hit = 0
        for n, L in enumerate(P, 1):
            f = D / ('rows_%02d.tsv' % n)
            if not f.exists(): print(n, 'no rows'); continue
            E = {x['id']: x['e'] for x in L}; key = json.load(open(K / ('part_%02d.json' % n), encoding='utf-8')); got = set()
            for l in f.read_text('utf-8').split('\n'):
                q = [c.strip() for c in l.split('\t')] + [''] * 5
                if not q[0]: continue
                u = q[0].strip('[]'); e = E.get(u, '')
                if u in key:
                    s, w, b = key[u]; g = e[:s] + b + e[s + len(w):]; a = g.find(q[2])
                    if a >= 0 and a <= s <= a + len(q[2]):
                        got.add(u)
                        if e.count(q[3]) >= 1: continue
                rest.append([u, q[1], q[2], q[3], q[4]])
            tot += len(key); hit += len(got); print(n, len(got), 'of', len(key), 'planted found; missed', [(u, key[u][1:3]) for u in key if u not in got])
        (D / 'found.tsv').write_text('\n'.join('\t'.join(r) for r in rest) + '\n', encoding='utf-8', newline='\n'); print(hit, 'of', tot, 'planted mistakes found;', len(rest), 'other rows')
