# -*- coding: utf-8 -*-
"""The observations of Paramesvara and Nilakantha in the commentary on verse 48 of the chapter on the sphere (passage L47), calculated with today's ephemerides.
  PY313 -I -X utf8 nilakantha/tr/sky.py          needs astropy; writes sky.json beside this file and prints a table
Day 0 of the Kali count is Friday, 18 February 3102 BC (JD 588465.5 at midnight); times are those of the Nila river (75.97 E, 10.85 N); 300 seconds are taken for the slowing of the Earth's turning since then.
Claude Opus 5.6 at effort max, 29 December 2026"""
import json, pathlib, warnings; warnings.filterwarnings('ignore')
import numpy as np, astropy.units as u
from astropy.time import Time
from astropy.coordinates import EarthLocation, get_body, AltAz, GeocentricTrueEcliptic
LOC = EarthLocation(lon=75.97 * u.deg, lat=10.85 * u.deg); GOK = EarthLocation(lon=74.32 * u.deg, lat=14.54 * u.deg); DT = 300 / 86400; LON = 75.97 / 360
WD = ['Friday', 'Saturday', 'Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday']
def jul(n):
    b = n + 588466 + 1524; c = int((b - 122.1) / 365.25); d = int(365.25 * c); e = int((b - d) / 30.6001); D = b - d - int(30.6001 * e); M = e - 1 if e < 14 else e - 13; Y = c - 4716 if M > 2 else c - 4715
    return '%d %s %d' % (D, 'January February March April May June July August September October November December'.split()[M - 1], Y)
def times(n, a, b, k): x = n + np.arange(a, b, k); return x, Time(588465.5 + x - LON + DT, format='jd', scale='tt')      # x: Kali day with its fraction from local midnight
def alt(b, x, loc=LOC):      # altitude with the rotation of the Earth, from the hour angle of the mean Sun: enough for day and night
    jd = 588465.5 + x - LON; s = get_body(b, Time(jd + DT, format='jd', scale='tt'), location=loc); g = (280.46061837 + 360.98564736629 * (jd - 2451545.0)) % 360; ha = np.radians(g + loc.lon.deg - s.ra.deg); d = np.radians(s.dec.deg); p = loc.lat.rad
    return np.degrees(np.arcsin(np.sin(p) * np.sin(d) + np.cos(p) * np.cos(d) * np.cos(ha)))
def sep(a, b, t, loc=LOC): return get_body(a, t, location=loc).separation(get_body(b, t, location=loc)).deg
def radius(b, t, loc=LOC): R = dict(sun=695700, moon=1737.4)[b]; return np.degrees(np.arcsin(R / get_body(b, t, location=loc).distance.to(u.km).value))
hm = lambda x: '%d:%02d' % divmod(round((x % 1) * 1440), 60)
def solar(n, loc=LOC):
    x, t = times(n, .2, .8, 1 / 1440); q = sep('sun', 'moon', t, loc); rs, rm = radius('sun', t, loc), radius('moon', t, loc); m = (rs + rm - q) / (2 * rs); h = m.argmax(); on = np.where(m > 0)[0]; a = alt('sun', x, loc); r = dict(max=hm(x[h]), size=round(float(m[h]), 2), alt=round(float(a[h])))
    if len(on): r.update(begin=hm(x[on[0]]), end=hm(x[on[-1]]), alt_begin=round(float(a[on[0]])), alt_end=round(float(a[on[-1]])))
    return r
def lunar(n):
    x, t = times(n, -.7, 1.7, 1 / 480); s = get_body('sun', t); m = get_body('moon', t); q = 180 - m.separation(s).deg; D = m.distance.to(u.km).value; par = np.degrees(np.arcsin(6378 / D)); mr = np.degrees(np.arcsin(1737.4 / D)); um = 1.02 * (par + .0024 - .2665); g = (um + mr - q) / (2 * mr); h = g.argmax(); on = np.where(g > 0)[0]
    r = dict(max='%s, day %d' % (hm(x[h]), int(np.floor(x[h]))), size=round(float(g[h]), 2))
    if len(on): r.update(begin=hm(x[on[0]]), end=hm(x[on[-1]]))
    return r
def pair(a, b, n, frac, span=2):
    x, t = times(n + frac, 0, .001, 1); s0 = float(sep(a, b, t)[0]); y, T = times(n, -span, span, 1 / 96 if 'moon' in (a, b) else .125); q = sep(a, b, T); h = q.argmin(); L = [float(get_body(z, t).transform_to(GeocentricTrueEcliptic(equinox=t)).lon.deg[0]) for z in (a, b)]; return dict(at=hm(x[0]), alt_second=round(float(alt(b, x)[0]), 1), longitude=round((L[0] - L[1] + 180) % 360 - 180, 2), least_at=hm(y[h]), apart=round(s0, 2), least=round(float(q[h]), 2), least_day=int(np.floor(y[h])), alt=round(float(alt(a, x)[0]), 1))
if __name__ == '__main__':
    O = {}
    for n in (1643524, 1647156, 1648722, 1652000, 1653387, 1655130, 1655484, 1655662, 1668478): O[n] = dict(solar(n), gokarna=solar(n, GOK))
    for n in (1652694, 1653403, 1654614, 1655293, 1655647): O[n] = lunar(n)
    # planets: the days are counted to the end of the night, so an evening meeting stands under the day that begins with the next sunrise; two days are read otherwise than they are printed (1,652,783 for 1,657,783; 1,673,851 for 1,678,851, so Michio Yano 2019), and at 1,657,771 it is Mars that stands with the Moon
    for a, b, n, f in (('sun', 'mercury', 1638204, .24), ('moon', 'jupiter', 1652783, .22), ('moon', 'saturn', 1653168, .24), ('mercury', 'venus', 1654143, .26), ('moon', 'mars', 1655380, .22), ('mars', 'saturn', 1657023, -.2), ('moon', 'mars', 1657771, .2), ('moon', 'saturn', 1657771.0, .2),
                       ('venus', 'jupiter', 1667324, -.2), ('mars', 'saturn', 1677546, -.2), ('venus', 'saturn', 1673851, .2), ('moon', 'jupiter', 1680002, -.2)): O[n if (a, b) != ('moon', 'saturn') or n < 1657000 else 16577710] = dict(pair=[a, b], **pair(a, b, int(n), f))
    for n, r in sorted(O.items()): r['date'], r['weekday'] = jul(n if n < 9999999 else n // 10), WD[(n if n < 9999999 else n // 10) % 7]; print(n, r['weekday'], r['date'], {k: v for k, v in r.items() if k not in ('date', 'weekday')})
    json.dump(O, open(pathlib.Path(__file__).with_name('sky.json'), 'w'), indent=1)
