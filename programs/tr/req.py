# -*- coding: utf-8 -*-
"""The requests for the translation of Nilakantha: the prompt for old works approved on 24 December 2026 (its general form, editions/method/prompt_old_works.txt), with this book, its words and its passages.
  python -B -X utf8 nilakantha/tr/req.py verses|trial|all      writes tr/instructions*.txt, tr/requests/*.txt and GT/batches/NAME.jsonl; sends nothing
verses: the 108 verses of Aryabhata, each with the beginning of the explanation; their English (tr/verses.json) goes into every other request.
Claude Opus 5.6 at effort max, 28 December 2026"""
import json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; sys.path.insert(0, str(R)); import terms as W
GT = Path('gutenberg_translations_20261222'); G = (R.parent.parent / 'tools/prompt_old_works.txt').read_text(encoding='utf-8').replace('\r\n', '\n')
U = json.load(open(R / 'units.json', encoding='utf-8')); CH = dict(G='the chapter on mathematics', K='the chapter on the reckoning of time', L='the chapter on the sphere')
words = lambda t: len(re.findall(r'[\u0900-\u097F]+', t))
def put(s, a, b): assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
def cut(s, a, b, new): i = s.index(a); j = s.index(b, i); return s[:i] + new + s[j:]


NUMBERS = """Small numbers that only say how many there are stay words, up to ten: two sides, the three lines, half, a quarter. Numbers that are calculated with, and all from 11 up, stand in figures. Numbers that are said in words for things (विबुध 33, नेत्र 2, गज 8, read from the last digit to the first), in the letters of the kaṭapayādi, or in Āryabhaṭa's own syllables (मखि 225) stand in figures in your English.
When he explains a word of a verse, the English word that stands in the verse goes into quotation marks. Where what he says holds only for the Sanskrit word itself, its grammar, its letters, the way a compound is taken apart, that word stands in Latin letters between asterisks, such as *tu*, with its English beside it where the reader needs it.
Verses become plain prose. Short questions and answers stay short: this is a lesson, and one hears it."""

INPUT = """The commentary comes in passages. A passage is what he says on one verse of Āryabhaṭa, or on a few that belong together. Its sentences are numbered: [G10.5] is sentence 5 of passage 10 in the chapter on mathematics (G mathematics, K reckoning of time, L sphere). The sentences are cut at the strokes of the print, so one thought often runs over several of them, and a question of one word is a sentence too. [G10.2 ĀRYABHAṬA] is a verse of Āryabhaṭa, [G10.15 VERSE] a verse that is quoted; a stroke / divides its lines. ¶ stands where the print begins a paragraph; that is seldom, and the print often runs on for pages. What stands under BEFORE is only there for you to read.
Round brackets come from the editors of the print: in (र्य?यु) the manuscripts have the first and the editors propose the second; what stands alone in brackets, such as (न), they have supplied. Take what makes sense, nearly always the second, and write no bracket."""

ANSWER = """Exactly this form, with nothing before the first marker line and nothing after the last:
=====BEGIN=====
[G10.1] the English of sentence 1
[G10.2] the English of the verse
[G10.3-9] the English of sentences 3 to 9, one paragraph on one line
[H] a heading, where there is one
[G10.10-14] the English of sentences 10 to 14
... to the last sentence
=====END=====
=====NOTES=====
G10.5<TAB>kind<TAB>the words of the original<TAB>what you wrote<TAB>a short reason
=====END NOTES=====
Every sentence belongs to exactly one line, in the order of the original, and the numbers run on without a gap. You decide where a paragraph ends: where a book of today would begin a new one, at a step of the thought, mostly after three to twelve sentences. Every verse has a line of its own, his and the quoted ones; the words that lead to it stand in the line before and end with a colon. A bare इति behind a quotation needs no English: it goes with the numbers of the line that follows, also when that is a verse, or, at the end, of the line before.
[H] only in passages of more than 600 words: before the paragraph in which he turns to something new, three to eight plain words that say what comes now, one for every 400 to 900 words. These headings are ours and will be marked as ours; they are the only words that you add.
<TAB> is one TAB character. The kind is one of:
term (a technical word that is not in the lists above and whose English was a choice, or a word of religion, at its first occurrence);
slip (a mistake of the print, of the pen or in a calculation: a wrong letter, number or reference; with what is meant; not where the brackets of the editors have the right reading already; what he holds about the world is no slip, also where we see it differently today);
doubt (a place whose meaning you could not settle);
number (for every number said in words for things, in letters or in syllables, once: the words, the figures, and as reason the value of every word or syllable; not for ordinary number words);
source (whose verse or sentence is quoted where he does not say it, or where it stands in that work; only where you are certain);
formula (for a rule, a theorem or a result of mathematics or astronomy beyond the verses of Āryabhaṭa that he states or proves, once, where a formula tells a reader of today more than his sentence does: under "what you wrote" its statement in the notation of today, in LaTeX between \\( and \\), one line long, with R for the Radius, and as reason in a few words what it is; none for small steps on the way and none for remarks about words, things or the sky).
When there is nothing to note, the notes part holds only its two marker lines."""


def instructions(verses=None):
    s = G[:G.index('#################### USER')].rstrip() + '\n'
    s = put(s, '<<AN OLD CHINESE BOOK OF MATHEMATICS>>', 'an old Sanskrit book of mathematics and astronomy'); s = cut(s, '<<Five to ten lines:', '\n\nTHE GLOSSARY', W.BOOK); s = put(s, '<<CHINESE>>', 'Sanskrit')
    q = '\n\n'.join(w + '\n' + '\n'.join('  %s (%s)' % x for x in L) for w, L in W.quotes()); s = cut(s, '<<word; another form of it>>', '\n\nTECHNICAL WORDS', q)
    t = []
    for g, L in W.TERMS: t.append('-- ' + g); t += ['%s -> %s%s' % (sa, en, '   (%s)' % note if note else '') for sa, en, note in L]
    s = put(s, 'What the author himself says about them, and the English that our edition uses for them.', 'The English that our edition uses for them, in this book from beginning to end.')
    s = cut(s, '<<word>> -> <<English>>', '\n\nTitles:', '\n'.join(t)); s = cut(s, 'Titles: <<', '\n\nTwo examples.', 'Titles: ' + '; '.join('%s: %s' % x for x in W.TITLES)); s = cut(s, 'Two examples.', '\n\nHOW EXACT', W.EXAMPLES)
    if verses: s = put(s, '\n\nTwo examples. A grammarian', "\n\nĀRYABHAṬA'S VERSES IN OUR ENGLISH\nWhere a verse stands in the text, write it as it stands here, and where he quotes words from it or explains them, use the words that stand here. If his explanation shows that a verse has to be said differently, say it differently and enter it in the notes as term.\n" + verses + '\n\nTwo examples. A grammarian')
    s = cut(s, '<<THE WORDS FOR "ALL"', ')', 'सर्व every, all; केवल only; प्रायेण mostly; कदाचित् sometimes; शक्य can; अधिक greater; न्यून, ऊन smaller; तुल्य, सम equal; एव only, exactly, itself, or nothing at all where the English sentence has its stress already')
    s = put(s, ' Where he says nothing but a rule for calculating, it is a plain rule in English too: "Method: ..." with short imperatives.', ' Where he says how to draw, build or calculate something, it is a plain instruction in English too. A proof keeps its pace: where he goes step by step, so does your English.')
    s = cut(s, 'Units stay in <<PINYIN', '\n\nTHE INPUT', NUMBERS); s = cut(s, 'The text comes in whole paragraphs.', '\n\nTHE ANSWER', INPUT); s = cut(s, 'Exactly this form, with nothing before', '\n\nNumbers written in words stand in words.', ANSWER)
    k = 'A mistake of the original is translated as it stands and entered in the notes as slip.'; assert s.count(k) == 2, s.count(k)
    s = s.replace(k, 'A word that is plainly garbled in the print is translated as it was meant and entered in the notes as slip, with the right word. A wrong statement or a wrong number is translated as it stands and entered in the notes as slip.', 1).replace(' ' + k, '')
    s = put(s, 'Numbers stand in figures (23; 1,640; 2/3; 5 3/7), with a comma from 1,000 up; a small number in running prose that counts nothing stays a word. ', ''); s = put(s, 'stand in figures. Numbers that are said', 'stand in figures (23; 1,640; 2/3; 5 3/7), with a comma from 1,000 up. Numbers that are said'); s = put(s, 'Numbers written in words stand in words. ', ''); s = put(s, '<<THE NAMES OF THE BOOK>>', W.NAMES); assert '<<' not in s, s[s.index('<<'):][:200]
    return s


def lab(u, x): return '[%s.%d%s]' % (u['id'], x['n'], dict(a=' ĀRYABHAṬA', v=' VERSE', h=' HEADING').get(x['k'], ''))
def line(u, x): return '%s%s %s' % ('¶ ' if x['par'] else '', lab(u, x), x['t'].replace('\n', ' / '))
def body(name, ins, t):
    (R / 'requests').mkdir(exist_ok=True); (R / 'requests' / (name + '.txt')).write_text(t, encoding='utf-8', newline='\n')
    return json.dumps({'custom_id': name, 'method': 'POST', 'url': '/v1/responses', 'body': {'model': 'gpt-6.2-sol', 'reasoning': {'effort': 'max'}, 'instructions': ins, 'input': [{'role': 'user', 'content': [{'type': 'input_text', 'text': t}]}], 'max_output_tokens': 128000}}, ensure_ascii=False)
def vs(u): v = u['verses']; return ('on verse %d' % v[0] if len(v) == 1 else 'on verses %d to %d' % (v[0], v[-1])) if v else 'the end of the book'
def make(name, P, ins):
    """P: [(passage, first sentence, last sentence)]"""
    out = []; w = 0; n = 0
    for u, a, b in P:
        X = u['items']; out.append('PASSAGE %s (%s, %s; %s to %s of the print)%s' % (u['id'], CH[u['part']], vs(u), page(X[a - 1]['page']), page(X[b - 1]['page']), '' if a == 1 and b == len(X) else ', sentences %d to %d' % (a, b)))
        if a > 1:
            pre = [x for x in X[:a - 1] if x['k'] == 'a' and x['n'] < a - 12] + X[max(0, a - 13):a - 1]; out.append('BEFORE (only to be read)\n' + '\n'.join(line(u, x) for x in pre) + '\nFROM HERE IT IS TRANSLATED')
        out.append('\n'.join(line(u, x) for x in X[a - 1:b])); w += sum(words(x['t']) for x in X[a - 1:b]); n += b - a + 1
    t = 'THE TEXT\n\n' + '\n\n'.join(out) + '\n\nEND OF THE TEXT\n\nTranslate every one of these %d sentences and verses, each once, under its number: %s.\n' % (n, '; '.join('%s.%d to %d' % (u['id'], a, b) for u, a, b in P))
    print(name, 'words', w, 'sentences', n, ' '.join('%s.%d-%d' % (u['id'], a, b) for u, a, b in P)); return body(name, ins, t)
def page(p):
    n = int(p[1:]); n -= 0 if p[0] != 'G' else 0 if n <= 55 else 2 if n <= 87 else 4; return 'page %d' % n


START = re.compile(r'^(?:अथ|किञ्च|ननु|यद्वा|एवं|इदानीं|कथं पुन|तथाहि|तत्र|अत्र|यदि पुनः|अन्यथा|तत्रापि|अत एव|तद्यथा|पुनः|एवमेव|एवमत्र|नन्व)')
def split(lim=2300):
    """requests of about lim words; a long passage is cut where a new step seems to begin"""
    out = [[]]; w = 0
    for u in U:
        X = u['items']; W_ = [words(x['t']) for x in X]; tot = sum(W_); a = 1
        if w and w + tot > 1.18 * lim and (w > .55 * lim or tot <= lim): out.append([]); w = 0
        while w + sum(W_[a - 1:]) > 1.25 * lim:
            goal = lim - w; s = 0; best = None
            for i in range(a, len(X)):
                s += W_[i - 1]
                if .72 * goal <= s <= 1.18 * goal and X[i]['k'] == 's' and START.match(X[i]['t']) and X[i - 1]['k'] == 's' and not X[i - 1]['t'].rstrip().endswith(('—', '-')):
                    v = abs(s - goal) - (600 if X[i]['par'] else 0) - (120 if re.match('अथ|ननु|नन्व|यद्वा|किञ्च|इदानीं|कथं पुन', X[i]['t']) else 0); best = min(best or (9e9, 0), (v, i))
            i = best[1]; out[-1].append((u, a, i)); out.append([]); w = 0; a = i + 1
        out[-1].append((u, a, len(X))); w += sum(W_[a - 1:])
    return [o for o in out if o]


if __name__ == '__main__':
    B = {u['id']: u for u in U}; mode = sys.argv[1]; vf = R / 'verses.json'
    if mode == 'verses':
        ins = instructions(); i = ins.index('THE INPUT\n'); j = ins.index('THE ANSWER\n')
        ins = ins[:i] + INPUT.split('\n')[0].replace('The commentary comes in passages. ', 'Here you translate only the 108 verses of Āryabhaṭa: the lines marked ĀRYABHAṬA. Under each verse stands the beginning of what Nīlakaṇṭha says about it, cut off after some lines; it is there for you to read, so that the verse says in English what he takes it to say. The verses are short to the point of riddles, and your English says what they mean, as he explains it, in plain sentences; where a verse only makes sense with a word that he supplies, the word stands in your English. ').replace(' What stands under BEFORE is only there for you to read.', '') + '\n' + INPUT.split('\n')[1] + '\n\n' + ins[j:]
        a = ins.index('Every sentence belongs to exactly one line'); b = ins.index('<TAB> is one TAB'); ins = ins[:a] + 'One line for every line marked ĀRYABHAṬA, under its number, and nothing for the others. Some verses are printed in two halves with talk between them; each half has its own number and its own line.\n' + ins[b:]
        ins = ins.replace('[G10.1] the English of sentence 1\n[G10.2] the English of the verse\n[G10.3-9] the English of sentences 3 to 9, one paragraph on one line\n[H] a heading, where there is one\n[G10.10-14] the English of sentences 10 to 14\n... to the last sentence', '[G01.7] the English of the verse, on one line\n[G02.5] the English of the next\n... to the last verse')
        (R / 'instructions_verses.txt').write_text(ins, encoding='utf-8', newline='\n'); out = []; n = 0
        for u in U:
            X = u['items']; A = [x for x in X if x['k'] == 'a']
            if not A: continue
            out.append('PASSAGE %s (%s, %s)' % (u['id'], CH[u['part']], vs(u))); lim = 230 + 60 * len(A); seen = 0; f = A[0]['n']
            for x in X[max(0, f - 3):]:
                if x['k'] != 'a' and seen > lim: continue
                out.append(line(u, x)); seen += words(x['t']) if x['k'] != 'a' else 0; n += x['k'] == 'a'
        t = 'THE TEXT\n\n' + '\n'.join(out) + '\n\nEND OF THE TEXT\n\nTranslate the %d lines marked ĀRYABHAṬA, each under its number.\n' % n; J = [body('nila_verses', ins, t)]; print('lines of verse', n, 'words', words(t)); name = 'nila_verses'
    else:
        v = None
        if vf.exists(): V = json.load(open(vf, encoding='utf-8')); v = '\n'.join('%s  %s' % tuple(x) for x in V)
        ins = instructions(v); (R / 'instructions.txt').write_text(ins, encoding='utf-8', newline='\n')
        if mode == 'trial': name = 'nila_trial'; J = [make(name, [(B['G10'], 1, 41), (B['G13'], 20, 60), (B['G17'], 345, 400), (B['K12'], 1, 62), (B['L47'], 361, 400), (B['L49'], 1, 69)], ins)]
        else: name = 'nila'; J = [make('nila_%02d' % (i + 1), P, ins) for i, P in enumerate(split())]
    (GT / 'batches' / (name + '.jsonl')).write_text('\n'.join(J) + '\n', encoding='utf-8', newline='\n'); print(name, len(J), 'requests; instructions', len(ins), 'characters')
