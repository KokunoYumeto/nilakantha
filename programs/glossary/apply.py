"""apply.py [base]     puts the corrections of the glossary into the English of the book.
base: takes the output of tr/edit.py as the starting point (once after every run of edit.py).   Without a word: starts from there, applies text.tsv and notes.tsv, writes tr/final.json and tr/notes.json
  text.tsv     place | old English | new English | why          place = G01.7 (any sentence of the piece) or H:G01.7 (the heading before that piece); the old words stand once in the piece; old = * : the whole piece
  notes_words.tsv  old words | new words | why        in all notes, after the lines of notes.tsv
  everywhere.tsv   regular expression | new words | why        in the text, the headings, and the notes, last of all
  notes.tsv    place | words it hangs on now | words it hangs on then | text (- : the note goes; = : the text stays) | why        no words in the second column: a new note ; ~ and the first letters of its text: a note that hangs on no words"""
import json,re,sys,shutil,collections,os
R=os.path.dirname(os.path.abspath(__file__)); T=os.path.join(R,'..','tr')
if 'base' in sys.argv:
    for a in ('final','notes'): shutil.copy(os.path.join(T,a+'.json'),os.path.join(R,a+'_base.json'))
    print('starting point taken'); sys.exit()
F=json.load(open(R+'/final_base.json',encoding='utf-8')); N=json.load(open(R+'/notes_base.json',encoding='utf-8')); at={(r[0],n):i for i,r in enumerate(F) if r[0] for n in range(r[1],r[2]+1)}; bad=[]; C=collections.Counter()
def rows(f,n):
    p=R+'/'+f
    if not os.path.exists(p): return
    for i,l in enumerate(open(p,encoding='utf-8').read().split('\n'),1):
        if l.strip() and not l.startswith('#'):
            c=[x.strip() for x in l.split('\t')]
            if len(c)<n: bad.append((f,i,'too few columns',l[:90])); continue
            yield c
def piece(k):
    h=k.startswith('H:'); p,n=(k[2:] if h else k).split('.'); i=at.get((p,int(n.split('-')[0])))
    if i is not None and h: i=i-1 if F[i-1][0] is None else None
    return i
seen=set()
for c in rows('text.tsv',4):
    i=piece(c[0])
    if i is None: bad.append(('no such piece',c[0])); continue
    if c[1]=='*': F[i][4]=c[2]; C['whole pieces']+=1; continue
    n=F[i][4].count(c[1])
    if n!=1: bad.append(('stands %d times'%n,c[0],c[1][:80])); continue
    F[i][4]=F[i][4].replace(c[1],c[2]); C['corrections']+=1
for c in rows('notes.tsv',5):
    L=N.setdefault(c[0],[]); p=[x for x in L if (x[1].startswith(c[1][1:]) if c[1][:1]=='~' else x[0]==c[1])] if c[1] else []
    if c[1] and len(p)!=1 and not (len(p)>1 and c[3]=='-'): bad.append(('note',c[0],c[1],len(p))); continue
    if not c[1] and c[3]!='-': L.append([c[2],c[3]]); C['new notes']+=1; continue
    if not c[1]: p=[x for x in L if x[0]=='']
    if c[3]=='-':
        for x in p: L.remove(x); C['notes taken out']+=1
    else: p[0][0]=c[2]; p[0][1]=p[0][1] if c[3]=='=' else c[3]; C['notes changed']+=1
for c in rows('notes_words.tsv',3):
    n=0
    for v in N.values():
        for x in v:
            n+=x[1].count(c[0]); x[1]=x[1].replace(c[0],c[1])
    C['words in notes']+=n
    if not n: bad.append(('not in any note',c[0]))
N={k:v for k,v in N.items() if v}
# everywhere.tsv: what holds for the whole book (regular expression | new words | why), in the text, the headings, and the notes with the words they hang on
for c in rows('everywhere.tsv',3):
    p=re.compile(c[0]); n=0
    for r in F: r[4],k=p.subn(c[1],r[4]); n+=k
    for v in N.values():
        for x in v:
            for j in (0,1): x[j],k=p.subn(c[1],x[j]); n+=k
    C['everywhere']+=n
    if not n: bad.append(('stands nowhere',c[0]))
# contractions are written out, except n’t in a question
FULL={'s':' is','re':' are','ve':' have','ll':' will','d':' would','m':' am'}
def full(t):
    t=re.sub(r"\b([Ii]t|[Tt]hat|[Tt]here|[Ww]hat|[Hh]ere|[Hh]e|[Ww]ho|I|[Yy]ou|[Ww]e|[Tt]hey)’(s|re|ve|ll|d|m)\b",lambda m:m[1]+FULL[m[2]],t); out=[]
    for x in re.split(r'(?<=[.?!:;])(?=[\s”])',t):
        if not x.rstrip('”’ ').endswith('?'): x=re.sub(r"\b([Cc])an’t\b",r'\1annot',x); x=re.sub(r"\b([Ww])on’t\b",r'\1ill not',x); x=re.sub(r"\b(\w+)n’t\b",r'\1 not',x)
        out.append(x)
    return ''.join(out)
for r in F: r[4]=full(r[4])
for v in N.values():
    for x in v: x[0]=full(x[0]); x[1]=full(x[1])
# Sanskrit letters in the notes become Latin letters in italics
sys.path.insert(0,'commentaries'); from norm import iast
for v in N.values():
    for x in v: x[1]=re.sub('[\u0900-\u097F]+(?: [\u0900-\u097F]+)*',lambda m:'*'+iast(m[0])+'*',x[1])
# titles of books in italics, in the text and in the words on which a note hangs ; the lists above are written without them
TITLES=re.compile(r'(?<![*\w])(Āryabhaṭīya|Sūryasiddhānta|Mahābhāskarīya|Laghubhāskarīya|Laghumānasa|Mānasa|Tantrasaṅgraha|Siddhāntaśekhara|Siddhāntadīpikā|Siddhāntadarpaṇa|Golasāra|Goladīpikā|Dṛggaṇita|Mahābhāṣya|Līlāvatī|Pañcasiddhāntikā|Khaṇḍakhādyaka|Jātakaraṇa|Parāśarahorā|Bhāgavata Purāṇa|Śrīmad Bhāgavata|Bhāgavata|Viṣṇupurāṇa|Brahmasiddhānta|Grahaṇanirṇaya|Darpaṇa|Niruktavārttika|Bṛhaṭṭīkā|Ajitā|Vijayā|Sundarī|Prakīrṇaka|Gargasaṃhitā|Bṛhatsaṃhitā|Traijayantī)(?![*\w])')
for r in F: r[4]=TITLES.sub(r'*\1*',r[4])
for v in N.values():
    for x in v: x[0]=TITLES.sub(r'*\1*',x[0])
for k,v in N.items():
    i=piece(k)
    for x in v:
        if x[0] and (i is None or x[0] not in F[i][4]): bad.append(('the note has lost its words',k,x[0],x[1][:60]))
json.dump(F,open(T+'/final.json','w',encoding='utf-8',newline='\n'),ensure_ascii=False,indent=0); json.dump(N,open(T+'/notes.json','w',encoding='utf-8',newline='\n'),ensure_ascii=False,indent=0)
print(dict(C)); print(len(bad),'to mend'); [print('  ',*b) for b in bad]
