import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));os.makedirs(ROOT+'/build',exist_ok=True)
import json,pickle,re,collections,os
R=json.load(open(ROOT+'/data/raw.json'));V,L=R['V'],R['L'];B,T=pickle.load(open(ROOT+'/build/t.pkl','rb'));O=ROOT+'/data/books/'
import xml.etree.ElementTree as ET
_n='{http://www.bibletechnologies.net/2003/OSIS/namespace}';_m=dict(zip('Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev'.split(),[x[0] for x in B]))
for v in ET.parse(ROOT+'/sources/t_tyndale.xml').getroot().iter(_n+'verse'):   # fills the books the first source left blank
    b,c,n=v.get('osisID').split('.');x=re.sub(r'\s+',' ',''.join(v.itertext())).strip()
    if b in _m and x and not T['Tyndale'][_m[b]].get((int(c),int(n))):T['Tyndale'][_m[b]][(int(c),int(n))]=x
W=lambda s:set(re.findall('[a-z]{4,}',s.lower()))
sim=lambda a,b:len(a&b)/(1+min(len(a),len(b))) if a and b else 0
fix={'LUK':[9],'1TH':[4],'2TH':[2],'2TI':[4],'REV':[20],'MAT':[17],'MRK':[4,8,9],'JHN':[6],'ACT':[7,8,14,19]}
for b,chs in fix.items():
    K=T['kjv'][b]
    for grp in ([[8,9]] if b=='MRK' else [])+[[c] for c in chs if not(b=='MRK' and c in(8,9))]:
        kv=sorted(k for k in K if k[0] in grp);dv=sorted(k for k in T['DRC'][b] if k[0] in grp)
        # monotone alignment, each old verse goes to one KJV verse
        n,m=len(dv),len(kv);S=[[sim(W(T['DRC'][b][d]),W(K[k])) for k in kv] for d in dv]
        best=[[0]*(m) for _ in range(n)];bk=[[0]*m for _ in range(n)]
        for i in range(n):
            run,rj=-1,0
            for j in range(m):
                p=best[i-1][j] if i else 0
                if p>run:run,rj=p,j
                best[i][j]=run+S[i][j];bk[i][j]=rj
        j=max(range(m),key=lambda j:best[n-1][j]);mp=[0]*n
        for i in range(n-1,-1,-1):mp[i]=j;j=bk[i][j]
        for k in('DRC','Vulgate','Wycliffe'):
            if k=='Vulgate' and (b in('1TH','2TH') or grp==[8]):continue
            new=collections.defaultdict(list)
            for d,j in zip(dv,mp):
                if d in T[k][b]:new[kv[j]].append(T[k][b][d])
            for d in dv:T[k][b].pop(d,None)
            for q,x in new.items():T[k][b][q]=' '.join(x)
        print(b,grp,'joined/empty:',[q for j,q in enumerate(kv) if j not in mp],'double:',[q for j,q in enumerate(kv) if mp.count(j)>1])
for k,t in T.items():
    z=t['2CO']
    if (13,14) in z:z[(13,12)]+=' '+z[(13,13)];z[(13,13)]=z.pop((13,14))
bad=[]
for b in V:
    ks=sorted(T['kjv'][b])
    for i,q in enumerate(ks):
        for k in('DRC','ASV','Geneva1599' ,'bsb'):
            a=W(T[k][b].get(q,''));s=sim(a,W(T['kjv'][b][q]))
            for n in(i-1,i+1):
                if 0<=n<len(ks) and a and k!='Geneva1599' and sim(a,W(T['kjv'][b][ks[n]]))>s+.45:bad.append((k,b,q))
print('suspicious',len(bad),bad[:40])
tot=collections.Counter();per=collections.defaultdict(dict)
for a,b,n in R['cnt']:tot[a]+=n;per[a][b]=n
D=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
sz=0
for b in V:
    g=lambda k:{r:x for r in V[b] if (x:=T[k][b].get(tuple(map(int,r.split('.'))),'')) and re.search('[A-Za-z]',x)}
    for n,o in((b,{'order':list(V[b]),'v':V[b],'bsb':g('bsb'),'kjv':g('kjv')}),('old-'+b,{k:g(k) for k in['Vulgate','Wycliffe','Tyndale','Geneva1599','DRC','YLT','ASV']})):
        s=D(o);sz+=len(s.encode());open(O+n+'.json','w').write(s)
open(O+'lex.json','w').write(D({k:x[:3]+[tot[k],per[k]] for k,x in L.items()}));open(O+'defs.json','w').write(D({k:x[3] for k,x in L.items()}))
print(sz,os.path.getsize(O+'lex.json'),os.path.getsize(O+'defs.json'),max((os.path.getsize(O+f),f) for f in os.listdir(O)))
json.dump({b:{k:{f'{c}.{v}':x for (c,v),x in T[k][b].items()} for k in('kjv','bsb')} for b in V},open(ROOT+'/build/eng.json','w'),ensure_ascii=False)
