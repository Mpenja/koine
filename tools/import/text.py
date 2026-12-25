import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));os.makedirs(ROOT+'/build',exist_ok=True)
import re,json,csv,os,collections
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lexicon.py')).read())
B=[('MAT','Mat','Matthew'),('MRK','Mrk','Mark'),('LUK','Luk','Luke'),('JHN','Jhn','John'),('ACT','Act','Acts'),('ROM','Rom','Romans'),('1CO','1Co','I Corinthians'),('2CO','2Co','II Corinthians'),('GAL','Gal','Galatians'),('EPH','Eph','Ephesians'),('PHP','Php','Philippians'),('COL','Col','Colossians'),('1TH','1Th','I Thessalonians'),('2TH','2Th','II Thessalonians'),('1TI','1Ti','I Timothy'),('2TI','2Ti','II Timothy'),('TIT','Tit','Titus'),('PHM','Phm','Philemon'),('HEB','Heb','Hebrews'),('JAS','Jas','James'),('1PE','1Pe','I Peter'),('2PE','2Pe','II Peter'),('1JN','1Jn','I John'),('2JN','2Jn','II John'),('3JN','3Jn','III John'),('JUD','Jud','Jude'),('REV','Rev','Revelation')]
S2C={b[1]:b[0] for b in B};N2C={b[2]:b[0] for b in B};N2C['Revelation of John']='REV'
ALL='NA28+NA27+Tyn+SBL+WH+Treg+TR+Byz'
V={b[0]:collections.OrderedDict() for b in B};L={};cnt=collections.Counter();LC=collections.defaultdict(collections.Counter);seen=set()
for fn in('tagnt.txt','tagnt2.txt'):
  for l in open(D+fn,encoding='utf-8'):
    m=re.match(r'^([1-3A-Z][A-Za-z]{2})\.(\d+)\.(\d+)[^#\t]*#(\d+)=',l)
    if not m or m[1] not in S2C: continue
    c=l.rstrip('\n').split('\t');bk=S2C[m[1]];ref=f'{m[2]}.{m[3]}'
    g=re.match(r'^(.*?)\s*\(([^)]*)\)\s*$',c[1]);gk,tr=(g[1],g[2]) if g else (c[1].strip(),'')
    gk=gk.replace('¶','').strip();st,mo=c[3].split('=',1);st=st.strip().split('+')[0].strip()
    lem,gl=(c[4].split('=',1)+[''])[:2];base=re.match(r'G\d+',st)[0];LC[base][lem.strip()]+=1
    if base not in L:
        e=lex.get(st) or lex.get(base) or next((lex[k] for k in lex if k.startswith(base)),None)
        L[base]=[lem.strip(),(e[4] if e else tr),(e[6] if e else gl).strip(),clean(e[7]).replace('John ','Jhn.') if e else '']
    ed=c[5].strip();var=re.sub(r'\s+',' ',c[6]).strip()
    extra=next((re.sub(r'<[^>]+>','',x).strip() for x in c[7:] if re.match(r'^\s*[v^] ',x) and len(x)>12),'')
    gloss=re.sub(r'\{[^}]*\}|\[\d+[.:]\d+\]|\(\d+[.:]\d+\)','',c[2]).replace('<the>','(the)').replace('<','(').replace('>',')').strip();gloss=re.sub(r'\bhas has\b','has',gloss)
    late=0 if 'NA28' in ed or 'NA28' in c[6] else 1
    w=[gk,gloss,tr.replace("'",''),base,mo.split(' + ')[0].strip(),late,'' if ed==ALL else ed,var,re.sub(r'\s+',' ',extra).lstrip('v^ ')]
    if not late:cnt[(base,bk)]+=1
    while len(w)>5 and w[-1] in('',0): w.pop()
    V[bk].setdefault(ref,[]).append(w)
for k in L:L[k][0]=LC[k].most_common(1)[0][0]
old=json.load(open(ROOT+'/data/john.json'))
strip=lambda ws:[(w[0],w[3]) for w in ws]
print('John word positions unchanged:',list(V['JHN'])==old['order'] and all(strip(V['JHN'][r])==strip(old['v'][r]) for r in old['order']))
T={}
for k,f in[('bsb','bsb_BSB.csv'),('kjv','kjv.csv')]+[(k,f'h_{k}.csv') for k in['Vulgate','Wycliffe','Tyndale','Geneva1599','DRC','YLT','ASV']]:
    t={b[0]:{} for b in B};names=set()
    for r in csv.reader(open(D+f,encoding='utf-8')):
        names.add(r[0])
        if r[0] in N2C:t[N2C[r[0]]][(int(r[1]),int(r[2]))]=re.sub(r'\s+',' ',r[3]).replace('`',"'").strip()
    T[k]=t
    miss=[b for b in t if not t[b]]
    if miss:print(k,'missing',miss,[n for n in names if n not in N2C][-8:])
json.dump({'V':V,'L':L,'cnt':[[a,b,n] for (a,b),n in cnt.items()]},open(ROOT+'/data/raw.json','w'),ensure_ascii=False)
for k,t in T.items():
    out=[]
    for b in V:
        w=collections.Counter(int(r.split('.')[0]) for r in V[b]);wm={c:max(int(r.split('.')[1]) for r in V[b] if int(r.split('.')[0])==c) for c in w}
        for c in wm:
            n=max((v for (a,v) in t[b] if a==c),default=0)
            if n!=wm[c]:out.append(f'{b}{c}:{n}/{wm[c]}')
    print(k,len(out),out)
import pickle;pickle.dump((B,T),open(ROOT+'/build/t.pkl','wb'))
print({b:len(V[b]) for b in V},sum(len(w) for b in V.values() for w in b.values()),len(L))
