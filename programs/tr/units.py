# -*- coding: utf-8 -*-
"""Nilakantha: the typed pages -> passages with numbered sentences.   python -B -X utf8 nilakantha/tr/units.py     (from NB)
A passage is what belongs to one verse (or group of verses) of Aryabhata: the words that lead to it, the verse, the commentary. Items of a passage: a = verse of Aryabhata, v = quoted verse, s = sentence of the prose
(cut at danda and double danda), h = heading. (X? Y) = the manuscripts have X, the print proposes Y; (Z) = the print supplies Z; both stay for the translator.
Writes tr/units.json: [{id, part, verses, items: [{n, k, t, page, line, par}]}]        Claude Opus 5.6 at effort max, 28 December 2026"""
import json, re, pathlib, collections, sys
H = pathlib.Path(__file__).resolve().parent.parent; DEV = '०१२३४५६७८९'; NUM = r'[०-९]+(?:\s*[,—–-]\s*[०-९]+)?(?:\s*१/२)?'; num = lambda s: int(''.join(str(DEV.index(c)) for c in s))
def lines(part):
    for p in sorted((H / 'text').glob(part + '*.txt')):
        for i, l in enumerate(p.read_text(encoding='utf-8').split('=====FOOT=====')[0].split('\n'), 1):
            if p.stem == 'G122' and i == 6: assert 'पूर्वोक्तावेव*' in l; l = l.replace('पूर्वोक्तावेव*', 'पूर्वोक्तावेव ........')      # the editor's star: something is lost here in both manuscripts
            if l.strip(): yield p.stem, i, re.sub(r'\^[0-9]+|\^\+|\*|†|^\+|(?<= )\+', '', l.replace('[?]', '')).rstrip()
def items(part):
    """blocks: (kind, [(page, line, text)]) ; prose lines run on, a paragraph mark or a verse ends them"""
    B = []
    for pg, i, l in lines(part):
        k, t = ('h', l[2:]) if l.startswith('= ') else ('a', l[2:]) if l.startswith('# ') else ('v', l[2:]) if l.startswith('> ') else ('p', l[1:]) if l.startswith('¶') else ('c', l)
        if k == 'c' and B and B[-1][0] == 'p': B[-1][1].append((pg, i, t))
        elif k == 'c': B.append(['p', [(pg, i, t)], False])                      # goes on after a verse
        elif k in 'av' and B and B[-1][0] == k and not B[-1][1][-1][2].rstrip('”’').endswith(('॥', '॥”')) : B[-1][1].append((pg, i, t))
        elif k in 'av' and B and B[-1][0] == k: B.append([k, [(pg, i, t)], False])
        else: B.append([k, [(pg, i, t)], k == 'p'])
    return B
def join(L):
    """the lines of a paragraph as one string, with the place of every line in it"""
    s, at = '', []
    for pg, i, t in L:
        t = t.strip(); hy = s.endswith('-') and not s.endswith('—')
        if hy: s = s[:-1]
        elif s: s += ' '
        at.append((len(s), pg, i)); s += t
    return s, at
def cut(s):
    """sentences: up to a danda that does not stand inside round brackets"""
    out, d, a = [], 0, 0; i = 0
    while i < len(s):
        c = s[i]
        if c == '(': d += 1
        elif c == ')': d -= 1
        elif c in '।॥' and d <= 0:
            j = i + 1
            m = re.match(r'\s*' + NUM + r'\s*॥', s[j:]) if c == '॥' else None      # the number of the verse
            if m: j += m.end()
            while j < len(s) and s[j] in '”’)': j += 1
            out.append((a, s[a:j])); a = j; i = j; continue
        i += 1
    if s[a:].strip(): out.append((a, s[a:]))
    return [(a + len(t) - len(t.lstrip()), t.strip()) for a, t in out if t.strip()]
U = []; NAME = dict(G='गणितपादः', K='कालक्रियापादः', L='गोलपादः')
if __name__ == '__main__':
    for part in 'GKL':
        B = items(part); cur = None; seq = []
        # intro words before a verse: the last prose block (after the number of the verse before) belongs to the next passage
        P = [];
        for k, L, par in B:
            if k == 'p':
                s, at = join(L); S = cut(s)
                for n, (a, t) in enumerate(S):
                    pos = max(x for x in at if x[0] <= a); P.append(dict(k='s', t=t, page=pos[1], line=pos[2], par=par and n == 0))
            else: P.append(dict(k=k, t=re.sub(r'\n\[', ' ', re.sub(r'-\n\[', '', '\n'.join(t.strip() for _, _, t in L))), page=L[0][0], line=L[0][1], par=False))
        Q = []                                                                   # the bare number of half a verse goes with the sentence before it
        for x in P:
            if x['k'] == 's' and Q and not re.search('[\u0904-\u0939]', x['t']): Q[-1]['t'] += ' ' + x['t']
            else: Q.append(x)
        P = Q
        # passages: a new one begins after a sentence that ends with the number of a verse
        cur = []; out = []
        for x in P:
            cur.append(x)
            if x['k'] in 'sv' and re.search(r'॥\s*' + NUM + r'\s*॥[”’)]*$', x['t']) : out.append(cur); cur = []
        if cur: out.append(cur)
        for i, o in enumerate(out, 1):
            v = [num(m) for x in o if x['k'] == 'a' for m in re.findall(r'॥\s*([०-९]+)\s*॥', x['t'])]
            for n, x in enumerate(o, 1): x['n'] = n
            U.append(dict(id='%s%02d' % (part, i), part=part, verses=v, items=o))
    json.dump(U, open(H / 'tr/units.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    W = lambda o: sum(len(re.findall(r'[\u0900-\u097F]+', x['t'])) for x in o)
    for u in U: print(u['id'], 'verses', u['verses'], 'items', len(u['items']), 'words', W(u['items']), collections.Counter(x['k'] for x in u['items']), u['items'][0]['page'], u['items'][0]['line'], '|', u['items'][-1]['t'][-40:].replace('\n', ' / '))
    print(len(U), 'passages', sum(W(u['items']) for u in U), 'words')
