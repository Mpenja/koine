import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));os.makedirs(ROOT+'/build',exist_ok=True)
import json,re,sys,subprocess
b,f=sys.argv[1:]
js=open(ROOT+'/app/content.js').read();open(ROOT+'/build/x.js','w').write(js.replace('window.','globalThis.')+';console.log(JSON.stringify(globalThis.NT.N))')
N=[n for n in json.loads(subprocess.run(['node',ROOT+'/build/x.js'],capture_output=True,text=True).stdout) if n[0].startswith(b+'.')]
d=json.load(open(ROOT+f'/data/books/{b}.json'))
new=set(re.findall(r'^(\d+\.\d+)\|[^|]*\|(.*)$',open(ROOT+f'/notes/{f}.txt').read(),re.M))
seen={}
for n in N:
    k=(n[0],n[1])
    if k in seen:print('\nCLASH',n[0],n[2],seen[k],'/',n[3])
    seen[k]=n[3]
print(len(N),'notes')
for n in N:
    r=n[0][4:]
    if (r,n[3]) in new:
        if n[1] is None:print('\nNONE',r,n);continue
        w=d['v'][r][n[1]];c=sum(len(y)>3 and y[3]==w[3] for y in d['v'][r])
        print(r,w[0],'/',w[1][:18],'|',n[3][:26]+(f' **{c}' if c>1 else ''),end=' ; ')
