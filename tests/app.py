import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));os.makedirs(ROOT+'/build',exist_ok=True)
from playwright.sync_api import sync_playwright as P
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8766','-d',ROOT+'/site'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);er=[];c=b.new_context(viewport={'width':390,'height':844});g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)))
    U='http://localhost:8766/'
    g.goto(U);g.evaluate("""()=>{localStorage.setItem('john.notes',JSON.stringify({'1.5#11':{t:'old john note',at:5}}));localStorage.setItem('john.set',JSON.stringify({ch:3}))}""");g.goto(U+'?x');g.wait_for_timeout(900);print('opens at',g.inner_text('#ttl'))
    g.goto(U+'?x#notes');g.wait_for_timeout(900);print('old note kept:','John 1:5' in g.inner_text('#nl') and 'old john note' in g.inner_text('#nl'));g.click('#nl [data-go="JHN.1.5#11"]');g.wait_for_timeout(300);print('note word',g.inner_text('#sh h2'),g.input_value('#my'));g.click('[data-a="x"]')
    g.goto(U+'?x#matthew-5');g.wait_for_timeout(600);g.click('.g.n >> nth=0');g.wait_for_timeout(200);g.screenshot(path=ROOT+'/build/y0.png');g.click('#dfn summary');g.wait_for_timeout(400);print('dict',g.inner_text('#dfn .lx')[:50].replace('\n',' '));g.click('[data-find]');g.wait_for_timeout(300);t=time.time();g.wait_for_selector('#res p:not(.mute)',timeout=30000);print('all-book search',round(time.time()-t,1),'s',g.inner_text('#res')[:160].replace('\n',' '));g.screenshot(path=ROOT+'/build/y1.png')
    for q in['rom 8:28','1 cor 13','jude 3','grace','αγαπη','john 3 16']:
        g.fill('#q',q);g.wait_for_timeout(900);print(q,'->',g.inner_text('#res')[:60].replace('\n',' '))
    g.click('#res [data-go]');g.wait_for_timeout(400);print('went to',g.inner_text('#ttl'),g.inner_text('#sh h2'));g.click('#old summary');g.wait_for_timeout(400);print('old bibles',g.inner_text('#old div')[:70].replace('\n',' '));g.click('[data-a="x"]')
    g.goto(U+'?x#3john-1');g.wait_for_timeout(300);g.click('#nx');g.wait_for_timeout(500);print('next from 3 John:',g.inner_text('#ttl'));g.click('.ab summary');g.evaluate('scrollTo(0,180)');g.screenshot(path=ROOT+'/build/y2.png')
    g.goto(U+'?x#books');g.wait_for_timeout(300);g.screenshot(path=ROOT+'/build/y3.png')
    print('sw',g.evaluate("navigator.serviceWorker.ready.then(r=>!!r.active)"));sv.kill();sv.wait()
    g.goto(U+'#revelation-22');g.reload();g.wait_for_timeout(800);print('no server:',g.inner_text('#ttl'),g.locator('.v').count())
    ov=set();n=0
    meta=g.evaluate("window.NT.B.map(b=>[b.s,b.ch])")
    for s,k in meta:
        for ch in range(1,k+1):
            g.goto(f'{U}#{s}-{ch}');g.wait_for_function(f"document.querySelectorAll('.v').length>0&&document.getElementById('ch').value=='{ch}'&&document.getElementById('bk').selectedOptions[0].text.toLowerCase().replace(/ /g,'')=='{s}'",timeout=8000);ov.add(g.evaluate('document.documentElement.scrollWidth'));n+=1
    print('chapters opened with no server',n,ov)
    for h in['apocalypse','doubtful','history','living','questions','notes']:
        g.goto(U+'#'+h);g.wait_for_timeout(200);g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)");print(h,g.evaluate('document.documentElement.scrollWidth'),end=' ')
    g.goto(U+'#john-1');g.goto(U+'#revelation-1');g.wait_for_timeout(400);g.click('a[href="#apocalypse"]');g.wait_for_timeout(300);print('\nguide:',g.inner_text('#questions h2'),g.locator('.rg').count(),'open',g.locator('.rg[open]').count());g.screenshot(path=ROOT+'/build/r0.png')
    T=g.locator('.rg')
    for i in range(T.count()):
        if i:T.nth(i).locator('summary').click()
    g.wait_for_timeout(200)
    for k,i in[('r1',2),('r2',6),('r3',8),('r4',9),('r5',10)]:
        T.nth(i).screenshot(path=ROOT+'/build/'+k+'.png')
    print('small targets',g.evaluate("[...document.querySelectorAll('.rg button,.rg a')].filter(x=>x.getBoundingClientRect().height<44).length"))
    g.locator('.rg [data-go]').nth(2).click();g.wait_for_timeout(600);print('verse button ->',g.inner_text('#ttl'),g.inner_text('#sh h2'))
    c2=b.new_context(viewport={'width':390,'height':844},offline=True);o=c2.new_page();o.on('pageerror',lambda e:er.append('off '+str(e)));t=time.time();o.goto(f'file://{ROOT}/dist/Koine-offline.html#romans-8');o.wait_for_selector('.v');print('\nsingle file, offline:',o.inner_text('#ttl'),o.locator('.v').count(),round(time.time()-t,1),'s')
    o.click('.vn[data-r="ROM.8.28"]');o.click('#old summary');o.wait_for_timeout(500);print(o.inner_text('#old div')[:60].replace('\n',' '));print('errors',er)
