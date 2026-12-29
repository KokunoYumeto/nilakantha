# -*- coding: utf-8 -*-
"""Front and back pages of Nilakantha's commentary. Read by make_book.py, which calls build(). The words of these pages stand in words.py.      Claude Opus 5.6 at effort max, 28 December 2026"""
import collections, json, re, sys, importlib.util as iu; from pathlib import Path
H = Path(__file__).resolve().parent; TR = H.parent / 'tr'; sys.path[:0] = [str(H), str(TR), str(H.parent.parent / 'tools'), str(H.parent / 'glossary')]
import iast, older, readings, titles, printed as GL, words as W
U = {u['id']: u for u in json.load(open(TR / ('units_final.json' if (TR / 'units_final.json').exists() else 'units.json'), encoding='utf-8'))}; VOL = dict(G='I', K='II', L='III'); DN = str.maketrans('0123456789', '०१२३४५६७८९')
def lat(s):
    if 'ळ' in s and 'ङ' not in s: return iast.lat(s.replace('ळ', 'ङ')).replace('ṅ', 'ḷ')
    return ''.join('ḷa' if x == 'ळ' else iast.lat(x) for x in re.split('(ळ(?![ािीुूृेैोौ्]))', s)) if 'ळ' in s else iast.lat(s)
def printed(p): n = int(p[1:]); return n - (0 if p[0] != 'G' or n <= 55 else 2 if n <= 87 else 4)
def item(place): p, n = place.split('.'); return U[p]['items'][int(n) - 1]
def breaks(t): return re.sub('[^ ;,]{13,}', lambda m: re.sub('([aāiīuūṛeo])(?=[kgcjṭḍtdpbmnṇñṅyrlvśṣsh]h?[aāiīuūṛeo])', r'\1\\-', m[0]), t)      # places where a long word may be divided
def place(k): x = item(k); return r'\ToPr{%s}{%s\,%d}' % (x['page'], VOL[k[0]], printed(x['page']))
def runs(q):      # 3.56, 3.57, 3.58 -> 3.56–58
    out = []
    for x in q:
        a, n = x.rsplit('.', 1) if '.' in x else ('', x); n = int(n)
        if out and out[-1][0] == a and n in (out[-1][2], out[-1][2] + 1): out[-1][2] = n
        else: out.append([a, n, n])
    return ', '.join(((a + '.') if a and (i == 0 or out[i - 1][0] != a) else '') + (str(n) if n == k else '%d–%d' % (n, k)) for i, (a, n, k) in enumerate(out))
NAMES = {k: (n, num) for g, L in W.BOOKS for keys, n, what, num in L for k in keys.split('|')}
def clean(pl):
    q = pl.split(',') if isinstance(pl, str) else pl; return [re.sub(r'(?<=[.])0+(?=\d)', '', re.sub(r'^(?:AB_|Lil_|ViP_|Manu_|BVaky_|bhp_|bndp_)', '', z)).replace(',', '.') for z in q if z]
def source(p, a, b, B=[]):      # what stands behind a quoted verse: the book and the number, where they are known and he has not said them himself
    if not B: B += json.load(open(TR / 'books.json', encoding='utf-8'))
    for q, c, d, w, pl, how in B:
        if q != p or d < a or c > b or not w or w == 'N': continue
        n, num = NAMES[w]; X = clean(pl) if num and pl else []
        if d > b: return ''      # it stands behind the last verse of the group
        if how in ('named', 'own') and not X: return ''
        return n + (' ' + runs(X) if X else '')
    return ''
OPENING = {}
def opening(k): return OPENING[k]      # the title and the first words of the notes and of the formulas (make_book.py writes the two lists)
def build(SRC, chap, m, both=True):
    en0, sa = m.en, m.sa
    def en(s):      # !..! Sanskrit words, ~address|text~ a link outside, @key{text} a link inside, {{G12.250}} a place: chapter and page of the print
        K = []
        def keep(t): K.append(t); return '\uF000%s\uF001' % chr(0xF100 + len(K) - 1)
        s = re.sub(r'!([^!\s][^!]*)!', lambda x: keep(r'\SA{%s}' % sa(x[1])), s); s = re.sub(r'~([^|~]+)\|([^~]+)~', lambda x: keep(r'\href{%s}{%s}' % (x[1].replace('_', r'\_').replace('%', r'\%'), x[2])), s); s = re.sub(r'@(\w+)\{([^}]*)\}', lambda x: keep(r'\Go{%s}{%s}' % (x[1], x[2])), s); s = re.sub(r'\{\{(\w\d\d\.\d+)\}\}', lambda x: keep(to(x[1])), s)
        return re.sub('\uF000(.)\uF001', lambda x: K[ord(x[1]) - 0xF100], en0(s))
    to = place
    F, P = [], []; WITH = ('sanskrit', 'readings'); ORDER = ['notes', 'formulas'] + [y for x in W.LAST for y in (['sanskrit', x] if x == 'readings' else [x])]; only = (lambda k, x: r'\ifWithSa ' + x + r'\fi' if k in WITH else x)      # both PDFs read the same files; the Sanskrit and the list of the readings belong to one of them
    # ---- cover
    F.append(r'''\WideText\thispagestyle{empty}\AtKey{cover}\bookmark[dest=cover,level=0]{%s}
\ENhead{\Series{\ifWithSa SANSKRIT AND ENGLISH\else READING EDITION IN ENGLISH\fi}}\vskip 9mm\SAhead{\fontsize{27}{40}\selectfont\color{Ink}%s}\SAhead{\fontsize{13.4}{21}\selectfont\color{Ink}%s}\vskip 5mm\ENhead{\fontsize{23}{28}\selectfont\color{Ink}%s}\vskip 4pt\ENhead{\fontsize{13}{17}\selectfont\color{Ink}%s}\vskip 5mm\Rule\vskip 6mm''' % (W.COVER['outline'], sa(W.COVER['title_sa']), sa(W.COVER['author_sa']), en(W.COVER['title']), en(W.COVER['author'])))
    F.append(r'\noindent\hbox to\textwidth{\vtop{\vskip 0pt\hsize=84mm\ENset\fontsize{11}{15.4}\selectfont\raggedright %s\par}\hfil\vtop{\vskip 0pt\hbox{\scalebox{.96}{\input{coverfig}}}}}\vskip 7mm' % en(W.COVER['text']))
    PARTS = [('about', *W.HEAD['about']), ('contents', *W.HEAD['contents']), ('ganita', 'Mathematics', 'गणितपादः'), ('kalakriya', 'The Reckoning of Time', 'कालक्रियापादः'), ('gola', 'The Sphere', 'गोलपादः')] + [(k, *W.HEAD[k]) for k in ORDER if both or k not in WITH]
    F.append(r'\begin{multicols}{2}\raggedcolumns\textwidth\linewidth'); F += [only(k, r'\CRow{%s}{0}{%s}{%s}{0}' % (k, en(e), sa(a))) for k, e, a in PARTS]; F.append(r'\end{multicols}'); F.append(r'\vfill\Rule\vskip 6pt{\ENset\sffamily\fontsize{8.8}{11.8}\selectfont\color{Ink}\noindent\textbf{Earlier translations into English.} %s\par\vskip 5pt\noindent\textbf{Generated under the coordination of Floris Alderliefste.} %s\par}\clearpage' % (en(W.COVER['earlier']), en(W.COVER['work'])))
    title = lambda k, over, over_sa: r'\Ptitle{%s}{%s}{%s}{%s}{%s}{%s}' % (k, W.HEAD[k][0], over, W.HEAD[k][0], sa(over_sa), sa(W.HEAD[k][1]))
    OPENING.update({k: title(k, 'AFTER THE TEXT', 'परिशिष्टम्') + '\n' + r'\Full{%s}' % en(t) for k, t in (('notes', W.NOTES_INTRO), ('formulas', W.FORMULAS_INTRO))})
    # ---- about, contents
    F.append(title('about', 'BEFORE THE TEXT', 'उपक्रमः') + r'%s' % '\n'.join(r'\Full{%s%s}' % (r'\textbf{%s} ' % en(h) if h else '', en(t)) for h, t in W.ABOUT))
    F.append(title('contents', 'BEFORE THE TEXT', 'उपक्रमः'))
    for p, u in U.items():
        if p[0] != (F[-1] if isinstance(F[-1], str) and len(F[-1]) == 1 else None) and p[1:] == '01': t = titles.CHAPTERS[p[0]]; F.append(r'\CRow{%s}{0}{\textcolor{Ink}{\textbf{%s}}}{\textcolor{Ink}{%s}}{5}' % (m.CH[p[0]], en(t[0]), sa(t[2])))
        v = u['verses']; vs = '%d' % v[0] if len(v) == 1 else '%d–%d' % (v[0], v[-1]) if v else ''; te, ts = titles.T[p]; F.append(r'\CRow{p%s}{5}{%s%s}{%s%s}{0}' % (p, vs + '. ' if vs else '', en(te), sa(vs.translate(DN)) + '. ' if vs else '', sa(ts)))
    F += [only(k, r'\CRow{%s}{0}{%s}{%s}{%d}' % (k, en(W.HEAD[k][0]), sa(W.HEAD[k][1]), 5 if i == 0 else 0)) for i, k in enumerate(k for k in ORDER if both or k not in WITH)]
    F.append(r'\clearpage\restoregeometry')
    (SRC / 'sanskrit.tex').write_text(title('sanskrit', 'THE ORIGINAL', 'मूलम्') + '\n' + r'\Full{%s}\Santrue\input{body-1}\input{body-2}\input{body-3}\Sanfalse' % en(W.SANSKRIT_INTRO) + '\n', encoding='utf-8', newline='\n')
    N = iter(range(1, 20)); app = lambda k: (lambda n: title(k, 'APPENDIX\\quad /\\quad ' + (r'\ifWithSa %d\else %d\fi' % (n, n - 1) if k in W.LAST[W.LAST.index('readings') + 1:] else str(n)), 'परिशिष्टम् %s' % str(n).translate(DN)))(next(N))
    # ---- glossary
    P.append(r'\WideText'); P.append(app('words') + '\n'.join(r'\Full{%s}' % en(x) for x in W.WORDS_INTRO)); rows = nw = 0; last = None
    for x in GL.words():      # the words of his world, with what the old authors say
        if x['sect'] != last: last = x['sect']; P.append(r'\GGroup{%s}' % en(GL.SECT[last]))
        P.append(r'\Wd{%s}{%s}{%s}{%s}' % (sa(x['deva']), breaks(en0(x['lat'].replace(', the four-faced one', ''))), en(x['en']), en(x['what'])))
        for w in x['W']: nw += 1; P.append(r'\Quo{%s}{}{%s}{%s}' % (sa(GL.deva(w[3])), en(GL.said(w[4], x)), en('(%s)' % GL.source(w))))
        for k in 'DS':
            for d in x[k]: P.append(r'\Wnote{%s}' % en(GL.ital(GL.curl(d), x)))
    P.append(r'\GPart{The technical words}\Full{%s}' % en(W.TECH_INTRO))
    for g, R in GL.tech():
        P.append(r'\GGroup{%s}' % en(g))
        for s, e, r in R: rows += 1; P.append(r'\GRow{%s}{%s}{%s}{%s}' % (sa(s), breaks(en0(lat(s))), en(re.sub(r'(?<=[.?!]);', '', e)), en(re.sub('([\u0900-\u097F]+(?:[ ,]+[\u0900-\u097F]+)*)', r'!\1!', W.REMARK.get(s, r)))))
    P.append(r'\GGroup{%s}\Full{%s}' % (en('What the old books say about some of these words'), en(W.QUOTES_INTRO))); miss = []
    for w, L in GL.quotes():
        P.append(r'\par\addvspace{5pt}\needspace{4\baselineskip}\noindent{\SAset\color{Ink}%s}\enspace{\ENset\emph{%s}}\par\nobreak\vskip 2pt' % (sa(w), en0(lat(w))))
        for i, (q, src) in enumerate(L):
            k = re.search(r'\w\d\d\.\d+$', src); e, s = W.QUOTES_EN.get(k[0] if k else (w.split(';')[0], i), ('', '')); miss += [] if e else [k[0] if k else (w.split(';')[0], i)]; P.append(r'\Quo{%s}{(%s)}{%s}{%s}' % (sa(q.rstrip(' ।')), sa(re.sub(r', \w\d\d\.\d+$', '', src).translate(DN)), en(e), en('(Nīlakaṇṭha, {{%s}}%s)' % (k[0], ', ' + s if s else '') if k else '(%s)' % s)))
    print('words of his world', len(GL.words()), 'with', nw, 'quotations')
    print('glossary', rows, 'rows; quotations without English:', miss)
    # ---- the books he quotes
    B = json.load(open(TR / 'books.json', encoding='utf-8')); D = collections.OrderedDict()
    for p, a, b, w, pl, how in B: D.setdefault(w, []).append((p, a, b, pl))
    P.append(app('books') + r'\Full{%s}' % en(W.BOOKS_INTRO)); used = set()
    for grp, L in W.BOOKS:
        P.append(r'\GGroup{%s}' % en(grp))
        for keys, name, what, num in L:
            out = []; last = None; n = 0; Z = []
            for k in keys.split('|'): used.add(k); Z += D.get(k, [])
            if 1:
                for p, a, b, pl in sorted(Z, key=lambda z: ('GKL'.index(z[0][0]), item('%s.%d' % (z[0], z[1]))['page'], z[0], z[1])):
                    n += b - a + 1; x = item('%s.%d' % (p, a)); y = item('%s.%d' % (p, b)); key = (p[0], printed(x['page'])); t = r'\ToPr{%s}{%s%d%s}' % (x['page'], VOL[p[0]] + r'\,' if not last or last[0] != p[0] else '', key[1], '–%d' % printed(y['page']) if y['page'] != x['page'] else '')
                    if num and pl:
                        q = clean(pl)
                        if q: t += '~(%s)' % runs(q)
                    elif key == last: continue
                    out.append(t); last = key
            assert n, keys; P.append(r'\Bk{%s}{%s}{%s: %s.}' % (en(name), en(what), '1 verse' if n == 1 else '%d verses' % n, ', '.join(out)))
    left = {k: sum(b - a + 1 for p, a, b, pl in v) for k, v in D.items() if k not in used}; print('quoted books without a line:', left)
    # ---- Madhava's Sines
    M = json.load(open(TR / 'madhava.json', encoding='utf-8')); P.append(app('sines') + r'\Full{%s}\begin{center}\renewcommand{\arraystretch}{1.12}\setlength{\tabcolsep}{5pt}\ENset\fontsize{9.4}{12.4}\selectfont\scalebox{1}{\begin{tabular}{@{}rrllrrrr@{}}\toprule & arc & & & minutes & seconds & thirds & difference\\\midrule' % en(W.SINES_INTRO))
    for n, w, l, a, b, c, ex, d in M: k = n * 225; P.append(r'%d & $%d^\circ%s$ & \SA{%s} & \emph{%s} & %d & %d & %d & $%s$\\' % (n, k // 60, "%d'" % (k % 60) if k % 60 else '', sa(w), en0(lat(w)), a, b, c, ('%+.2f' % float(d))))
    P.append(r'\bottomrule\end{tabular}}\end{center}')
    # ---- the eclipses and the planets, calculated again
    R = [l.split('\t') for l in (TR / 'observations.tsv').read_text(encoding='utf-8').split('\n') if l.strip() and l[0] != '#']; P.append(app('sky') + '\n'.join(r'\Full{%s}' % en(x) for x in W.SKY_INTRO))
    P.append(r'{\ENset\fontsize{9}{11.8}\selectfont\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.12}\begin{longtable}{@{}>{\raggedright\arraybackslash}p{.105\linewidth}>{\raggedright\arraybackslash}p{.185\linewidth}>{\raggedright\arraybackslash}p{.32\linewidth}>{\raggedright\arraybackslash}p{.325\linewidth}@{}}\toprule Kali day & date & what the text says & what the calculation says\\\midrule\endhead\bottomrule\endfoot')
    P += [r'\Go{pL47}{%s}\newline %s & %s & %s & %s\\' % (n, to(k), en(d), en(a), en(b)) for k, n, d, a, b in R]; P.append(r'\end{longtable}}')
    # ---- older translations
    V = {k: e for k, e in json.load(open(TR / 'verses.json', encoding='utf-8'))}; ours = lambda n: ' '.join(V[k] for k in sorted((k for k in V if k.startswith(W.OURS.get(n, 'G%02d' % n) + '.')), key=lambda k: int(k.split('.')[1])))
    P.append(app('older') + '\n'.join(r'\Full{%s}' % en(x) for x in W.OLDER_INTRO))
    for x in W.OLDER:
        if isinstance(x, str): P.append(r'\Full{%s}' % en(x)); continue
        n, who = x; pg, t = (older.KAYE if who == 'K' else older.RODET)[n]; P.append(r'\Old{%d}{%s}{(%s)}{%s}' % (n, en(re.sub(r'« ?| ?»', lambda z: '“' if '«' in z[0] else '”', t)), en('Kaye 1908, p. %d' % pg if who == 'K' else 'Rodet 1879, p. %d' % pg), en(ours(n))))
    # ---- readings
    if both:
        P.append(r'\ifWithSa\input{sanskrit}' + '\n' + app('readings') + '\n'.join(r'\Full{%s}' % en(x) for x in W.READINGS_INTRO)); R = readings.rows(list(U.values())); R = [r for r in R if r[3] != 'reference']
        for c in 'GKL':
            out = []; last = None
            for p, n, page, k, new, old in R:
                if p[0] != c: continue
                out.append((r'\RdP{\Go{sa%s}{\SN{%d}}}' % (page, printed(page)) if page != last else '') + r'\Rd{%s}{%s}' % (sa(new) or '--', {'doubted': '(?)'}.get(k) or (sa(old) or '--') + (r'\Ours{}' if k == 'ours' else ''))); last = page
            P.append(r'\GGroup{%s}\RdList{%s}' % (en(titles.CHAPTERS[c][0]), ('\\RdSep{}\n').join(out)))
        P.append(r'\fi')
    # ---- how it was made, credits
    fact = json.load(open(H.parent / 'facts.json', encoding='utf-8')); made = [x.replace('@@PLANTED@@', str(fact['planted'] or '@@PLANTED@@')).replace('@@FOUND@@', str(fact['found'] or '@@FOUND@@')).replace('@@NAMED@@', str(fact['named'])).replace('@@SLIPS@@', str(fact['slips'])) for x in W.MADE]      # facts.json: what is known only at the end
    P.append(app('english') + '\n'.join(r'\Full{%s}' % en(x) for x in made)); I = (TR / 'instructions.txt').read_text(encoding='utf-8').split('\n'); one, two = [x for x in I if x.strip()][:2]; ex = next(x for x in I if x.startswith('The readers rely on every sentence')); ex = re.sub('([\u0900-\u097F]+(?:, [\u0900-\u097F]+)*)', r'!\1!', ex)
    P.append(r'\Sub{What the translator was asked}\Full{It was first told this:}\Said{%s}\Said{%s}\Full{And about exactness:}\Said{%s}\Full{%s}' % (en(one), en(two), en(ex), en(W.ASKED_END)))
    P.append(app('edition'))
    for h, X in W.TEXT: P.append(r'\Sub{%s}' % en(h)); P += [r'\Full{%s}' % en(x) for x in X]
    P.append(r'\Sub{Books and papers}\Full{%s:}' % W.REFS_1); P += [r'\Lit{%s}' % en(x) for x in W.REFS]; P.append(r'\Full{%s:}' % W.REFS_2); P += [r'\Lit{%s}' % en(x) for x in W.MORE]
    for h, x in W.CREDITS: P.append(r'\Sub{%s}\Full{%s}' % (en(h), en(x)))
    chap += [(k, en(W.HEAD[k][0]), W.HEAD[k][1]) for k in W.LAST if both or k != 'readings']; chap[:0] = [(k, en(W.HEAD[k][0]), W.HEAD[k][1]) for k in ('about', 'contents')]
    f, g = SRC / 'front.tex', SRC / 'backmatter.tex'; f.write_text('\n'.join(F) + '\n', encoding='utf-8', newline='\n'); g.write_text('\n'.join(P) + '\n', encoding='utf-8', newline='\n'); return [f, g]
