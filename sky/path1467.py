# -*- coding: utf-8 -*-
"""Where the eclipse of 6 March 1467 was total: magnitude and the side that stayed bright, for latitudes along the coast. JPL Horizons, one request at a time.   Claude Opus 5.6 at effort max, 31 December 2026"""
import fetch as F, table as T, math
F.BODY.update({})
for lat, lon in ((9.5, 76.3), (10.0, 76.2), (10.5, 76.05), (11.5, 75.75), (12.0, 75.3), (12.5, 74.95), (13.0, 74.8), (13.5, 74.7), (14.0, 74.5)):
    s = '%s,%s,0' % (lon, lat)
    for b in ('sun', 'moon'): F.ask('t1668478_%s_%s' % (b, lat), b, s, F.jd(1668478, 10), F.jd(1668478, 11.6), '1 m')
    S, M = T.rows('t1668478_sun_%s' % lat), T.rows('t1668478_moon_%s' % lat); m = [(a['diam'] / 7200 + b['diam'] / 7200 - T.sep(a, b)) / (a['diam'] / 3600) for a, b in zip(S, M)]; h = max(range(len(m)), key=m.__getitem__); d = (M[h]['dec'] - S[h]['dec']) * 60
    print(lat, lon, 'magnitude %.3f' % m[h], T.lmt(S[h]['jd']), 'Moon north of the Sun by %.2f arcmin' % d, '-> rim stays', 'south' if d > 0 else 'north')
