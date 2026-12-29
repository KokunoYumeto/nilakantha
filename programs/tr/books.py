# -*- coding: utf-8 -*-
"""The verses that Nilakantha quotes, group by group: which book, and where. Reads tr/quotes.json (found by comparison) and the names that he gives himself (HAND below, typed after reading the words before each verse).
  python -B -X utf8 nilakantha/tr/books.py [open]      writes tr/books.json [[passage, first, last, work, place, 'found'|'named'|'own'|'']]; open: prints the groups that have no work yet
Claude Opus 5.6 at effort max, 28 December 2026"""
import collections, json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; U = json.load(open(R / 'units.json', encoding='utf-8')); Q = json.load(open(R / 'quotes.json', encoding='utf-8'))
# texts of the comparison: short name here, order in which they are believed when several have the verse
T = {'AryabhaTa-AryabhaTIya': 'Ā', 'sUryasiddhAnta': 'SS', 'bhAskara-lIlAvatI': 'L', 'Mahabhaskariya': 'MBh', 'Laghubhaskariya': 'LBh', 'Brahmagupta BSS': 'BSS', 'varAhamihira-bRhatsaMhitA': 'BS', 'bhAskara-bIjagaNita': 'BG', 'viSNupurANa-crit': 'ViP', 'bhAgavatapurANa': 'BhP', 'manusmRti': 'Manu', 'bhartRhari-vAkyapadIya': 'VP', 'Tantrasangraha': 'TS', 'Siddhantadarpana': 'SD', 'Siddhantasekhara': 'SŚ', 'brahmANDapurANa': 'BḍP', 'matsyapurANa1-176': 'MP', 'nAradapurANa': 'NP', 'AryabhaTa-AryabhaTIya-comm': 'Bh1', 'brahmagupta-brAhmasphuTasiddhAnta': 'BSS', 'lagadha-RgvedavedAGgajyotiSa': 'VJ', 'ApastambazulbasUtra': 'ĀpŚ', 'Siddhantasiromani': 'SŚi'}
O = list(T)
F = collections.defaultdict(list)
for p, n, r, t, pl, w in Q:
    if r >= .66: F[p, n].append((O.index(t), -r, T[t], pl))
def found(p, n):
    L = sorted(F.get((p, n), [])); L = [x for x in L if -x[1] >= max(-y[1] for y in L) - .2]; return (L[0][2], '2.34' if (L[0][2], L[0][3]) == ('SS', '3.34') else L[0][3], -L[0][1]) if L else None      # the digital text has 3.34b for 2.34b
G = []
for u in U:
    for x in u['items']:
        if x['k'] != 'v': continue
        f = found(u['id'], x['n']); g = G[-1] if G else None
        if g and g[0] == u['id'] and g[2] == x['n'] - 1 and (f[0] if f else None) == g[3]: g[2] = x['n']; g[4].append(f[1] if f else ''); continue
        G.append([u['id'], x['n'], x['n'], f[0] if f else None, [f[1] if f else '']])
# typed by hand from the words before each verse: passage.sentence | work | place | how known: named (he names author or book), own (his own verses or books), seen (recognized, place looked up in the edition given), said (only "it is said", "someone")
HAND = {'G01.25': ('BrB', ['12'], 'found'), 'K07.71': ('Prabhākara', '', 'named'),
    l.split('|')[0]: l.split('|')[1:] for l in """G01.8|N||own
G01.35|Vṛddhagarga||named
G01.40|||said
G03.1|N||own
G03.16|Vaijayantī||named
G04.190|Garga||named
G04.281|Govindasvāmin||named
G04.382|||said
G05.172|||said
G06.225|||said
G06.278|Sūryadeva||named
G07.47|PS|13.40|seen
G10.31|Mādhava||named
G10.39|||said
G12.62|||said
G12.194|GS||own
G12.225|Pārthasārathi Miśra||named
G12.250|Mādhava||named
G12.510|GS||own
G13.30|Mādhava||named
G13.32|||said
G16.167|L|Lil_135|seen
G17.27|Sundarī||named
G17.244|GS||own
G17.256|GS||own
G25.72|||said
G26.45|||said
G26.48|||said
G28.17|Jātaka||named
G28.20|Jātaka||named
G28.23|Parāśara||named
G31.14|LM||named
G32.8|||said
G32.144|Parameśvara SDī||named
G32.192|||said
G32.266|Govindasvāmin||named
G32.444|N||own
K01.8|N||own
K04.33|||said
K06.32|SS||named
K07.67|||said
G12.203|||said
K07.93|LM||named
K11.69|PS|15.20|named
L47.308|||said
L47.320|LM||named
K08.52|Garga||named
K08.59|PS||named
K08.65|Kumārila||named
K08.85|PS||named
K08.91|SŚ||named
K08.106|Parāśara||named
K10.167|SŚ||named
K10.185|SŚ||named
K10.188|SŚ||named
K11.72|||said
K12.380|Mūṣika||named
K12.396|LM||named
K13.108|MBh|4.2|named
K13.221|N||own
L01.8|N||own
L01.41|||said
L03.187|Parameśvara SDī||named
L06.13|PS|13.1|seen
L07.19|||said
L10.7|||said
L11.6|Bhāskara||named
L11.10|Brahmasiddhānta||named
L11.14|SŚ||named
L11.17|SŚ||named
L11.20|SŚ||named
L11.43|Parameśvara GDī||named
L14.24|PS|13.10|named
L32.52|||said
L32.79|N||own
L32.107|TS|3.105|own
L33.69|Mādhava||named
L33.147|Parameśvara||named
L34.6|Parameśvara||named
L35.65|LM||named
L36.109|LM||named
L36.114|||said
L36.140|||said
L37.9|||said
L44.37|||said
L45.241|TS|6.9|own
L45.294|CG||own
L45.328|LM||named
L45.350|TS|8.19|own
L45.363|TS|8.33|own
L47.17|||said
L47.19|Taittirīya||named
L47.26|||said
L47.38|||said
L47.67|LM||named
L47.80|N||own
L47.192|N||own
L47.208|N||own
L47.279|N||own
L47.287|||said
L47.292|||said
L47.295|Lalla||named
L47.316|LM||named
L47.324|Parameśvara DG||named
L47.329|||said
L47.366|||said
L47.369|||said
L47.385|Parameśvara DG||named
L47.404|Parameśvara SDī||named
L48.9|SŚ||named
L48.15|Garga||named
L49.13|Kumārila||named
L49.16|Padmapāda||named
L49.19|Kumārila||named
L49.27|Garga||named
L49.37|||said
L49.43|Manu||named
L49.64|Vyāsa||named
L50.6|N||own""".split('\n')}
if __name__ == '__main__':
    print(len(G), 'groups,', sum(1 for g in G if g[3]), 'found'); I = {u['id']: u['items'] for u in U}
    if 'open' in sys.argv:
        for g in G:
            if g[3] or '%s.%d' % (g[0], g[1]) in HAND: continue
            i = g[1] - 2; b = re.sub(r'\s+', ' ', I[g[0]][i]['t'])[-46:] if i >= 0 else ''; a = I[g[0]][g[2]]['t'][:34].replace('\n', ' ') if g[2] < len(I[g[0]]) else ''
            print('%s.%d%s | %s | %s | %s' % (g[0], g[1], '-%d' % g[2] if g[2] > g[1] else '', b, I[g[0]][g[1] - 1]['t'].replace('\n', ' ')[:44], a))
    else:
        out = []
        for g in G:
            k = '%s.%d' % (g[0], g[1]); h = HAND.get(k)
            if h: out.append([g[0], g[1], g[2], h[0], h[1], h[2]])
            else: out.append([g[0], g[1], g[2], g[3] or '', g[4], 'found' if g[3] else ''])
        json.dump(out, open(R / 'books.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0); C = collections.Counter(x[3] for x in out for _ in range(x[2] - x[1] + 1)); print(len(out), 'groups', C.most_common())
        print(' | '.join('%s.%d%s %s %s' % (g[0], g[1], '-%d' % g[2] if g[2] > g[1] else '', g[3], ','.join(g[4])) for g in G if g[3]))
