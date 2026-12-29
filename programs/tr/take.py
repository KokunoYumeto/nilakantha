# -*- coding: utf-8 -*-
"""Takes the answers of the translator (GT/raw/NAME_out.jsonl), checks them against the numbered sentences (tr/units.json) and writes tr/NAME.json [[place, first, last, kind, English]] and tr/NAME_notes.tsv.
  python -B -X utf8 nilakantha/tr/take.py NAME [show|sa]      show: the English; sa: the Sanskrit before it.
Reports: sentences missing, doubled or out of order, verses that share a line, Sanskrit letters or stray signs in the English, lengths, words between asterisks, quotation marks, notes of an unknown kind, numbers that the program reads otherwise.
Claude Opus 5.6 at effort max, 28 December 2026"""
import collections, json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; sys.path.insert(0, str(R)); import numerals as N
RAW = Path('raw'); BAT = RAW.parent / 'batches'; KINDS = 'term slip doubt number source formula'.split()
U = {u['id']: u for u in json.load(open(R / 'units.json', encoding='utf-8'))}; DV = '[\u0900-\u097F]+'
def words(t): return len(re.findall(DV, t))
def asked(name):
    out = {}
    for l in open(BAT / (name + '.jsonl'), encoding='utf-8'):
        d = json.loads(l); t = d['body']['input'][0]['content'][0]['text']; m = re.search(r'each once, under its number: (.*)\.\n', t)
        out[d['custom_id']] = [(a, int(b), int(c)) for a, b, c in re.findall(r'(\w\d\d)\.(\d+) to (\d+)', m[1])] if m else None
    return out
def parse(name):
    A = {}; NT = []; bad = []; use = [0, 0, 0]
    for l in open(RAW / (name + '_out.jsonl'), encoding='utf-8'):
        d = json.loads(l); y = d['response']['body']; t = ''.join(z['text'] for o in y.get('output', []) if o['type'] == 'message' for z in o['content'] if z['type'] == 'output_text'); u = y.get('usage') or {}
        if u: use = [use[0] + u['input_tokens'], use[1] + u['output_tokens'], use[2] + u['output_tokens_details']['reasoning_tokens']]
        if y.get('status') != 'completed' or '=====BEGIN=====' not in t: bad.append((d['custom_id'], y.get('status'), t[:80])); continue
        b = t[t.index('=====BEGIN=====') + 15:t.index('=====END=====')]; n = t[t.index('=====NOTES=====') + 15:t.index('=====END NOTES=====')] if '=====NOTES=====' in t else ''; L = []
        for m in re.finditer(r'(?ms)^\[(H|\w\d\d\.\d+(?:[-–]\d+)?)[^\]\n]*\] ?(.*?)(?=^\[(?:H|\w\d\d\.\d+(?:[-–]\d+)?)[^\]\n]*\]|\Z)', b):
            e = re.sub(r'\s*\n\s*', ' ', m[2]).strip()
            if m[1] == 'H': L.append([None, 0, 0, 'H', e]); continue
            p, r = m[1].split('.'); r = re.split('[-–]', r); L.append([p, int(r[0]), int(r[-1]), '', e])
        A[d['custom_id']] = L
        for l in n.split('\n'):
            if l.strip(): c = [x.strip() for x in l.split('\t')]; (NT if len(c) == 5 and re.fullmatch(r'\w\d\d\.\d+(?:[-–]\d+)?', c[0]) and c[1] in KINDS else bad).append(c)
    return A, NT, bad, use
def check(name, A, NT):
    out = []; Q = asked(name)
    for cid, L in A.items():
        want = [(p, n) for p, a, b in Q[cid] for n in range(a, b + 1)] if Q[cid] else [(u['id'], x['n']) for u in U.values() for x in u['items'] if x['k'] == 'a']; got = [(p, n) for p, a, b, k, e in L if p for n in range(a, b + 1)]
        if got != want:
            c = collections.Counter(got); out += [(cid, 'missing', '%s.%d' % w) for w in want if w not in c] + [(cid, 'twice', '%s.%d' % w) for w in c if c[w] > 1] + [(cid, 'unknown', '%s.%d' % w) for w in c if w not in set(want)]
            if sorted(got) == sorted(want): out.append((cid, 'order', ''))
        for i, r in enumerate(L):
            p, a, b, k, e = r
            if not p:
                if len(e.split()) > 11 or i + 1 == len(L) or not L[i + 1][0]: out.append((cid, 'heading', e))
                continue
            X = [x for x in U[p]['items'] if a <= x['n'] <= b]; X = [x for x in X if x['k'] != 's' or re.sub('[ ।॥—-]', '', x['t']) != 'इति'] if any(x['k'] in 'av' for x in X) else X; K = {x['k'] for x in X}; pl = '%s.%d-%d' % (p, a, b); r[3] = X[0]['k'] if len(K) == 1 else 's' if K <= {'s', 'h'} else '?'
            if K & {'a', 'v'} and len(X) > 1: out.append((pl, 'verse shares a line', ''.join(x['k'] for x in X)))
            w, v = sum(words(x['t']) for x in X), len(e.split())
            if w > 8 and not 1.05 <= v / w <= 4.2 and k != 'H': out.append((pl, 'length', '%d to %d words' % (w, v)))
            if re.search('[\u0900-\u097F]', e): out.append((pl, 'Sanskrit letters', re.search('[\u0900-\u097F].{0,30}', e)[0]))
            if e.count('*') % 2: out.append((pl, 'asterisks', e[:80]))
            if e.count('"') % 2 or e.count('“') != e.count('”'): out.append((pl, 'quotation marks', e[:80]))
            if re.search(r'[{}<>\\#_|~]|\*\*|\$', e): out.append((pl, 'sign', re.search(r'.{0,20}(?:[{}<>\\#_|~$]|\*\*).{0,20}', e)[0]))
            if not e: out.append((pl, 'empty', ''))
    for c in NT:
        if c[1] == 'number':
            f = re.sub(r'[ ,]', '', c[3]); f = re.findall(r'\d+', f); s = c[2]
            if f and re.search(DV, s):
                try: v = {N.katapayadi(s), N.aryabhata(s)}
                except KeyError: v = set()
                if int(max(f, key=len)) not in v: c.append('by hand')
    return out
if __name__ == '__main__':
    name = sys.argv[1]; A, NT, bad, use = parse(name); res = check(name, A, NT); L = [r for c in A.values() for r in c]
    print(len(A), 'requests', len(L), 'lines', 'headings', sum(r[3] == 'H' for r in L), 'words', sum(len(r[4].split()) for r in L), 'notes', len(NT), dict(collections.Counter(c[1] for c in NT)), 'tokens in, out, thinking', use, '$%.2f' % (use[0] * 1e-6 + use[1] * 5e-6))
    print('bad', bad); print(dict(collections.Counter(r[1] for r in res))); [print('  ', *r) for r in res]
    json.dump(L, open(R / (name + '.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0); (R / (name + '_notes.tsv')).write_text('\n'.join('\t'.join(c) for c in NT) + '\n', encoding='utf-8', newline='\n')
    if {'show', 'sa'} & set(sys.argv):
        for p, a, b, k, e in L:
            if not p: print('\n## ' + e); continue
            if 'sa' in sys.argv: print('\n' + ' '.join(x['t'].replace('\n', ' / ') for x in U[p]['items'][a - 1:b]))
            print('[%s.%s]%s %s' % (p, a if a == b else '%d-%d' % (a, b), {'a': ' ĀRYABHAṬA', 'v': ' VERSE'}.get(k, ''), e))
        print('\nNOTES'); [print(' | '.join(c)) for c in NT]
