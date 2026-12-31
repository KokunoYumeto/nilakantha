# -*- coding: utf-8 -*-
"""Times of the meetings between the 5-minute steps (jpl/), and the weekday of every day number.   Claude Opus 5.6 at effort max, 31 December 2026"""
import table as T, fetch as F
WD = ['Friday', 'Saturday', 'Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday']
def cross(R, f, up=None):      # moments at which f changes its sign, by linear interpolation
    v = [f(i) for i in range(len(R))]; return [R[i]['jd'] + v[i] / (v[i] - v[i + 1]) * (R[i + 1]['jd'] - R[i]['jd']) for i in range(len(v) - 1) if v[i] * v[i + 1] <= 0 and v[i] != v[i + 1]]
def at(A, B, jd):
    i = min(range(len(A)), key=lambda q: abs(A[q]['jd'] - jd)); return round(T.sep(A[i], B[i]), 2), round((A[i]['lon'] - B[i]['lon'] + 180) % 360 - 180, 2), round(A[i]['lat'] - B[i]['lat'], 2), round(A[i]['el'], 1), round(B[i]['el'], 1)
for a, b, n, *_ in F.PAIRS:
    A, B, S = (T.rows('p%d_%s%s_%s' % (n, a, b, x)) for x in (a, b, 'sun')); hz = lambda R: [T.lmt(x) for x in cross(R, lambda i: R[i]['el'] + .57)]      # planets with refraction at the horizon
    sun = cross(S, lambda i: S[i]['el'] + .83); print(n, WD[n % 7], a, b, '| Sun at the horizon', [T.lmt(x) for x in sun], '| Sun 18 below', [T.lmt(x) for x in cross(S, lambda i: S[i]['el'] + 18)], '|', a, hz(A), b, hz(B), '| same longitude', [T.lmt(x) for x in cross(A, lambda i: (A[i]['lon'] - B[i]['lon'] + 180) % 360 - 180)])
    if sun: print('     when the Sun is at the horizon: apart, in longitude, in latitude, heights', at(A, B, sun[0]), ' 24 min before:', at(A, B, sun[0] - 24 / 1440), ' 60 min before:', at(A, B, sun[0] - 1 / 24), ' 60 min after:', at(A, B, sun[0] + 1 / 24))
    if a == 'moon': c = cross(A, lambda i: T.sep(A[i], B[i]) - A[i]['diam'] / 7200); print('     behind the disk of the Moon from/to', [T.lmt(x) for x in c])
print({n: WD[n % 7] for n in list(F.SOL) + list(F.LUN)})
