# Opens the built app as GitHub Pages serves it (at /koine/), then again with no server. Fails if anything is wrong.
import functools,http.server,os,tempfile,threading
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
top=tempfile.mkdtemp();os.symlink(ROOT+'/site',top+'/koine')
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=top));threading.Thread(target=sv.serve_forever,daemon=True).start()
U=f'http://localhost:{sv.server_port}/koine/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    c=b.new_context(viewport={'width':390,'height':844});g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
    g.goto(U);g.wait_for_selector('.v');assert g.title()=='Koine'
    for sel in('link[rel=apple-touch-icon]','link[rel=manifest]'):
        r=c.request.get(U+g.get_attribute(sel,'href'));assert r.ok,sel
    # every icon has to be the same picture: compare each one, shrunk to 16 by 16, with the large original
    small='''async u=>{const i=new Image();i.src=u;await i.decode();const c=document.createElement('canvas');c.width=c.height=16;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(i,0,0,16,16);return[...x.getImageData(0,0,16,16).data]}'''
    import base64;pic=lambda f:g.evaluate(small,'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode())
    want=pic(ROOT+'/icons/icon-1024.png')
    for f in(g.get_attribute('link[rel=apple-touch-icon]','href'),'icon-180.png','icon-192.png','icon-512.png'):
        d=sum(abs(x-y) for x,y in zip(pic(ROOT+'/site/'+f),want))/len(want);assert d<12,(f,'is a different icon',d)
    g.evaluate('navigator.serviceWorker.ready.then(()=>1)');g.wait_for_function('navigator.serviceWorker.controller')
    g.goto(U+'#john-1');g.click('.vn[data-r="JHN.1.5"]');g.fill('#my','kept');g.wait_for_timeout(900)
    sv.shutdown();sv.server_close()
    g.reload();g.wait_for_selector('.v')
    books=g.evaluate('window.NT.B.map(b=>[b.s,b.ch])');assert len(books)==27 and sum(n for _,n in books)==260
    for s,n in books:
        g.goto(f'{U}#{s}-{n}');g.wait_for_function(f"document.querySelectorAll('.v').length&&document.getElementById('ch').value=='{n}'&&document.getElementById('bk').selectedOptions[0].text.toLowerCase().replace(/ /g,'')=='{s}'",timeout=15000)
        assert g.evaluate('document.documentElement.scrollWidth')==390,(s,'too wide')
    for h in('books','apocalypse','questions','doubtful','history','living','translation','about','notes'):
        g.goto(U+'#'+h);g.wait_for_timeout(150);assert g.evaluate('document.documentElement.scrollWidth')==390,(h,'too wide')
    assert 'kept' in g.inner_text('#notes'),'a note was lost'
    assert not er,er
    b.close()
print('All 27 books, every Explore page and a saved note work with no server')
