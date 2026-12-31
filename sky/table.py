# -*- coding: utf-8 -*-
"""The 25 observations beside JPL's DE441 (files in jpl/, written by fetch.py). Local mean time of the Nila (75.97 E); altitudes of the center, airless and with refraction.
  python -I -B -X utf8 table.py            Claude Opus 5.6 at effort max, 31 December 2026"""
import json, math, pathlib, sys
import fetch as F
H = pathlib.Path(__file__).parent; J = H / 'jpl'; LON = 75.97 / 360
def rows(name):
    t = (J / (name + '.txt')).read_text(encoding='utf-8').split('$$SOE')[1].split('$$EOE')[0].strip().splitlines(); R = []
    for l in t:
        c = [x.strip() for x in l.split(',')]; f = lambda x: float(x) if x not in ('n.a.', '') else None
        R.append(dict(jd=float(c[0]), ra=f(c[3]), dec=f(c[4]), az=f(c[5]), el=f(c[6]), diam=f(c[7]), dist=f(c[8]), lon=f(c[10]), lat=f(c[11])))
    return R
def sep(a, b):
    v = lambda r: (math.cos(math.radians(r['dec'])) * math.cos(math.radians(r['ra'])), math.cos(math.radians(r['dec'])) * math.sin(math.radians(r['ra'])), math.sin(math.radians(r['dec']))); p, q = v(a), v(b)
    c = (p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0]); return math.degrees(math.atan2(math.sqrt(sum(x*x for x in c)), sum(x*y for x, y in zip(p, q))))
def lmt(jd): h = ((jd + LON + .5) % 1) * 1440; h = round(h); return '%d:%02d' % (h // 60 % 24, h % 60)
def refr(e): return 1.02 / math.tan(math.radians(e + 10.3 / (e + 5.11))) / 60 if e > -1.5 else 0      # Saemundsson, degrees
def inter(R, i, key): return R[i][key]
def solar(n, s):
    S, M = rows('s%d_sun_%s' % (n, s)), rows('s%d_moon_%s' % (n, s)); m = []
    for a, b in zip(S, M): rs, rm = a['diam'] / 7200, b['diam'] / 7200; m.append((rs + rm - sep(a, b)) / (2 * rs))
    h = max(range(len(m)), key=m.__getitem__); on = [i for i, x in enumerate(m) if x > 0]
    o = dict(max=lmt(S[h]['jd']), size=round(m[h], 3), el_max=round(S[h]['el'], 1), ratio=round(M[h]['diam'] / S[h]['diam'], 4))
    if on: o.update(begin=lmt(S[on[0]]['jd']), end=lmt(S[on[-1]]['jd']), el_begin=round(S[on[0]]['el'], 1), el_end=round(S[on[-1]]['el'], 1), minutes=round((S[on[-1]]['jd'] - S[on[0]]['jd']) * 1440))
    up = [i for i in range(len(S) - 1) if (S[i]['el'] + refr(S[i]['el']) + S[i]['diam'] / 7200) * (S[i + 1]['el'] + refr(S[i + 1]['el']) + S[i + 1]['diam'] / 7200) <= 0]
    o['rise_set'] = [lmt(S[i]['jd']) for i in up]; top = max(range(len(S)), key=lambda i: S[i]['el']); o['noon'] = lmt(S[top]['jd'])
    if s == 'nila':      # when does the Sun have the heights that belong to the shadows
        o['_S'] = S
    return o
def lunar(n):
    S, M, A = rows('l%d_sun_geo' % n), rows('l%d_moon_geo' % n), rows('l%d_moon_nila' % n); g = []
    for a, b in zip(S, M):
        q = 180 - sep(a, b); km = b['dist'] * 149597870.7; par = math.degrees(math.asin(6378.137 / km)); mr = b['diam'] / 7200; sr = a['diam'] / 7200; um = 1.02 * (.998340 * par + 8.794 / 3600 / a['dist'] - sr); g.append((um + mr - q) / (2 * mr))
    h = max(range(len(g)), key=g.__getitem__); on = [i for i, x in enumerate(g) if x > 0]; o = dict(max=lmt(S[h]['jd']), size=round(g[h], 3), el_max=round(A[h]['el'], 1), gap_arcmin=round(-g[h] * M[h]['diam'] / 60, 1) if g[h] < 0 else None)
    if on: o.update(begin=lmt(S[on[0]]['jd']), end=lmt(S[on[-1]]['jd']), el_begin=round(A[on[0]]['el'], 1), el_end=round(A[on[-1]]['el'], 1))
    tot = [i for i, x in enumerate(g) if x >= 1]
    if tot: o['total'] = lmt(S[tot[0]]['jd']) + '-' + lmt(S[tot[-1]]['jd'])
    return o
def pair(a, b, n):
    A, B, S = (rows('p%d_%s%s_%s' % (n, a, b, x)) for x in (a, b, 'sun')); d = [sep(p, q) for p, q in zip(A, B)]; h = min(range(len(d)), key=d.__getitem__); L = [(p['lon'] - q['lon'] + 180) % 360 - 180 for p, q in zip(A, B)]
    rise = [i for i in range(len(S) - 1) if (S[i]['el'] + .83) * (S[i + 1]['el'] + .83) <= 0]; o = dict(least=round(d[h], 2), least_at=lmt(A[h]['jd']), sun=[lmt(S[i]['jd']) for i in rise], moon_radius=round(A[h]['diam'] / 7200, 3) if a == 'moon' else None)
    def at(i): return dict(t=lmt(A[i]['jd']), apart=round(d[i], 2), dlon=round(L[i], 2), dlat=round(A[i]['lat'] - B[i]['lat'], 2), el=(round(A[i]['el'], 1), round(B[i]['el'], 1)), sun=round(S[i]['el'], 1))
    o['rows'] = [at(i) for i in range(0, len(A), 6)]
    for k, x in ((a, A), (b, B)): o['cross_' + k] = [lmt(x[i]['jd']) for i in range(len(x) - 1) if x[i]['el'] * x[i + 1]['el'] <= 0]
    z = [i for i in range(len(L) - 1) if L[i] * L[i + 1] <= 0 and abs(L[i]) < 5]; o['same_longitude'] = [lmt(A[i]['jd']) for i in z]
    return o
if __name__ == '__main__':
    out = {}
    for n in F.SOL:
        r = solar(n, 'nila'); S = r.pop('_S'); k = solar(n, 'gok'); k.pop('_S', None); out[n] = dict(nila=r, gokarna=k); print(n, 'NILA', r); print('        GOK ', k)
    for n in F.LUN: out[n] = lunar(n); print(n, out[n])
    for a, b, n, *_ in F.PAIRS:
        r = pair(a, b, n); out['%d%s%s' % (n, a, b)] = r; print(n, a, b, {k: v for k, v in r.items() if k != 'rows'}); [print('      ', x) for x in r['rows']]
    json.dump(out, open(H / 'results.json', 'w', encoding='utf-8'), indent=1)
