# -*- coding: utf-8 -*-
"""Where the verses stand that Nilakantha quotes: compares every verse of kind v (tr/units.json) with the old texts in ../sources (Roman letters) and with our own texts of Brahmagupta.
  python -B -X utf8 nilakantha/tr/quotes.py        writes tr/quotes.json [[passage, number, likeness, text, place, words of the source]] and a list
Letters are compared without spaces, sandhi signs and the differences of nasals, sibilants, b and v. Claude Opus 5.6 at effort max, 28 December 2026"""
import collections, difflib, json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; sys.path.insert(0, str(R.parent.parent / 'tools')); import iast
SR = R.parent / 'sources'; BG = Path('publish'); G = 6
MAP = {'ś': 's', 'ṣ': 's', 'ḥ': '', 'v': 'b', 'ṁ': 'ṃ', "'": '', 'ḻ': 'l', 'ḷ': 'l'}
def norm(t, pos=False):
    t = t.lower(); out = []; P = []
    for i, c in enumerate(t):
        if c == 'h' and (i + 1 == len(t) or not t[i + 1].isalpha()): continue
        if c in 'ṃṅñṇnm':
            n = next((x for x in t[i + 1:i + 6] if x.isalpha()), ' ')
            if n not in 'aāiīuūṛṝeo' or c == 'ṃ': c = 'ṃ'
        c = MAP.get(c, c)
        if c and c.isalpha():
            if out and out[-1] == c and c not in 'aāiīuūeo': continue
            out.append(c); P.append(i)
    return (''.join(out), P) if pos else ''.join(out)
REF = [re.compile(p) for p in (r'([A-Za-zṚṛāśṣ]{2,8}_[0-9][0-9.,\-a-z*]*)', r'\|\|\s*([0-9]+[.,][0-9.,]+)', r'//\s*([0-9]+[.,][0-9.,]+)')]
def place(name, raw, a, b):
    if 'sUryasiddh' in name:
        m = [x for x in re.finditer(r'(\d+\.\d+)[a-d]?:', raw[max(0, a - 300):b])]; return m[-1][1] if m else ''
    if 'bRhatsaM' in name: m = list(re.finditer(r'(?m)^(\d+\.\(?\d+)', raw[max(0, a - 400):b])); return m[-1][1].replace('(', '') if m else ''
    for r in REF:
        m = r.search(raw, max(a, b - 40), b + 500)
        if m: return m[1]
    return ''
def sources():
    for f in sorted(SR.glob('sa_*.txt')): yield f.stem[3:], re.sub(r'%|@', '', f.read_text(encoding='utf-8', errors='replace')), None
    W = SR / 'wikisource'      # Sanskrit Wikisource, looked at only to find places
    for n, f in (('Mahabhaskariya', 'mahabhaskariya.txt'), ('Laghubhaskariya', 'laghubhaskariya.txt'), ('Siddhantasiromani', 'shiromani.txt'), ('Tantrasangraha', 'tantrasangraha.txt'), ('Siddhantasekhara', 'shekhara_pages.json'), ('Siddhantadarpana', 'darpana_pages.json')):
        if not (W / f).exists(): continue
        t = (W / f).read_text(encoding='utf-8'); d = json.loads(t) if f.endswith('.json') else None; L = [('p. ' + k, re.sub(r'<[^>]+>', '', v[1])) for k, v in d.items()] if d else []
        if not d:      # one piece for every verse number
            ch = '1'; a = 0
            for m in re.finditer(r'==\s*[^=\n]*==|॥\s*([०-९0-9]{1,3})\s*॥', t):
                if m[1] is None:
                    if a: ch = str(int(ch) + 1) if L else '1'
                    L.append((ch + '.0', t[a:m.start()])); a = m.end()
                else: L.append((ch + '.' + m[1].translate(str.maketrans('०१२३४५६७८९', '0123456789')), t[a:m.start()])); a = m.end()
            L.append(('end', t[a:]))
        T = ''; M = []
        for k, v in L: M.append((len(T), k)); T += iast.lat(v) + ' \n'
        yield n, T, M
    for n, f in (('Brahmagupta BSS', BG / 'text/text.json'), ('Brahmagupta KK', BG / 'khandakhadyaka/text/text.json')):
        d = json.load(open(f, encoding='utf-8')); d = d if isinstance(d, list) else d.get('verses', []); T = ''; M = []
        for v in d:
            k = '%s.%s' % (v.get('ch', v.get('chapter', '')), v.get('no', v.get('n', v.get('id', '')))); M.append((len(T), k)); T += iast.lat(v.get('text', v.get('sa', ''))) + ' \n'
        yield n, T, M
if __name__ == '__main__':
    U = json.load(open(R / 'units.json', encoding='utf-8')); Q = [(u['id'], x['n'], x['t'], norm(iast.lat(x['t']))) for u in U for x in u['items'] if x['k'] == 'v']; Q = [q for q in Q if len(q[3]) >= 18]
    QI = collections.defaultdict(list)
    for k, q in enumerate(Q):
        for j in range(len(q[3]) - G + 1): QI[q[3][j:j + G]].append((k, j))
    QI = {g: l for g, l in QI.items() if len(l) < 60}; best = collections.defaultdict(list)
    for name, raw, M in sources():
        S, P = norm(raw, True); V = collections.Counter()
        for i in range(len(S) - G + 1):
            l = QI.get(S[i:i + G])
            if l:
                for k, j in l: V[k, (i - j) // 12] += 1
        C = collections.defaultdict(list)
        for (k, d), n in V.items():
            n += V.get((k, d + 1), 0); C[k].append((n, d))
        for k, l in C.items():
            q = Q[k][3]
            for n, d in sorted(l, reverse=True)[:2]:
                if n < max(6, .16 * (len(q) - G + 1)): continue
                a = max(0, d * 12 - 6); s = S[a:a + len(q) + 30]; m = difflib.SequenceMatcher(None, q, s, autojunk=False); r = sum(b.size for b in m.get_matching_blocks() if b.size > 2) / len(q)
                if r < .55: continue
                B = [b for b in m.get_matching_blocks() if b.size > 2]; x, y = P[a + B[0].b], P[min(len(P) - 1, a + B[-1].b + B[-1].size - 1)]; pl = place(name, raw, x, y) if M is None else next(c for o, c in reversed(M) if o <= max(x, y - 6)); best[k].append((round(r, 2), name, pl, re.sub(r'\s+', ' ', raw[x:y + 1])[:150]))
        print(name, len(raw) // 1000, 'k', sum(1 for k in best if any(b[1] == name for b in best[k])), flush=True)
    out = [[Q[k][0], Q[k][1], *b] for k in sorted(best) for b in sorted(best[k], reverse=True)[:4]]; json.dump(out, open(R / 'quotes.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0); print(len(Q), 'verses compared,', len(best), 'found somewhere')
