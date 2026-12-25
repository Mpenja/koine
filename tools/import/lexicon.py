import os;ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));os.makedirs(ROOT+'/build',exist_ok=True)
import re,json,csv,html
D=ROOT+'/sources/'
lex={}
for l in open(D+'tbesg.txt',encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if len(c)>=8 and re.match(r'^G\d{4,5}',c[0]):
        k=c[0].strip()
        lex.setdefault(k,c)
def clean(s):
    s=re.sub(r"<ref='[^']*'>(.*?)</ref>",r'\1',s)
    s=re.sub(r'<BR\s*/?>','\n',s,flags=re.I)
    s=re.sub(r'<b>\s*(.*?)\s*</b>',r'**\1**',s,flags=re.S)
    s=re.sub(r'<[^>]+>','',s); s=html.unescape(s)
    s=re.sub(r'[ \t]+',' ',s); s=re.sub(r' ?_{2,} ?','',s)
    s=s.replace('Jhn.','John ').replace('****','')
    return '\n'.join(x.strip() for x in s.split('\n') if x.strip())
