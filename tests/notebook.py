import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));os.makedirs(ROOT+'/build',exist_ok=True)
from playwright.sync_api import sync_playwright as P
import json
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);er=[];U=f'file://{ROOT}/dist/Koine-offline.html'
    c=b.new_context(viewport={'width':390,'height':844},offline=True,accept_downloads=True);g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)))
    g.goto(U+'#notes');g.wait_for_timeout(400);print('empty:',g.inner_text('#nl')[:40])
    g.click('[data-new=""]');g.wait_for_timeout(250);g.fill('#jh','Christmas sermon <b>');g.fill('#jt','Light in the dark\nSecond line');g.fill('#jr','Romans 99:1');print(g.inner_text('#jsv'));g.fill('#jr','john 1:5');g.select_option('#jg','Sermon');g.wait_for_timeout(100);print(g.inner_text('#jsv'));g.screenshot(path=ROOT+'/build/z0.png');g.click('[data-done]');print('listed:',g.inner_text('#nl').replace('\n',' | ')[:140])
    g.click('#nl [data-go]');g.wait_for_timeout(600);print('opened',g.inner_text('#ttl'),'linked:', 'Christmas sermon' in g.inner_text('#sh'));g.fill('#my','quick one');g.click('[data-new="JHN.1.5"]');g.wait_for_timeout(400);print('verse prefilled',g.input_value('#jr'));g.click('[data-done]');print('empty note dropped:',g.locator('.nt').count())
    g.reload();g.wait_for_timeout(500);print('after reload',g.locator('.nt').count())
    g.click('#notes > details > summary');g.fill('#me','Ruth');print(g.inner_text('#nh'),'|',g.inner_text('#where'))
    with g.expect_download() as d:g.click('#sf')
    f=d.value.path();bk=open(f).read();print('backup',list(json.loads(bk)))
    g.locator('[data-del]').first.click();print('deleted ->',g.locator('.nt').count());g.click('#un');print('undo ->',g.locator('.nt').count())
    g.fill('#nq','christmas');g.wait_for_timeout(100);print('search',g.locator('.nt').count());g.evaluate('scrollTo(0,0)');g.fill('#nq','');g.screenshot(path=ROOT+'/build/z1.png');print('width',g.evaluate('document.documentElement.scrollWidth'))
    c2=b.new_context(viewport={'width':390,'height':844});h=c2.new_page();h.on('pageerror',lambda e:er.append(str(e)));h.goto(U+'#notes');h.wait_for_timeout(400);print('another person sees',h.locator('.nt').count());h.click('#notes > details > summary');h.fill('#bk2',bk);h.click('#rs');print(h.inner_text('#bm'),h.locator('.nt').count())
    h.goto(U+'#romans-4');h.wait_for_timeout(700);h.click('.g.n[data-k^="ROM.4.19"]');h.wait_for_timeout(200);h.screenshot(path=ROOT+'/build/z2.png');h.click('[data-a=x]')
    for x in['translation','about','books','history','doubtful']:h.goto(U+'#'+x);h.wait_for_timeout(250);print(x,h.evaluate('document.documentElement.scrollWidth'),end=' ')
    h.goto(U+'#translation');h.wait_for_timeout(200);h.screenshot(path=ROOT+'/build/z3.png');print('\nerrors',er)
