"""time_words.py [write]     yuga, kalpa, age of a Manu, divine year, ghatika: proposes the new sentence for each place (from tr/final.json as it stands), prints old and new ; with write: appends them to text.tsv and notes.tsv"""
import json,re,sys
sys.path.insert(0,'.'); from add import t,n,save
T='../tr/'; F=json.load(open(T+'final.json',encoding='utf-8')); N=json.load(open(T+'notes.json',encoding='utf-8'))
RULE=[(r'\bin a divine yuga\b','in a cycle of the gods'),(r'\bthe present four-age yuga\b','the present cycle of the four ages'),(r'\bthe current four-age yuga\b','the present cycle of the four ages'),(r'\bthe 28th four-age yuga\b','the 28th cycle of the four ages'),(r'\bhalf a four-age yuga\b','half a cycle of the four ages'),
 (r'\ba four-age yuga\b','a cycle of the four ages'),(r'\b[Tt]he four-age yuga\b',lambda m:m[0][:3]+' cycle of the four ages'),(r'\bthe yuga of four ages\b','the cycle of the four ages'),(r'\b(a|the) yuga of five years\b',r'\1 cycle of five years'),
 (r'\bA thousand divine years\b','A thousand years of the gods'),(r'\b([\d,]+) divine years\b',r'\1 years of the gods'),(r'\b(five|ten) divine years\b',r'\1 years of the gods'),(r'\bthe divine years\b','the years of the gods'),(r'\bdivine years\b','years of the gods'),(r'\ba divine year\b','a year of the gods'),(r'\bthe divine year\b','the year of the gods'),(r'\bA divine year\b','A year of the gods'),
 (r'\ban age of a Manu\b','the time of a Manu'),(r'\bages of (the )?Manus\b','the times of the Manus'),(r'\bthe 14 ages of a Manu\b','the times of the 14 Manus'),
 (r'\bfrom the beginning of the kalpa\b','from the beginning of this day of Brahmā'),(r'\b(since|with|on|at) the beginning of the kalpa\b',r'\1 the beginning of this day of Brahmā'),(r'\b(F|f)rom the beginning of the kalpa\b',r'\1rom the beginning of this day of Brahmā'),(r'\bthe beginning of the kalpa\b','the beginning of this day of Brahmā'),(r'\bthe start of the kalpa\b','the start of this day of Brahmā'),(r'\bthe present kalpa\b','the present day of Brahmā'),(r'\banother kalpa\b','another day of Brahmā'),(r'\ba kalpa\b','a day of Brahmā'),(r'\bA kalpa\b','A day of Brahmā'),(r'\bin kalpas\b','in the days of Brahmā'),
 (r'\byugas\b','cycles'),(r'\byuga\b(?!\*)','cycle'),(r'\bYuga\b','Cycle'),
 (r'\bghaṭikās\b','nāḍikās'),(r'\bghaṭikā\b','nāḍikā')]
def new(s):
    P=re.split(r'(\*[^*]+\*|\\\(.*?\\\))',s); out=[]
    for i,p in enumerate(P):
        if i%2: out.append(re.sub(r'\\mathrm\{yuga\}',r'\\mathrm{cycle}',p) if p.startswith('\\(') else p); continue
        for a,b in RULE: p=re.sub(a,b,p)
        out.append(p)
    return ''.join(out)
BY_HAND={
 'But if a human lifetime is not enough to test even how the shift of the solstices increases and decreases, how much less can one test its cycles over a whole yuga?':'But if a human lifetime is not enough to test even how the shift of the solstices increases and decreases, how much less can one test all its turns in a whole cycle of the four ages?',
 'But a succession of masters tested its cycles over half a four-age yuga, the interval between the ends of Kṛta and Dvāpara.':'But the teachers, one after the other, tested its turns over half a cycle of the four ages, the time between the end of Kṛta and the end of Dvāpara.',
 'From the remembered teachings and accounts handed down, we can see that just as the counts of divine years and so on in kalpas, ages of the Manus, and the like are exact, so there are exactly 600 cycles of the shift of the solstices in a four-age yuga.':'From the remembered teachings and from what has been handed down, we can see that just as the counts of years of the gods in the days of Brahmā, the times of the Manus, and the like come out even, so there are exactly 600 turns of the shift of the solstices in a cycle of the four ages.',
 'A yuga fraction of the sky’s circumference gives a planet’s speed.':'The sky’s circumference divided by the cycle gives a planet’s speed.',
 '“A yuga fraction of the sky’s circumference gives a planet’s speed.” By *kha*, “sky,” he means the orbit of the sky.':'“The sky’s circumference divided by the cycle gives a planet’s speed.” By *kha*, “sky,” he means the orbit of the sky.',
 'Take a yuga fraction of it: divide it by the length of a yuga in whatever unit you use for the wish, and you get each planet’s speed per unit.':'Divide it by the cycle, that is, by the length of a cycle in whatever unit you use for the wish, and you get each planet’s speed per unit.',
 'The authors of astronomy disagree about the numbers of revolutions and the like, and about the lengths of ages of Manus and yugas.':'The authors of astronomy disagree about the numbers of revolutions and the like, and about how long the times of the Manus and the cycles are.',
 'In his age, 27 yugas have passed, and so has the present Kṛta age.':'In his time, 27 cycles have passed, and so has the present Kṛta age.',
 'For there too the question is how the part of the time since the creation of the planets that falls in the last yuga can be precisely the same three quarters.':'For there too the question is how, of the time since the planets were brought forth, the part that falls in the last cycle can be precisely the same three quarters.',
 'So the length of the time of creation is set differently in the different treatises to make it fit, and also to make the weekday agree with the day count from the beginning of the kalpa.':'So the time it took to bring them forth is given different lengths in the different treatises to make it fit, and also to make the weekday agree with the day count from the beginning of this day of Brahmā.',
 'Then by “yuga” he means either the yuga all the planets share or a yuga of any two of them.':'Then by “cycle” he means either the cycle all the planets share or a cycle of any two of them.',
}
NOTE={'A kalpa revolution count gives motion':'The count of revolutions in a day of Brahmā gives motion'}
SENT=lambda t: [m[0] for m in re.finditer(r'[^.?!]+(?:[.?!](?!\s+[A-Z“"(*])[^.?!]*)*[.?!”’)]*\s*',t)] or [t]
skip=set(x for x in sys.argv[1:] if x!='write'); c=0
for i,(p,a,b,k,s) in enumerate(F):
    if p is None:
        if new(s)!=s:
            q=F[i+1]; c+=1; print('H:%s.%d | %s | %s'%(q[0],q[1],s,new(s))); t('H:%s.%d'%(q[0],q[1]),s,new(s),'yuga, kalpa')
        continue
    pl='%s.%d'%(p,a)
    if pl in skip: continue
    for x in SENT(s):
        y=BY_HAND.get(x.strip()) or new(x)
        if y!=x:
            x,y=x.strip(),y.strip(); c+=1; print('%s\n   - %s\n   + %s'%(pl,x,y))
            if s.count(x)==1: t(pl,x,y,'yuga, kalpa, divya, ghatika')
            else: print('   !!! stands %d times'%s.count(x))
for q,v in N.items():
    for x in v:
        z=x[1]
        for u,w in NOTE.items(): z=z.replace(u,w)
        a,b=new(x[0]),(new(z) if 'Yuga, the four ages' not in z else z)
        if (a,b)!=(x[0],x[1]): c+=1; print('note %s «%s»→«%s»\n   + %s'%(q,x[0],a,b)); n(q,x[0],a,b,'yuga, kalpa')
print(c)
if 'write' in sys.argv: save('the words of time: yuga, kalpa, divya, ghatika')
