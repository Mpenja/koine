import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));os.makedirs(ROOT+'/build',exist_ok=True)
import json,re,unicodedata,glob,sys
V=json.load(open(ROOT+'/data/raw.json'));L,V=V['L'],V['V']
pl=lambda s:re.sub(r'[^α-ω ,]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('ς','σ'))
N=[];LIFE=[];DOUBT=[];INTRO={};bad=0;bk=None
def err(*a):
    global bad;bad+=1;print('BAD',*a)
def anchor(b,r,a):
    a,_,k=a.partition(':');k=int(k or 1);a=pl(a);W=V[b].get(r)
    if not W:return None
    for t in(lambda w:a in[x.strip() for x in pl(L[w[3]][0]).split(',')],lambda w:pl(w[0]).replace(',','')==a,lambda w:pl(L[w[3]][0]).startswith(a[:-1]) or pl(w[0]).startswith(a[:-1])):
        h=[i for i,w in enumerate(W) if t(w)];h=[i for i in h if not(len(W[i])>5 and W[i][5])] or h
        if len(h)>=k:return h[k-1]
for f in sorted(glob.glob(ROOT+'/notes/[0-9]*.txt')):
    cur=None
    for ln,l in enumerate(open(f),1):
        l=l.rstrip('\n')
        if not l:continue
        if l[0]=='@':bk=l[1:];cur=None
        elif l[0]=='#':
            p=l[1:].split('~');INTRO.setdefault(bk,{})[p[0]]=p[1:]
        elif l[0]=='!':
            p=l[1:].split('~')
            if len(p)!=3 or p[0] not in V[bk]:err(f,ln,l[:60])
            LIFE.append([bk+'.'+p[0]]+p[1:])
        elif l[0]=='?':
            p=l[1:].split('~')
            if len(p)!=4 or p[1] not in('debated','doubtful','firm') or any(r not in V[bk] for r in p[3].split(',')):err(f,ln,l[:60]);continue
            DOUBT.append([p[0],p[1],p[2].split('^'),[bk+'.'+r for r in p[3].split(',')]])
        elif l[0]=='=':
            a,_,b=l[1:].partition('~');cur[4].append([a,b])
            if not b:err(f,ln,'no reason',l)
        elif l[:2] in('l:','p:','q:'):
            i={'l':5,'p':6,'q':7}[l[0]]
            if cur[i]:err(f,ln,'double',l[:50])
            cur[i]=l[2:].strip()
        else:
            p=l.split('|')
            if len(p)!=3:err(f,ln,l[:70]);continue
            i=anchor(bk,p[0],p[1])
            if i is None:err(bk,p[0],p[1],[L[w[3]][0] for w in V[bk].get(p[0],[])])
            cur=[bk+'.'+p[0],i,re.sub(r'[.,·;\[\]]+$','',V[bk][p[0]][i][0]) if i is not None else '',p[2],[],'','',''];N.append(cur)
from collections import Counter
print(len(N),'notes',bad,'bad;',dict(Counter(n[0].split('.')[0] for n in N)),'life',len(LIFE),'doubt',len(DOUBT))
for n in N:
    if len(n[4])<1:print('no rendering',n[0])
b=[k for k,c in Counter((n[0],n[1]) for n in N).items() if c>1];print('same word',b)
json.dump({'N':N,'LIFE':LIFE,'DOUBT':DOUBT,'INTRO':INTRO},open(ROOT+'/build/notes.json','w'),ensure_ascii=False)
if bad or b:sys.exit('Fix the notes marked BAD, or the words with two notes')
