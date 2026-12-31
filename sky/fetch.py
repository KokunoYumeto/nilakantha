# -*- coding: utf-8 -*-
"""Positions for the 25 observations in Nilakantha's commentary on verse 48 of the Sphere, from JPL Horizons (DE441), one request at a time, kept in jpl/.
  python -I -B -X utf8 fetch.py
Kali day n begins at local midnight of the Nila (75.97 E): JD(UT) = 588465.5 + n + h/24 - 75.97/360.  Claude Opus 5.6 at effort max, 31 December 2026"""
import json, pathlib, time, urllib.parse, urllib.request, sys
H = pathlib.Path(__file__).parent; OUT = H / 'jpl'
NILA, GOK = '75.97,10.85,0', '74.32,14.54,0'
BODY = dict(sun='10', moon='301', mercury='199', venus='299', mars='4', jupiter='5', saturn='6')
def jd(n, h): return 588465.5 + n + h / 24 - 75.97 / 360
def ask(name, body, site, a, b, step):
    f = OUT / (name + '.txt')
    if f.exists() and '$$EOE' in f.read_text(encoding='utf-8'): return 'kept'
    q = dict(format='text', COMMAND="'%s'" % BODY[body], OBJ_DATA="'NO'", MAKE_EPHEM="'YES'", EPHEM_TYPE="'OBSERVER'", START_TIME="'JD %.8f'" % a, STOP_TIME="'JD %.8f'" % b, STEP_SIZE="'%s'" % step,
             QUANTITIES="'2,4,13,20,31'", ANG_FORMAT="'DEG'", CSV_FORMAT="'YES'", CAL_FORMAT="'JD'", EXTRA_PREC="'YES'", APPARENT="'AIRLESS'", TIME_TYPE="'UT'")
    q.update(dict(CENTER="'500@399'") if site is None else dict(CENTER="'coord@399'", COORD_TYPE="'GEODETIC'", SITE_COORD="'%s'" % site))
    u = 'https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q)
    for k in range(4):
        try:
            t = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'python-client/1.0'}), timeout=60).read().decode('utf-8', 'replace')
            if '$$EOE' in t: f.write_text(t, encoding='utf-8'); return 'ok'
            print(name, 'no table:', t[-400:]); return 'none'
        except Exception as e: print(name, 'retry', e); time.sleep(3 * (k + 1))
    return 'failed'
SOL = (1643524, 1647156, 1648722, 1652000, 1653387, 1655130, 1655484, 1655662, 1668478)
LUN = {1652694: 1652693, 1653403: 1653402, 1654614: 1654613, 1655293: 1655292, 1655647: 1655646}      # Kali day of the text: civil day whose evening begins the night
PAIRS = (('sun', 'mercury', 1638204, 3, 9), ('moon', 'jupiter', 1652783, 1, 8), ('moon', 'saturn', 1653168, 1, 9), ('mercury', 'venus', 1654143, 3, 9), ('moon', 'mars', 1655380, -3, 8), ('mars', 'saturn', 1657023, -7, 1),
         ('moon', 'mars', 1657771, 0, 8), ('moon', 'saturn', 1657771, 0, 8), ('venus', 'jupiter', 1667324, -7, 1), ('venus', 'saturn', 1673851, 0, 8), ('mars', 'saturn', 1677546, -7, 1), ('moon', 'jupiter', 1680002, -7, 1),
         ('moon', 'jupiter', 1657783, 0, 8), ('venus', 'saturn', 1678851, 0, 8))      # the last two: the days as they are printed
if __name__ == '__main__':
    t0 = time.time(); c = {}
    J = [('s%d_%s_%s' % (n, b, 'nila' if s == NILA else 'gok'), b, s, jd(n, 5.5), jd(n, 19), '1 m') for n in SOL for s in (NILA, GOK) for b in ('sun', 'moon')]
    J += [('l%d_%s_%s' % (n, b, 'geo' if s is None else 'nila'), b, s, jd(m, 17), jd(m, 31.5), '2 m') for n, m in LUN.items() for b, s in (('sun', None), ('moon', None), ('moon', NILA), ('sun', NILA))]
    J += [('p%d_%s%s_%s' % (n, a, b, x), x, NILA, jd(n, h0), jd(n, h1), '5 m') for a, b, n, h0, h1 in PAIRS for x in dict.fromkeys((a, b, 'sun'))]
    print(len(J), 'requests')
    for j in J:
        r = ask(*j); c[r] = c.get(r, 0) + 1
    print(c, round(time.time() - t0), 's')
