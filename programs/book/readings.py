# -*- coding: utf-8 -*-
"""The brackets of the editors of 1930-1957 in the Sanskrit text, taken out for the book and listed at its end.
  (X?Y)  the manuscripts have X, the editors propose Y: Y is printed      (X?)  the editors ask whether X is to be left out: it is left out (looked at one by one, 28 December: the sense asks for it in all 38 places)
  (X?!Y) a slip of the print that we have corrected (tr/slips.tsv): Y is printed
  (?)    the editors doubt the words before it: they stay                 (Z)   supplied by the editors: Z is printed
  python -B -X utf8 nilakantha/book/readings.py      counts them and shows some
Claude Opus 5.6 at effort max, 28 December 2026"""
import collections, json, re, sys; from pathlib import Path
TR = Path(__file__).resolve().parent.parent / 'tr'; B = re.compile(r'\(([^()?]*)(\?)?([^()?]*)\)'); REFS = ('अ० १. सू० १०',)      # a reference that the editors put into the text
def new(m): return '' if m[1].strip() in REFS and not m[2] else m[3].lstrip('!').strip() if m[2] else m[1]
def old(m): return m[1].strip() if m[2] else ''
APART = [x.split('|') for x in 'मध्यगतायाभुजायाः|मध्यगताया भुजायाः;शब्दोक्तस्यच|शब्दोक्तस्य च;संवर्गस्यच|संवर्गस्य च;आद्यस्थानएक|आद्यस्थान एक;अन्यादृशीपरि|अन्यादृशी परि;ह्यन्यादृशीपरि|ह्यन्यादृशी परि;वर्गस्यगतिर्हि|वर्गस्य गतिर्हि;तावन्त्येवचत्वारि|तावन्त्येव चत्वारि;संयोज्यश्लिष्टं|संयोज्य श्लिष्टं;तुल्यइच्छा|तुल्य इच्छा;यथात्रापिभाज्य|यथात्रापि भाज्य;त्वादधउपरि|त्वादध उपरि;मध्यमंन्यूनम्|मध्यमं न्यूनम्;मध्येग्रहो|मध्ये ग्रहो;भागस्यतुल्यस्य|भागस्य तुल्यस्य;विषयन्तत्|विषयं तत्;एव मूर्ध्वार्धेऽपि|एवमूर्ध्वार्धेऽपि'.split(';')]      # words that run together where the bracket stood
def tidy(t):
    t = re.sub(r'(?<=\S) {2,}', ' ', t)
    for a, b in APART: t = t.replace(a, b)
    return t
def plain(t): return tidy(B.sub(new, t)) if '(' in t else t
def kind(m): return 'ours' if m[2] and m[3].startswith('!') else 'doubted' if m[2] and not m[1].strip() and not m[3].strip() else 'left out' if m[2] and not m[3].strip() else 'changed' if m[2] else 'reference' if m[1].strip() in REFS else 'supplied'
def rows(units):      # [passage, sentence, page, kind, the words as printed here, the words of the manuscripts]
    out = []; strip = '।॥“”‘’,;— '
    for u in units:
        for x in u['items']:
            t = x['t'].replace('\n', ' ')
            for m in B.finditer(t):
                a = m.start()
                while a and t[a - 1] not in ' -': a -= 1
                b = m.end()
                while b < len(t) and t[b] != ' ': b += 1
                pre, post = t[a:m.start()], t[m.end():b]; P, Q = B.sub(new, pre), B.sub(new, post); w = tidy(P + new(m) + Q).strip(strip); v = tidy(P + old(m) + Q).strip(strip)
                if not w or not v:      # a whole word is missing on one side: the word before it is given on both
                    c = B.sub(new, t[:a]).strip().split(' ')[-1].strip(strip) if a else ''; w = (c + ' ' + w).strip(); v = (c + ' ' + v).strip()
                out.append([u['id'], x['n'], x['page'], kind(m), w, v.replace('्ा', 'ा')])
    return out
if __name__ == '__main__':
    U = json.load(open(TR / 'units.json', encoding='utf-8')); R = rows(U); print(len(R), collections.Counter(r[3] for r in R)); print('same on both sides:', [r for r in R if r[4] == r[5] and r[3] != 'doubted'][:10]); print('brackets left:', [(u['id'], x['n']) for u in U for x in u['items'] if re.search(r'[()]', plain(x['t']))])
    for k in ('left out', 'supplied', 'changed', 'doubted', 'reference', 'ours'): print(k, ' | '.join('%s.%d %s ] %s' % (r[0], r[1], r[4], r[5]) for r in R if r[3] == k)[:3500])
