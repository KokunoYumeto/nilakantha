"""check_words.py     every quotation of the glossary (words_*.txt) that names a text on disk is looked up in it, letter for letter (word division, nasals before consonants, and punctuation do not count);
those read from a picture are listed with their page, so that somebody can look."""
import re,glob,os,sys
H=''; R=os.path.dirname(os.path.abspath(__file__))
def flat(s):
    s=s.lower().replace('ḻ','l').replace("m̐",'ṃ'); s=re.sub(r'\[[^\]]*\]|\{[^}]*\}|//\s*\(?[a-z]+[_-]?[a-z]*_[\d,.*:]+\)?(?:\s*//)?|\|\|\s*\(?[a-z]+_[\d,.]+\)?\s*(?:\|\|)?|\([a-z]+_[\d,.]+\)','',s); s=re.sub(r"[^a-zāīūṛṝḷṃḥṅñṭḍṇśṣ]",'',s); return re.sub('[ṃṅñṇnm]','n',s)
T={}; ok=bad=pic=0; W=set()
for f in sorted(glob.glob(R+'/words_*.txt')):
    w='?'
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        if l.startswith('## '): w=l[3:].split('|')[0].strip(); W.add(w)
        if not l.startswith('W '): continue
        c=[x.strip() for x in l[2:].split('¦')]
        if len(c)!=5: print('FORM',f[-11:],i,len(c),l[:90]); bad+=1; continue
        if c[2].startswith('scan:'): pic+=1; continue
        if c[2] not in T:
            t=open((R+'/../'+c[2] if c[2].startswith('sources/') else H+'../'+c[2] if c[2].startswith('gretil/') else H+c[2])+'.txt',encoding='utf-8').read(); T[c[2]]=flat(t)
        if all(flat(p) in T[c[2]] for p in c[3].split(' / ')): ok+=1
        else: bad+=1; print('NOT FOUND',w,'|',c[0],'|',c[1],'|',c[3][:90])
print(len(W),'words;',ok,'quotations found in the texts;',pic,'read from pictures;',bad,'to mend')
