import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));os.makedirs(ROOT+'/build',exist_ok=True)
import base64,re,os,shutil,zipfile,gzip,hashlib
A=ROOT+'/app/';O=ROOT+'/data/books/';D=ROOT+'/dist/';P=ROOT+'/site/'
for d in(D,P):shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
h=open(A+'index.html').read()
s=re.sub(r'url\(([\w-]+\.woff2)\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open(A+m[1],'rb').read()).decode()+')',h)
js=sorted(f for f in os.listdir(O) if f.endswith('.json'))
pack=''.join(f'<script type="text/plain" id="p-{f[:-5]}">'+base64.b64encode(gzip.compress(open(O+f,'rb').read(),9,mtime=0)).decode()+'</script>\n' for f in js)
s=s.replace('<!--PACK-->',pack).replace('<script src="content.js"></script>','<script>'+open(A+'content.js').read()+'</script>');assert 'script src="' not in s
ic='data:image/png;base64,'+base64.b64encode(open(ROOT+'/icons/icon-192.png','rb').read()).decode();s=s.replace('<!--PWA-->',f'<link rel="icon" href="{ic}"><link rel="apple-touch-icon" href="{ic}">')
open(D+'Koine-offline.html','w').write(s)
for n in('koine-180.png','icon-180.png'):shutil.copy(ROOT+'/icons/koine-180.png',P+n)   # the old name stays, because a page that a phone saved earlier still asks for it
for n in(192,512):shutil.copy(ROOT+f'/icons/icon-{n}.png',f'{P}icon-{n}.png')
shutil.copy(ROOT+'/icons/icon-mask.png',P)
p=h.replace('<!--PWA-->','<link rel="icon" href="icon-192.png"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" sizes="180x180" href="koine-180.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="default"><meta name="apple-mobile-web-app-title" content="Koine">').replace('<!--SW-->',"<script>if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready).then(()=>offlineReady())</script>")
open(P+'index.html','w').write(p)
fs=['content.js']+sorted(f for f in os.listdir(A) if f.endswith('.woff2'))
for f in fs+['GentiumBookPlus-OFL.txt']:shutil.copy(A+f,P)
for f in js:shutil.copy(O+f,P)
fs+=js
open(P+'manifest.webmanifest','w').write('{"name":"Koine: An Interlinear New Testament with Study Notes","short_name":"Koine","start_url":"./","scope":"./","display":"standalone","background_color":"#4a1238","theme_color":"#4a1238","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-mask.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}')
v=hashlib.sha1(b''.join(open(P+f,'rb').read() for f in sorted(os.listdir(P)))).hexdigest()[:10]
open(P+'sw.js','w').write(f"""const C='gnt-{v}',F={['./','manifest.webmanifest','koine-180.png','icon-192.png','icon-512.png','icon-mask.png']+fs};
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>/^(john|gnt)-/.test(x)&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{{if(e.request.method==='GET')e.respondWith(caches.match(e.request,{{ignoreSearch:true}}).then(r=>r||fetch(e.request)))}});
""")
z=zipfile.ZipFile(D+'Koine-phone-app.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9)
for f in sorted(os.listdir(P)):z.write(P+f,'koine/'+f)
z.close();print({f:os.path.getsize(D+f)//1024 for f in os.listdir(D) if f!='pwa'},len(fs))
