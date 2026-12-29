"""drk.py            the English of drkksepa (ecliptic zenith distance) and drggati (zenith distance in longitude): writes the lines for text.tsv to drk_lines.tsv ; drk.py show: old and new, sentence by sentence
Words: E. Burgess and W. D. Whitney, Translation of the Surya-Siddhanta (1860), ch. V, v. 5 and 6, p. 289: "ecliptic zenith-distance (drkkshepa)" """
import json,re,sys,os
R=os.path.dirname(os.path.abspath(__file__)); F=json.load(open(R+'/../tr/final.json',encoding='utf-8'))
Z='ecliptic zenith distance'; G='zenith distance in longitude'
SPECIAL={ # sentences put by hand: a piece of the old wording -> new
 'The Sine of the interval between the dṛkkṣepa and dṛggati circles, called the dṛkkṣepa,':'The Sine of the interval between the ecliptic zenith circle and the circle of the zenith distance in longitude, itself called the ecliptic zenith distance,',
 'Here the word *dṛkkṣepa* covers':'Here the term *§*, “ecliptic zenith distance,” covers',
 'the circle of the dṛkkṣepa upright':'the circle of the upright of the ecliptic zenith distance',
 'Going from the zenith in the dṛkkṣepa direction,':'Going from the zenith in the direction of the ecliptic zenith distance,',
 'the Sine of the sum with the dṛkkṣepa arc as hypotenuse':'the Sine of the sum with the arc of the ecliptic zenith distance as hypotenuse',
 'the planet’s dṛkkṣepa circle':'the planet’s ecliptic zenith circle',
 'half the string tied between the two dṛkkṣepa points':'half the string tied between the highest point of the ecliptic and the point opposite it',
 'the Sine and Cosine of the dṛkkṣepa':'the Sine and Cosine of the ecliptic zenith distance',
 'The true dṛkkṣepa and dṛggati':'The true values of the two parts',
 'moment of zero dṛkkṣepa':'moment when the ecliptic zenith distance is zero',
 'the circle of zero dṛkkṣepa':'the circle where the ecliptic zenith distance is zero',
 'as you go in the direction of the dṛkkṣepa':'as you go in the direction of the ecliptic zenith distance',
}
RULES=[(r'\b([Aa]) dṛkkṣepa circle\b',r'\1n ecliptic zenith circle'),(r'\b([Tt])he dṛkkṣepa Sine\b',r'\1he Sine of the '+Z),(r'\b([Tt])he dṛkkṣepa Cosine\b',r'\1he Cosine of the '+Z),(r'\b([Tt]he|a|A) dṛkkṣepa circle\b',r'\1 ecliptic zenith circle'),
 (r'\b([Tt])he dṛggati Sine\b',r'\1he Sine of the '+G),(r'\b([Tt]he|your|a) dṛggati circle\b',r'\1 circle of the '+G),(r'dṛkkṣepa',Z),(r'dṛggati',G)]
def new(s):
    for a,b in SPECIAL.items(): s=s.replace(a,b)
    for a,b in RULES: s=re.sub(a,b,s)
    return s.replace('§','dṛkkṣepa')
if __name__=='__main__':
    out=[]; n=0
    for i,(p,a,b,k,t) in enumerate(F):
        if not re.search('[Dd]ṛkkṣepa|[Dd]ṛggati',t): continue
        nt=new(t); n+=1
        place='%s.%d'%(p,a) if p else 'H:%s.%d'%(F[i+1][0],F[i+1][1])
        if 'show' in sys.argv: print(i,place,'\n   ',nt)
        out.append('\t'.join((place,'*',nt,'drkkshepa, drggati')))
    open(R+'/drk_lines.tsv','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n'); print(n,'pieces')
