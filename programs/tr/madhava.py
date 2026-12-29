# -*- coding: utf-8 -*-
"""Madhava's 24 sines, given in letters in the commentary (G12.250-255, page 55 of the print), read as numbers and compared with the exact sines.
  python -B -X utf8 nilakantha/tr/madhava.py      writes tr/madhava.json [[number, words, Roman letters, minutes, seconds, thirds, exact thirds, difference in thirds]]
Claude Opus 5.6 at effort max, 28 December 2026"""
import json, sys; from decimal import Decimal as D, getcontext; from pathlib import Path
R = Path(__file__).resolve().parent; sys.path[:0] = [str(R), str(R.parent.parent / 'tools')]; import numerals as N, iast
getcontext().prec = 40; PI = D('3.1415926535897932384626433832795028841971')
def sin(x):
    t = s = x; n = 1
    while abs(t) > D(10) ** -35: t = -t * x * x / ((n + 1) * (n + 2)); n += 2; s += t
    return s
def cut(words):      # the words of a half verse in two groups of eight syllables
    a, k = [], 0
    for w in words.split():
        a.append(w); k += len([1 for c, v in N.syllables(w) if v]);
        if k == 8: yield ' '.join(a); a, k = [], 0
    assert not a, words
if __name__ == '__main__':
    U = {u['id']: u for u in json.load(open(R / 'units.json', encoding='utf-8'))}; out = []; RAD = D(21600) / (2 * PI); M = D(21600) * D(900000000000) / (2 * D(2827433388233))
    for x in U['G12']['items']:
        if 250 <= x['n'] <= 255:
            for half in x['t'].replace('“', '').replace('!', '').replace('॥', '').replace('।', '').split('\n'):
                for w in cut(half):
                    d = ''.join(str(N.KTP[c[-1]] if c else 0) for c, v in N.syllables(w) if v)[::-1]; assert len(d) == 8, (w, d); m, s, t = int(d[:4]), int(d[4:6]), int(d[6:]); n = len(out) + 1; e = sin(PI * n / 48) * RAD * 3600; out.append([n, w, iast.lat(w), m, s, t, str(e.quantize(D('0.01'))), str((D(m * 3600 + s * 60 + t) - e).quantize(D('0.01')))])
    json.dump(out, open(R / 'madhava.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0); print(len(out), 'radius', RAD * 3600, 'with his circle', M * 3600)
    for r in out: print(*r[:1], '%d;%d,%d' % tuple(r[3:6]), r[7], r[2])
