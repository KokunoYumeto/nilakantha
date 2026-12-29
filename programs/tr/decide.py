# -*- coding: utf-8 -*-
"""The rows of the ten readers (read/found.tsv) become corrections (edits.tsv): kinds meaning, term, unclear and voice are taken as they are unless named in NO; kind slip only when named in YES (the English follows the corrected
reading; the word itself goes into slips.tsv or into a note); kind remark never (it corrects a remark of the translator: see notes_say.tsv, notes_own.tsv). OWN are our own corrections.
  python -B -X utf8 nilakantha/tr/decide.py       writes edits.tsv and prints what is still to be decided (part 10 begins at L46)      Claude Opus 5.6 at effort max, 29 December 2026"""
import sys; from pathlib import Path
R = Path(__file__).resolve().parent; rows = [l.rstrip('\n').split('\t') for l in open(R / 'read/found.tsv', encoding='utf-8') if l.strip()]
NO = {('G16.112-117', 'slip'), ('K10.134-139', 'slip'), ('K12.279-289', 'slip'), ('G19.52-59', 'slip'), ('G19.60-66', 'slip'), ('L45.121-127', 'slip'), ('L45.216-224', 'slip'),
      ('L33.64-68', 'meaning'), ('L33.150-151', 'meaning'), ('L36.142-145', 'meaning')}      # these three were planted: the text itself is right      # the English stays; a note or slips.tsv says it
YES = {('G06.247-254', 'slip'), ('G21.106-111', 'slip'), ('K11.80', 'slip'), ('K13.39-43', 'slip'), ('K13.125-131', 'slip'), ('L03.127-129', 'slip'), ('L27.8-12', 'slip'), ('L45.155-160', 'slip'), ('L45.445-451', 'slip')}
OWN = [('G12.869', '29th place', '19th place', 'the print has a slip'), ('G17.335', '11 thirds', '41 thirds', 'kaviisha, not kapiisha'), ('G32.266', '98,602', '94,602', 'abdhi, not ahi'), ('L25.8', '60 degrees', '66 degrees', 'so three manuscripts'), ('L05.36', '3/4 of a minute', '1/3 of a minute', 'so two manuscripts'),
       ('K01.17', 'the “and” shows that this division is the same as the preceding one', 'the “and” shows that the division goes on in the same way', 'atahparavibhaga')]
out, todo = [], []; DONE = (R / 'decided_10.tsv').read_text(encoding='utf-8').split('\n') if (R / 'decided_10.tsv').exists() else []
for r in rows:
    k = (r[0], r[1]); ten = r[0][:3] in ('L46', 'L47', 'L48', 'L49', 'L50')
    if r[1] == 'remark' or k in NO: continue
    if r[1] == 'slip' and k not in YES or ten: (None if any(l.startswith(r[0] + '\t' + r[2] + '\t') for l in DONE) else todo.append(r)); continue
    out.append([r[0], r[2], r[3], r[4] if len(r) > 4 else ''])
out += [list(x) for x in OWN]; T = R / 'decided_10.tsv'      # part 10 and the open slips: the rows that were taken, in the same form
for T in (T, R / 'own_edits.tsv'):
    if T.exists(): out += [l.rstrip('\n').split('\t') for l in open(T, encoding='utf-8') if l.strip() and l[0] != '#']
(R / 'edits.tsv').write_text('# place\told English\tnew English\twhy      (written by decide.py)\n' + '\n'.join('\t'.join(x[:4]) for x in out) + '\n', encoding='utf-8', newline='\n'); print(len(rows), 'rows,', len(out), 'taken,', len(todo), 'still to decide')
if 'todo' in sys.argv: [print('\t'.join(r)) for r in todo]
