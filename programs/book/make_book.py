# -*- coding: utf-8 -*-
"""Nilakantha's commentary on the Aryabhatiya: the book in two columns (Sanskrit and English) and the English by itself.
  python -B -X utf8 make_book.py [--tex] [--passes=N] [en|both] [--from=NAME]      reads tr/NAME.json (rows [passage, first, last, kind, English]), tr/units.json; writes src/*.tex, sets in build/
Claude Opus 5.6 at effort max, 28 December 2026"""
import json, re, sys, shutil, subprocess, time, importlib.util as iu; from pathlib import Path
H = Path(__file__).resolve().parent; SRC = H / 'src'; BUILD = H / 'build'; TR = H.parent / 'tr'
s_ = iu.spec_from_file_location('rcommon', 'common.py'); rc = iu.module_from_spec(s_); s_.loader.exec_module(rc); pdf = rc.pdfstr
for c_, f_ in zip('ṚḶṂḤṆṢḌṬ', 'RLMHNSDT'): rc.C.setdefault(c_, r'\DotB{%s}' % f_)
rc.C.setdefault('Ṅ', r'\.N')
sys.path.insert(0, str(H)); import titles, deva_tex, readings, back
U = {u['id']: u for u in json.load(open(TR / ('units_final.json' if (TR / 'units_final.json').exists() else 'units.json'), encoding='utf-8'))}; DN = str.maketrans('0123456789', '०१२३४५६७८९'); CH = dict(G='ganita', K='kalakriya', L='gola')
def esc(s): return s.replace('&', r'\&').replace('%', r'\%').replace('#', r'\#').replace('_', r'\_')
def en(s):
    s = esc(s); s = re.sub(r'\d{1,3}(?:,\d{3}){3,}', lambda m: m[0].replace(',', r',\allowbreak{}'), s); s = re.sub(r'(?<![\d/,.])(\d{1,3})/(\d{1,3})(?![\d/,]\d|\d)', r'\\Fr{\1}{\2}', s); s = re.sub(r'(?<=\d) (?=\\Fr)', r'\\,', s); s = re.sub(r'\*([^*]+)\*', r'\\emph{\1}', s); return re.sub(r'(?<=\d),(?=\d{3})', '{,}', s) if False else s
def sa(t):
    t = readings.plain(t)      # the readings of the editors; every place stands in the list of the readings
    t = re.sub(r' +(?=[’”])', '', re.sub(r'(?<=[‘“]) +', '', t))
    t = esc(t); t = re.sub(r'\s*॥\s*([०-९0-9]+)\s*॥', lambda m: r'\DDn\,%s\DDn{}' % m[1].translate(DN), t); t = re.sub(r'\s*।', r'\\Dn{}', t); t = re.sub(r'\s*॥', r'\\DDn{}', t); return t.replace(' —', '~—').strip()
def pieces(x):      # a formula of several parts is set as several formulas, so that the line can break between them
    P = ['']; d = i = 0
    while i < len(x):
        m = re.match(r'\\q?quad\b\s*', x[i:]) if d == 0 else None
        if m: P.append(''); i += m.end(); continue
        d += (x[i] in '{') - (x[i] in '}') if not (i and x[i - 1] == '\\') else 0; P[-1] += x[i]; i += 1
    P = [p.strip() for p in P if p.strip()]; return ' '.join('$%s$%s' % (re.sub(r'[,;]$', '', p), p[-1] if p[-1] in ',;' else '') for p in P)
def note(t):      # a note: \( \) formulas, {{G12.250}} a place in the print, the rest as in en()
    K = []
    def keep(x): K.append(x); return chr(0xF200 + len(K) - 1)
    t = re.sub(r'\\\((.+?)\\\)', lambda m: keep(pieces(m[1])), t); t = re.sub(r'@(\w+)\{([^}]*)\}', lambda m: keep(r'\Go{%s}{%s}' % (m[1], m[2])), t); t = re.sub(r'\{\{(\w\d\d\.\d+)\}\}', lambda m: keep(back.place(m[1])), t); t = re.sub('[\u0900-\u097F]+(?:[ ,]+[\u0900-\u097F]+)*', lambda m: keep(r'\SA{%s}' % sa(m[0])), t); return re.sub('[\uF200-\uF2FF]', lambda m: K[ord(m[0]) - 0xF200], en(t))
def with_notes(e, L):      # the English with marks for its notes, then the notes
    M = []
    for w, t in L:
        i = e.find(w) if w else -1
        if w and w[0].isdigit():
            g = re.search(r'(?<![\d,.])' + re.escape(w) + r'(?![\d,.]*\d)', e); i = g.start() if g else -1
        M.append((i + len(w) if i >= 0 else len(e), note(t)))
    M.sort(key=lambda x: x[0]); out = ''; a = 0
    for k, (j, t) in enumerate(M):
        while 0 < j < len(e) and e[j].isalpha() and e[j - 1].isalpha(): j += 1      # not inside a word
        while j < len(e) and e[j] in '.,;:”’)*?!' and (j == len(e) - 1 or e[j] in '.,;”’*?!'): j += 1
        j = max(j, a); out += e[a:j] + chr(0xE200 + k); a = j
    return out + e[a:], [t for j, t in M]
def printed(p): n = int(p[1:]); return n - (0 if p[0] != 'G' or n <= 55 else 2 if n <= 87 else 4)
NOTES = {}
def body(rows):
    out = []; chap = []; seen = set(); page = [None]; cur = HD = None
    for p, a, b, k, e in rows:
        if p is None: HD = e; continue
        u = U[p]
        if HD and p == cur: out.append(r'\HeadD{%s}' % en(HD))      # a heading of ours before a new verse says the same as the title of the verse
        HD = None
        if p != cur:
            cur = p
            if p[0] not in seen:
                seen.add(p[0]); t = titles.CHAPTERS[p[0]]; key = CH[p[0]]; out.append(r'\HeadB{%s}{%s}{%s}{%s}{%s}{%s}' % (key, pdf(t[0]), en(t[0]), en(t[1]), t[2], t[3])); chap.append((key, en(t[0]), t[2]))
            v = u['verses']; te, ts = titles.T[p]; vs = '%d' % v[0] if len(v) == 1 else '%d–%d' % (v[0], v[-1]) if v else ''; key = 'p' + p
            out.append(r'\HeadC{%s}{%s}{%s}{%s}{%s}{%s}' % (key, pdf((vs + '. ' if vs else '') + te), ('Verse ' if len(v) == 1 else 'Verses ') + vs if v else '', en(te), ('आर्या ' if len(v) == 1 else 'आर्याः ') + vs.translate(DN) if v else '', ts)); by = 'G18' <= p <= 'G26'; chap.append((key, en(titles.CHAPTERS[p[0]][0]) + (', ' + ('verse ' if len(v) == 1 else 'verses ') + vs if v else '') + (' (Nārāyaṇa)' if by else ''), titles.CHAPTERS[p[0]][2] + (' ' + vs.translate(DN) if v else '') + (' (नारायणः)' if by else '')))
        X = [x for x in u['items'] if a <= x['n'] <= b]; s = ''; me = ''; e, T = with_notes(e, [q for n in range(a, b + 1) for q in NOTES.get('%s.%d' % (p, n), [])]); e = en(e)
        if k == 'v' and back.source(p, a, b): e += r' \Src{%s}' % en(back.source(p, a, b))
        if k == 'a' and T: e = re.sub('[\uE200-\uE2FF]', '', e) + r'\footnotemark{}'; LATER = r'\footnotetext{%s}' % r'\par '.join(T)
        else: e = re.sub('(?<=[\uE200-\uE2FF])(?=[\uE200-\uE2FF])', r'\\NoteSep{}', e); e = re.sub('[\uE200-\uE2FF]', lambda m: r'\Note{%s}' % T[ord(m[0]) - 0xE200], e); LATER = ''
        for x in X:
            if x['page'] != page[0]: page[0] = x['page']; n = printed(x['page']); s += r'\PrSa{%s}{%d}' % (x['page'], n); me = me or r'\PrEn{%s}{%d}' % (x['page'], n)
            s += sa(x['t'].replace('\n', '\uE000')).replace('\uE000', r'\\ ' if x['k'] in 'av' else ' ') + ' '
        s = s.strip(); lab = '%d' % a if a == b else '%d–%d' % (a, b)
        out.append((r'\VerseA{%s%s}{%s}' if k == 'a' else r'\VerseQ{%s%s}{%s}' if k == 'v' else r'\Row{%s%s}{%s}') % (me, e, s) if not LATER else (r'\VerseN{%s%s}{%s}{%s}' % (me, e, s, LATER)))
    return out, chap
def write(name):
    if name == 'final' and (TR / 'notes.json').exists(): NOTES.update(json.load(open(TR / 'notes.json', encoding='utf-8')))
    rows = json.load(open(TR / (name + '.json'), encoding='utf-8')); T, chap = body(rows)
    at = [i for i, x in enumerate(T) if x.startswith('\\HeadB{')] + [len(T)]; assert at[0] == 0 and len(at) == 4
    for k in range(3): (SRC / ('body-%d.tex' % (k + 1))).write_text('\n'.join(T[at[k]:at[k + 1]]) + '\n', encoding='utf-8', newline='\n')
    (SRC / 'body.tex').write_text('% the text, one file for each chapter\n\\input{body-1}\n\\input{body-2}\n\\input{body-3}\n', encoding='utf-8', newline='\n')
    back.build(SRC, chap, sys.modules[__name__]); (SRC / 'chapters.tex').write_text('\n'.join(r'\AddChapter{%s}{%s}{%s}' % c for c in chap) + '\n', encoding='utf-8', newline='\n')
    files = [SRC / 'body-1.tex', SRC / 'body-2.tex', SRC / 'body-3.tex', SRC / 'chapters.tex', SRC / 'style.tex'] + [SRC / f for f in ('front.tex', 'backmatter.tex') if (SRC / f).exists()]; txt = ''.join(f.read_text(encoding='utf-8') for f in files)
    have = set(re.findall('[^\x00-\x7f\u0900-\u097f]', txt)); C = [c for c in rc.C if c in have]; print('letters without a form:', ''.join(sorted(have - set(rc.C) - set('“”‘’–—…āēīōūñÑáéíóúàèìòùäëïöüçâêîôûĀĪŪṭḍ°·§×½¼¾')))); (SRC / 'chars.tex').write_text('\n'.join(r'\newunicodechar{%s}{\Uni{%04X}{%s}}' % (c, ord(c), rc.C[c]) for c in C) + '\n', encoding='utf-8', newline='\n')
    deva_tex.emit(files, SRC / 'sa-glyphs.tex')
def run(which, n):
    BUILD.mkdir(exist_ok=True)
    for f in SRC.iterdir():
        if f.suffix in ('.tex', '.sty') and not f.name.startswith('_'): shutil.copyfile(f, BUILD / f.name)
    for i in range(n):
        t = time.time(); subprocess.run(['pdflatex', '-interaction=nonstopmode', which + '.tex'], cwd=BUILD, capture_output=True, creationflags=0x4000); log = (BUILD / (which + '.log')).read_text(encoding='utf-8', errors='replace'); over = [float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt', log)]
        print(which, 'pass', i + 1, re.findall(r'Output written on.*?\((\d+) pages?', log.replace('\n', '')), '%.0f s' % (time.time() - t), 'errors', len(re.findall(r'^!', log, re.M)), 'overfull', len(over), 'widest', max(over, default=0))
    for m in list(re.finditer(r'^!.*(?:\n.*){0,7}', log, re.M))[:5]: print(m.group(0)[:500], '\n--')
if __name__ == '__main__':
    a = sys.argv[1:]; write(next((x.split('=')[1] for x in a if x.startswith('--from=')), 'final')); n = int(next((x.split('=')[1] for x in a if x.startswith('--passes=')), 2))
    if '--tex' not in a:
        for w in (['nila-sa-en'] if 'both' in a else ['nila-en'] if 'en' in a else ['nila-sa-en', 'nila-en']): run(w, n)
