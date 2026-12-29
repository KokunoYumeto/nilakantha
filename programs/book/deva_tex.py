# -*- coding: utf-8 -*-
"""The Devanagari of LaTeX files -> outlines of its syllables (sa-glyphs.tex), so that pdfLaTeX sets it; devasource.sty divides the words in the same way.
In Shobhika a word shaped whole and the same word shaped syllable by syllable have the same glyphs and the same width (tested on all 29,631 words of this book), so 2,227 syllables are enough for all of it.
Claude Opus 5.6 at effort max, 28 December 2026"""
import importlib.util as iu, io, re, zlib; from pathlib import Path
import uharfbuzz as hb; from fontTools.ttLib import TTFont; from fontTools import subset
ES = Path('editions_standard_20261221'); FONT = ES / 'alkhwarizmi/book/fonts/Shobhika-TrueType-outlines.ttf'
R = lambda *a: {chr(c) for x, y in a for c in range(x, y + 1)}
BASE = R((0x904, 0x939), (0x958, 0x961), (0x950, 0x950), (0x972, 0x97F)); HALT = {'\u094d'}; SINGLE = R((0x964, 0x96F)) | {'\u0970'}; MARK = R((0x900, 0x903), (0x93A, 0x93D), (0x93E, 0x94C), (0x94E, 0x94F), (0x951, 0x957), (0x962, 0x963))
def syllables(w):
    out = []; cur = ''; open_ = False
    for c in w:
        if c in SINGLE:
            if cur: out.append(cur); cur = ''
            out.append(c); open_ = False
        elif c in BASE and not open_:
            if cur: out.append(cur)
            cur = c
        else: cur += c; open_ = c in HALT
    return out + [cur] if cur else out
def emit(files, out):
    T = '\n'.join(re.sub(r'(?m)(?<!\\)%.*', '', Path(f).read_text(encoding='utf-8')) for f in files); W = set(re.findall('[\u0900-\u097F]+', T)); S = sorted({s for w in W for s in syllables(w)}); alien = {c for w in W for c in w} - BASE - HALT - SINGLE - MARK; assert not alien, alien
    f0 = hb.Font(hb.Face(hb.Blob.from_file_path(str(FONT)))); K = 1000 / f0.face.upem; shaped = {}; gids = set(); uni = {}; none = []
    def shape(w): b = hb.Buffer(); b.add_str(w); b.guess_segment_properties(); b.script = 'deva'; b.language = 'sa'; b.direction = 'ltr'; hb.shape(f0, b, {'kern': True, 'liga': True}); return list(zip(b.glyph_infos, b.glyph_positions))
    for w in S:
        x = 0; run = []; q = shape(w); cl = sorted({i.cluster for i, _ in q}) + [len(w)]; seen = set()
        for i, p in q:
            g = i.codepoint; run.append((g, x + p.x_offset, p.y_offset)); x += p.x_advance; gids.add(g); none += [w] * (g == 0)
            if i.cluster not in seen and g not in uni: uni[g] = w[i.cluster:cl[cl.index(i.cluster) + 1]]
            seen.add(i.cluster)
        shaped[w] = (x, run)
    bad = [w for w in W if (sum(p.x_advance for _, p in shape(w)), [i.codepoint for i, _ in shape(w)]) != (sum(shaped[s][0] for s in syllables(w)), [g for s in syllables(w) for g, _, _ in shaped[s][1]])]
    f = TTFont(str(FONT)); order = f.getGlyphOrder(); nm = lambda k: (f['name'].getDebugName(k) or '').replace('\n', ' '); ps, ver, copy, lic = nm(6), nm(5), nm(0), nm(13); os2, head = f['OS/2'], f['head']; adv = {g: f['hmtx'][order[g]][0] for g in gids}
    o = subset.Options(); o.layout_features = []; o.name_IDs = []; o.notdef_outline = True; o.hinting = False; o.glyph_names = True; o.drop_tables += ['GSUB', 'GPOS', 'GDEF']; sb = subset.Subsetter(o); sb.populate(glyphs={order[g] for g in gids}); sb.subset(f); new = {n: i for i, n in enumerate(f.getGlyphOrder())}
    b = io.BytesIO(); f.save(b); s = TTFont(io.BytesIO(b.getvalue()))
    for t in list(s.keys()):
        if t not in ('GlyphOrder', 'head', 'hhea', 'maxp', 'hmtx', 'loca', 'glyf', 'cvt ', 'fpgm', 'prep'): del s[t]
    b = io.BytesIO(); s.save(b); data = b.getvalue(); m = {g: new[order[g]] for g in gids}; q = lambda v: '%.0f' % (v * K)
    crc = zlib.crc32(''.join(S).encode()); fn = ''.join(chr(65 + (crc >> (5 * i)) % 26) for i in range(6)) + '+' + ps; it = sorted((m[g], u) for g, u in uni.items()); bl = []
    for i in range(0, len(it), 100): p = it[i:i + 100]; bl.append('%d beginbfchar\n' % len(p) + '\n'.join('<%04X> <%s>' % (c, u.encode('utf-16-be').hex().upper()) for c, u in p) + '\nendbfchar')
    tou = '/CIDInit /ProcSet findresource begin 12 dict begin begincmap /CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def /CMapName /Adobe-Identity-UCS def /CMapType 2 def 1 begincodespacerange <0000> <FFFF> endcodespacerange\n' + '\n'.join(bl) + '\nendcmap CMapName currentdict /CMap defineresource pop end end'
    L = ['%% The Devanagari syllables of this text, shaped with HarfBuzz, with the outlines of their letter forms.', '%% Outlines from %s, %s.' % (ps, ver), '%% %s' % copy, '%% Licence: %s' % lic, '%% %d syllables. On the page they are ordinary Unicode text.' % len(S),
         r'\GlyphSourceBegin{SA}{0}{%s}{%s %s %s %s}{%s}{%s}{%s}' % (fn, q(head.xMin), q(head.yMin), q(head.xMax), q(head.yMax), q(os2.sTypoAscender), q(os2.sTypoDescender), ' '.join('%d [%s]' % (m[g], q(adv[g])) for g in sorted(gids, key=lambda g: m[g])))]
    h = zlib.compress(data, 9).hex().upper(); L += [r'\GlyphSourceData{%s}' % h[i:i + 20000] for i in range(0, len(h), 20000)] + [r'\GlyphSourceMap{%s}' % tou, r'\GlyphSourceEndTrueType{%d}' % len(data)]
    for w in S:
        width, run = shaped[w]
        if all(y == 0 for _, _, y in run):
            a = '['; hx = ''; x = 0
            for g, gx, _ in run:
                if abs((gx - x) * K) >= 1: a += ('<%s>' % hx if hx else '') + q(x - gx) + ' '; hx = ''
                hx += '%04X' % m[g]; x = gx + adv[g]
            ops = a + '<%s>]TJ' % hx
        else: ops = ' '.join('1 0 0 1 %s %s Tm<%04X>Tj' % (q(gx), q(y), m[g]) for g, gx, y in run)
        L.append(r'\GA{%s}{%s}{%s}{%s}' % (''.join('%04X' % ord(c) for c in w), q(width), w.encode('utf-16-be').hex().upper(), ops))
    C = sorted({c for w in W for c in w}); L.append(''.join(r'\Dv%s{%04X}' % ('B' if c in BASE else 'H' if c in HALT else 'S' if c in SINGLE else 'M', ord(c)) for c in C)); L.append(r'\endinput')
    Path(out).write_bytes(('\n'.join(L) + '\n').encode('utf-8')); s = iu.spec_from_file_location('ofl_header', ES / 'licences/ofl_header.py'); k = iu.module_from_spec(s); s.loader.exec_module(k); k.put(Path(out))
    print('Devanagari: words', len(W), 'syllables', len(S), 'glyphs', len(gids), 'outlines', len(data), 'file', Path(out).stat().st_size, '| without a glyph', none[:8], '| words that differ from their syllables', bad[:8])
