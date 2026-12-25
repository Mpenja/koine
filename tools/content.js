const ROOT=require('path').join(__dirname,'..');
global.window={};for(const f of['notes','more'])require(ROOT+'/notes/john/'+f+'.js');const w=window,fs=require('fs');
const X=JSON.parse(fs.readFileSync(ROOT+'/build/notes.json')),R=JSON.parse(fs.readFileSync(ROOT+'/data/raw.json')),G=require(ROOT+'/notes/general.js');
const O=JSON.parse(fs.readFileSync(ROOT+'/data/john.json')),pj=r=>'JHN.'+r;
const BK=[['MAT','Matthew'],['MRK','Mark'],['LUK','Luke'],['JHN','John'],['ACT','Acts'],['ROM','Romans'],['1CO','1 Corinthians'],['2CO','2 Corinthians'],['GAL','Galatians'],['EPH','Ephesians'],['PHP','Philippians'],['COL','Colossians'],['1TH','1 Thessalonians'],['2TH','2 Thessalonians'],['1TI','1 Timothy'],['2TI','2 Timothy'],['TIT','Titus'],['PHM','Philemon'],['HEB','Hebrews'],['JAS','James'],['1PE','1 Peter'],['2PE','2 Peter'],['1JN','1 John'],['2JN','2 John'],['3JN','3 John'],['JUD','Jude'],['REV','Revelation']];
const L=R.L,clean=s=>s.replace(/[.,·;\[\]]+$/,'');
for(const n of w.NOTES){const[l,k]=n[1].split(':');let c=0;const W=R.V.JHN[n[0]],i=W.findIndex(x=>O.lex[x[3]][0].normalize('NFC')===l.normalize('NFC')&&++c===+(k||1));if(i<0)throw n;X.N.push([pj(n[0]),i,clean(W[i][0]),n[2],n[3],n[4],n[5],n[6]])}
w.LIFE.forEach(x=>X.LIFE.push([pj(x[0]),x[1],x[2]]));w.DOUBT.forEach(d=>X.DOUBT.push([d[0],d[1],d[2],d[3].map(pj)]));
const B=BK.map(([c,n])=>{const ch={};for(const r in R.V[c]){const[a,b]=r.split('.').map(Number);ch[a]=Math.max(ch[a]||0,b)}return{c,n,s:n.toLowerCase().replace(/ /g,''),ch:Object.keys(ch).length,vs:Object.values(ch),i:X.INTRO[c]}});
const ord=r=>{const[b,c,v]=r.split('.');return BK.findIndex(x=>x[0]===b)*1e6+c*1e3+ +v};
X.N.sort((a,b)=>ord(a[0])-ord(b[0])||a[1]-b[1]);X.LIFE.sort((a,b)=>ord(a[0])-ord(b[0]));X.DOUBT.sort((a,b)=>ord(a[3][0])-ord(b[3][0]));
const D=X.DOUBT.concat();const story=[G.STORY0,...w.STORY.slice(1)];const at=story.findIndex(x=>x[0]==='About 383');story.splice(at,0,...G.STORYadd);
const p=story.find(x=>x[0]==='1950s-60s');p[0]='1930s-60s';p[1]='Early papyri are published';p[3]="The Chester Beatty papyri (P45, P46 of Paul's letters) and then P66 and P75 of the Gospels, all from Egypt. They supported many of the choices editors had already made, and also showed how early some differences began.";
const q=story.find(x=>x[0]==='1881-1901');q[3]=q[3].replace('John 5:4 moved to a footnote.','John 5:4 and the end of the Lord\'s Prayer moved to the margin.');
const Q=[...G.QUESTIONS,...w.QUESTIONS.map(x=>[x[0].replace('Who wrote this?','Who wrote John?').replace('When was it written?','When was John written?').replace('Has the text been changed?','Has the text been changed? (John as the example)'),x[1],x[2].map(pj)])];
const W=[...G.WATCH,...w.WATCH.map(x=>[pj(x[0]),x[1],x[2]])].sort((a,b)=>ord(a[0])-ord(b[0]));
const T=w.THEMES.map(t=>[t[0],t[1],t[2].map(pj)]);
const add=[["Forgive without being foolish",["Matthew 18 says to stop counting, and the prodigal's father runs down the road. But Paul also writes 'so far as it depends on you' (Romans 12:18). Forgiving is something that you can do alone. Trusting again takes two.","**Try it.** Write down what you're still owed, then decide what you'll stop collecting.","**Take care.** Forgiveness never means going back to someone who isn't safe."],['MAT.18.22','LUK.15.20','ROM.12.18']],
["Have enough",["'If we have food and clothing, with these we will be content.' Paul says that he 'learned' it (Philippians 4:11). It isn't a temperament.","**Try it.** Before you buy the next thing, wait a week and see if you still want it."],['1TI.6.6','PHP.4.11','LUK.12.15']],
["Watch what you say",["James compares the tongue to a rudder and a spark. Ephesians gives a test: does it build up, does it suit the moment, does it do some good?","**Try it.** For one day, say nothing about an absent person that you wouldn't say if they were there."],['JAS.3.6','EPH.4.29','TIT.3.2']],
["Notice who's missing",["The man at the gate, the traveller in the ditch, the widows left out of the food. Luke keeps pointing at people whom others step over.","**Try it.** Learn the name of someone you see every week and have never spoken to."],['LUK.10.34','LUK.14.13','ACT.6.3']],
["Keep going when you're tired",["'Do not grow weary in doing good' is written to people who had. Hebrews says to lay weights down, and Mark's Jesus tells tired people to go and rest.","**Try it.** Drop one good thing this month so that you can do another well."],['GAL.6.9','HEB.12.1','MRK.6.31']]];
const all=(r,s)=>{const[b,...x]=r.split('.');if(!R.V[b]||!R.V[b][x.join('.')]){console.log('BADREF',s,r);process.exitCode=1}};
Q.forEach(x=>x[2].forEach(r=>all(r,x[0])));W.forEach(x=>all(x[0],x[1]));[...T,...add].forEach(x=>x[2].forEach(r=>all(r,x[0])));D.forEach(x=>x[3].forEach(r=>all(r,x[0])));X.LIFE.forEach(x=>all(x[0],'life'));
const RG=require(ROOT+'/notes/revguide.js');RG.forEach(x=>x[1].forEach(b=>b.r&&b.r.forEach(r=>all(r,x[0]))));
const o={B,REVG:RG,N:X.N,LIFE:X.LIFE,DOUBT:D,QUESTIONS:Q,STORY:story,CLAIMS:w.CLAIMS,WATCH:W,OLDV:w.OLDV,THEMES:[...T,...add]};
fs.writeFileSync(ROOT+'/app/content.js','// Notes and pages. Notes: [verse, word position, Greek form, title, [[rendering, why]], learner, pastor, questioner]\nwindow.NT={\n'+Object.entries(o).map(([k,v])=>k+':[\n'+v.map(x=>JSON.stringify(x)).join(',\n')+'\n]').join(',\n')+'};\n');
console.log(X.N.length,'notes',JSON.stringify(X.N).split(/\s+/).length,'words',X.LIFE.length,'life',D.length,'doubt',B.filter(b=>!b.i).map(b=>b.c),B.reduce((a,b)=>a+b.ch,0),'chapters');
const cov={};X.N.forEach(n=>cov[n[0].split('.').slice(0,2).join('.')]=1);X.LIFE.forEach(n=>cov[n[0].split('.').slice(0,2).join('.')]=1);console.log('chapters with nothing:',B.flatMap(b=>[...Array(b.ch)].map((_,i)=>b.c+'.'+(i+1))).filter(x=>!cov[x]).join(' '));
