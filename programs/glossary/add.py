"""helper: import this in a here-document:  from add import t,n,save ;  t(place, old, new, why)  n(place, words now, words then, text, why)  save('heading')     appends to text.tsv and notes.tsv"""
import os
R=os.path.dirname(os.path.abspath(__file__)); T=[]; N=[]
def t(p,old,new,why=''): T.append('\t'.join((p,old,new,why or '-')))
def n(p,old,new,text,why=''): N.append('\t'.join((p,old,new,text,why or '-')))
def save(h):
    for f,L in (('text.tsv',T),('notes.tsv',N)):
        if L: open(R+'/'+f,'a',encoding='utf-8',newline='\n').write('# ---- %s\n%s\n'%(h,'\n'.join(L)))
    print(len(T),'corrections,',len(N),'notes'); T.clear(); N.clear()
