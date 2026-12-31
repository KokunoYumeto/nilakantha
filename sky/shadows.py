# -*- coding: utf-8 -*-
"""The shadows of the text as heights, for a man of 6 1/2 and of 7 of his own feet, beside the calculated contacts (jpl/).   Claude Opus 5.6 at effort max, 31 December 2026"""
import math, table as T
def when(R, h, near):      # the time nearest to the contact at which the body had the height h (degrees, with refraction, center)
    best = None
    for a, b in zip(R, R[1:]):
        x, y = a['el'] + T.refr(a['el']), b['el'] + T.refr(b['el'])
        if (x - h) * (y - h) <= 0 and x != y:
            t = a['jd'] + (h - x) / (y - x) * (b['jd'] - a['jd'])
            if best is None or abs(t - near) < abs(best - near): best = t
    return best
def contacts(n):
    S, M = T.rows('s%d_sun_nila' % n), T.rows('s%d_moon_nila' % n); m = [(a['diam'] + b['diam']) / 7200 - T.sep(a, b) for a, b in zip(S, M)]; on = [i for i, x in enumerate(m) if x > 0]; return S, on[0], on[-1]
W = [(1643524, 'touch', 11), (1648722, 'touch', 24), (1652000, 'touch', 40), (1652000, 'touch', 35), (1655484, 'release', 5.5), (1655662, 'touch', 15), (1655662, 'release', 10), (1655662, 'release', 9.5)]
print('day      what     shadow | calc time  height | 6.5 feet: height, minutes after the calculated contact | 7 feet')
for n, w, s in W:
    S, i, j = contacts(n); k = i if w == 'touch' else j; r = S[k]; out = []
    for H in (6.5, 7): h = math.degrees(math.atan(H / s)); t = when(S, h, r['jd']); out.append('%5.1f  %+5.1f min' % (h, (t - r['jd']) * 1440))
    print(n, '%-8s' % w, '%5s' % s, '|', T.lmt(r['jd']), '%5.1f' % (r['el'] + T.refr(r['el'])), '|', ' | '.join(out))
A = T.rows('l1655647_moon_nila'); L = T.lunar(1655647); import fetch as F
def idx(lm): return next(i for i, a in enumerate(A) if T.lmt(a['jd']) == lm)
for w, s, lm in (('touch', 15, L['begin']), ('release', 2, L['end'])):
    r = A[idx(lm)]; out = []
    for H in (6.5, 7): h = math.degrees(math.atan(H / s)); t = when(A, h, r['jd']); out.append('%5.1f  %+5.1f min' % (h, (t - r['jd']) * 1440) if t else '%5.1f never' % h)
    print(1655647, '%-8s' % w, '%5s' % s, '|', lm, '%5.1f' % (r['el'] + T.refr(r['el'])), '|', ' | '.join(out))
S, i, j = contacts(1668478); r = S[i]; t = when(S, 45, r['jd']); top = max(range(len(S)), key=lambda q: S[q]['el']); print(1668478, 'touch, shadow = gnomon: calc', T.lmt(r['jd']), round(r['el'], 1), '| 45 degrees at', T.lmt(t), '%+.1f min' % ((t - r['jd']) * 1440), '| release', T.lmt(S[j]['jd']), 'noon', T.lmt(S[top]['jd']), '%+.1f min' % ((S[top]['jd'] - S[j]['jd']) * 1440))
S, i, j = contacts(1647156)
for q in range(j - 2, len(S)):
    if S[q]['el'] + T.refr(S[q]['el']) + S[q]['diam'] / 7200 <= 0: print(1647156, 'release', T.lmt(S[j]['jd']), 'height', round(S[j]['el'] + T.refr(S[j]['el']), 2), '| upper edge sets', T.lmt(S[q]['jd']), '%.1f min later' % ((S[q]['jd'] - S[j]['jd']) * 1440)); break
S, i, j = contacts(1643524); print(1643524, 'lasts', round((S[j]['jd'] - S[i]['jd']) * 1440), 'min =', round((S[j]['jd'] - S[i]['jd']) * 60, 2), 'nadikas; noon to release', round((S[j]['jd'] - S[max(range(len(S)), key=lambda q: S[q]['el'])]['jd']) * 1440), 'min')
