"""read.py CHECK_FOLDER OLD_TR     the findings of the three readers of 29 December and what was done with each -> read.tsv
CHECK_FOLDER holds found_1.tsv to found_3.tsv, OLD_TR the final.json and notes.json that they had before them (without the planted changes)"""
import json,re,sys,os,difflib
R=os.path.dirname(os.path.abspath(__file__))+'/'; T=R+'../tr/'; C,O=sys.argv[1]+'/',sys.argv[2]+'/'
load=lambda d:(json.load(open(d+'final.json',encoding='utf-8')),json.load(open(d+'notes.json',encoding='utf-8')))
F0,N0=load(O); F1,N1=load(T); at={(r[0],n):i for i,r in enumerate(F1) if r[0] for n in range(r[1],r[2]+1)}
def notes(N,r): return [(k,x[0],x[1]) for k in ('%s.%d'%(r[0],n) for n in range(r[1],r[2]+1)) for x in N.get(k,[])]
PLANTED={1:[('G04.310',''),('G13.47',''),('K06.36',''),('K08.98','whole cycle'),('K10.61','')],2:[('L12.3',''),('L47.27',''),('L47.196',''),('L49.38',''),('L47.54','')],3:[('L12.2','middle of the land'),('L48.2',''),('L48.16','')]}
SAME={(2,'L39.5'):'The note was there already: the word for sixty is missing.',(3,'G01.36'):'The sentence before it names him: old Garga.',(3,'G06.205'):'Explained a little before, at G06.161.',(3,'G18.223'):'Explained now where it stands first, at G18.125.',(3,'G32.186'):'Explained now where it stands first, at G32.1.',
(3,'L12.6'):'Said now in the note at L12.2.',(3,'L21.2'):'Explained now where it stands first, at L18.33; the setting point is called the descendant.',(3,'L23.29'):'Explained now where it stands first, at K07.42.',(3,'L41.11'):'Explained now where it stands first, at G18.1.',(3,'L45.294'):'Explained at the verse before it, L45.293, in new words.',
(3,'L45.366'):'Explained at K12.376.',(3,'L47.288'):'Explained at L47.287, in new words.',(3,'G04.57 nine'):'Explained before, at G04.10.',(3,'L20.28'):'Explained in the text at L18.4.',(3,'L33.158'):'Explained at L24.15 and L25.1.',(3,'K10.8'):'Explained now where it stands first, at K01.12.',(3,'G32.366 creeper'):'Explained now where it stands first, at G32.33.',(3,'K08.124'):'The two systems are explained now where they stand first, at K08.1.',(3,'K13.220'):'One form now: G17.348 has “Kauṣītaki” too.',(3,'L14.14 avanti'):'One form now: L34.13 has “Avanti” too.',(2,'L32.95'):'The formula stands at L32.90 now, with the rule it belongs to.',(3,'G17.95 diameter'):'“Arrow” is explained now where it stands first, at G11.1, and the two arrows at G17.9.'}
def changes(i):
    a,b=F0[i][4],F1[i][4]; out=[]; x,y=re.findall(r'\S+',a),re.findall(r'\S+',b); G=[]
    for op,p,q,u,v in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        if op=='equal': continue
        if G and p-G[-1][1]<6: G[-1][1]=q; G[-1][3]=v
        else: G.append([p,q,u,v])
    for p,q,u,v in G: out.append(('now: … %s …'%' '.join(y[max(0,u-4):v+4]),' '.join(x[max(0,p-6):q+6])+' '+' '.join(y[max(0,u-6):v+6])))
    A,B=notes(N0,F0[i]),notes(N1,F1[i])
    for k,w,t in B:
        if (k,w,t) not in A: out.append(('note at %s on “%s”: %s'%(k,w,t),w+' '+t+' '+' '.join(z[2] for z in A if z[0]==k and (z[1]==w or not z[1]))))
    for k,w,t in A:
        if (k,w,t) not in B and not any(z[0]==k and z[1]==w for z in B): out.append(('note at %s taken out or written anew'%k,w+' '+t))
    return out
W=lambda s:set(w for w in re.findall(r'\w{4,}',s.lower())); rows=[]; n=dict(planted=0,done=0,same=0)
for f in (1,2,3):
    for l in open(C+'found_%d.tsv'%f,encoding='utf-8').read().rstrip('\n').split('\n'):
        c=(l.split('\t')+['']*5)[:5]; m=re.findall(r'([GKL]\d\d)\.(\d+)',c[0]); pl='%s.%s'%m[0] if m else c[0]
        if any(pl==a and b in c[1] for a,b in PLANTED[f]): done='A mistake that had been planted in the copy. It was never in the book.'; n['planted']+=1
        elif c[0].startswith('many'): done='Gone through in the whole book: 114 notes without words that were no formulas got their words, were written anew, or were taken out.' if '«»' in c[1] else 'Done in the whole book.'; n['done']+=1
        else:
            key=next((k for k in SAME if k[0]==f and (k[1]==pl or (k[1].startswith(pl+' ') and k[1].split(' ')[1] in c[1].lower()))),None); L=[]
            for i in dict.fromkeys(at[(p,int(q))] for p,q in m if (p,int(q)) in at): L+=changes(i)
            q=W(c[1]+' '+c[2]+' '+c[3]); L=sorted(L,key=lambda x:-len(q&W(x[1]))/(8+len(W(x[1])))**.5); L=[x for x in L if q&W(x[1])]
            if key and (' ' in key[1] or not L or key[1]=='L32.95'): done=SAME[key]; n['same']+=1
            elif L: done=' ; '.join(x[0] for x in L[:2] if len(q&W(x[1]))>1 or x is L[0]); n['done']+=1
            else: done='?'; print('open:',f,c[0],c[1][:90])
        rows.append((str(f),c[0],c[1],c[2],c[3],done))
open(R+'read.tsv','w',encoding='utf-8',newline='\n').write('reader\tplace\twords\twhat the reader says\tproposal\twhat was done\n'+'\n'.join('\t'.join(re.sub(r'\s+',' ',x).strip() for x in r) for r in rows)+'\n'); print(len(rows),n)
