import re,shutil,os
s=open('/home/claude/src/life/index.html',encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# 1. cut the old days
a=s.find('\nasync function day1('); b=s.find('\nfunction ringGame(')
c0=s.rfind('/*',0,a); a=c0 if a-c0<400 else a
old1=s[a:b]; s=s[:a]+'\n'+s[b:]
a=s.find('\nasync function day2('); c0=s.rfind('/*',0,a); a=c0 if a-c0<300 else a
b=s.find('const DAYS={')
s=s[:a]+open('/home/claude/src/life_tools/sfx_extra.js',encoding='utf-8').read()+open('/home/claude/src/life_tools/floors_days.js',encoding='utf-8').read()+'\n'+s[b:]
# 2. day table, start, end
sub("const DAYS={1:day1,2:day2,3:day3,4:day4,5:day5,6:day6,7:day7};","const DAYS={1:f1,2:f2,3:f3};")
sub("preload(n===1||!DAYS[n]?[day1,morning,phone,pot,toilet,noon,radio,evening,dinner,night,report]:[DAYS[n],greenRoutine]);","preload([DAYS[n]||f1,greenRoutine]);")
sub("(DAYS[n]||day1)();","(DAYS[n]||f1)();")
sub("(n<7?`<button class=\"btn go\" data-go=\"${n+1}\">ไปวันที่ ${n+1}</button>`:'')","(n<3?`<button class=\"btn go\" data-go=\"${n+1}\">ไปวันที่ ${n+1}</button>`:'')")
sub("MINS=[0,12,8,6,20,6,7,8];","MINS=[0,8,10,7];")
sub("let pickDay=Math.min(7,(P.done||0)+1);","let pickDay=Math.min(3,(P.done||0)+1);")
sub("$('#days').innerHTML=[1,2,3,4,5,6,7].map(","$('#days').innerHTML=[1,2,3].map(")
sub("'เริ่มวันที่ '+pickDay+' · วัน'+['','อังคาร','พุธ','พฤหัส','ศุกร์','เสาร์','อาทิตย์','จันทร์'][pickDay]","'เริ่มวันที่ '+pickDay+' · '+['','ลงไม่ได้','วันเยี่ยม','สี่ชั้น'][pickDay]")
# 3. saved data keys, separate from the seven-day game
for k,v in [('lee7v1','lee4v1'),('lee7run7','lee4run1')]:
    assert k in s; s=s.replace(k,v)
# 4. titles and credits
sub("<h1>เจ็ดวันของลุงหลี่</h1> <div class=\"sub\">ชายอายุแปดสิบแปด หมาอายุสิบสี่<br>ห้องหนึ่งห้องบนชั้นสี่ และหนึ่งสัปดาห์</div>","<h1>สี่ชั้นของลุงหลี่</h1> <div class=\"sub\">ชายอายุแปดสิบแปด หมาแก่หนึ่งตัว<br>บันไดสี่ชั้น ไม่มีลิฟต์</div>") if "<h1>เจ็ดวันของลุงหลี่</h1> <div class=\"sub\">" in s else None
s=re.sub(r'<h1>เจ็ดวันของลุงหลี่</h1>\s*<div class="sub">.*?</div>','<h1>สี่ชั้นของลุงหลี่</h1>\n    <div class="sub">ชายอายุแปดสิบแปด หมาแก่หนึ่งตัว<br>บันไดสี่ชั้น ไม่มีลิฟต์</div>',s,count=1,flags=re.S)
s=s.replace('<h2>เจ็ดวันของลุงหลี่</h2>','<h2>สี่ชั้นของลุงหลี่</h2>')
s=re.sub(r'<title>[^<]*</title>','<title>สี่ชั้นของลุงหลี่</title>',s,count=1)
sub("สร้างด้วยเครื่องมือสร้างภาพ AI ใน Canva แล้วคัดเลือกโดยผู้พัฒนา","สร้างด้วยเครื่องมือสร้างภาพ AI (Canva และ ChatGPT) แล้วคัดเลือกโดยผู้พัฒนา")
print('left "เจ็ดวัน":',s.count('เจ็ดวัน'))
# 5. sound notes from the owner
sub("let n=0, done=false, t=null; amb('tick',.8);","let n=0, done=false, t=null;")
sub("a.innerHTML=''; amb('tick',0); res(r); };","a.innerHTML=''; res(r); };")
sub("['cough','bark','pant','grunt','knock','gulp','creak','tick','drip','birds','ring','thud','puff','step']","['cough','bark','pant','knock','gulp','creak','drip','birds','ring','thud','puff','step']")
sub("Math.min(dt/11000,target-prog)","Math.min(dt/21000,target-prog)")
# 6. pictures
i=s.find('const IMG={'); s=s[:i+11]+'window:1,knee:1,stairkid:1,leashfeet:1,corridor_dog:1,landing_dog:1,dogface:1,busstop_dog:1,floor_dog:1,'+s[i+11:]
# 7. styles: calendar card; hide money and energy; archive button off
css="""
#money,#en,#archB{display:none!important}
.cal{background:#fbf3df;color:#3a2a20;border-radius:6px;padding:12px 12px 10px;box-shadow:0 10px 30px rgba(0,0,0,.45);font-family:'Sarabun',sans-serif;width:min(88vw,360px)}
.cal h4{margin:0 0 6px;font:600 15px/1.2 'Noto Serif Thai',serif;text-align:center;color:#9c4526}
.cal .wk,.cal .gr{display:grid;grid-template-columns:repeat(7,1fr);gap:3px}
.cal .wk span{font-size:11px;text-align:center;opacity:.6}
.cal .gr i{font-style:normal;border:1px solid rgba(60,40,30,.18);border-radius:3px;height:38px;position:relative;background:#fffaf0}
.cal .gr i.td{border-color:#c0492b;box-shadow:0 0 0 1.5px #c0492b inset}
.cal .gr u{position:absolute;left:3px;top:1px;font-size:9px;text-decoration:none;opacity:.5}
.cal .gr b{position:absolute;inset:11px 0 0;display:flex;align-items:center;justify-content:center;font:500 12.5px/1 'Mali',cursive;color:#274a8a;transform:rotate(-4deg)}
.cal .gr b.new{animation:calw .7s ease both;color:#b3261e}
.cal p{margin:8px 0 0;font-size:12px;text-align:center;opacity:.7}
@keyframes calw{from{opacity:0;transform:rotate(-4deg) scale(1.6)}to{opacity:1;transform:rotate(-4deg) scale(1)}}
"""
i=s.find('</style>'); s=s[:i]+css+s[i:]
s=s.replace(" 'night' 'letter'\""," 'night'\"")
# 8. the game is laid out upright; a phone held sideways (students arrive that way from Case D) is asked to turn
css="""
#rot{display:none;position:fixed;inset:0;z-index:99999;background:#17110d;color:#fff8ea;flex-direction:column;align-items:center;justify-content:center;gap:10px;text-align:center;padding:16px;font-family:'Sarabun',sans-serif}
#rot .ph{width:44px;height:74px;border:3px solid #fff8ea;border-radius:9px;position:relative;animation:rotph 2.4s ease-in-out infinite}
#rot .ph:after{content:'';position:absolute;left:50%;bottom:5px;width:12px;height:3px;margin-left:-6px;border-radius:2px;background:#fff8ea}
#rot b{font:600 20px/1.3 'Noto Serif Thai',serif}
#rot span{font-size:14px;opacity:.75}
#rot button{appearance:none;background:none;border:1px solid rgba(255,248,234,.4);border-radius:999px;color:#fff8ea;font:500 13px/1 'Sarabun',sans-serif;padding:8px 16px;margin-top:4px;cursor:pointer}
@keyframes rotph{0%,25%{transform:rotate(-90deg)}60%,100%{transform:rotate(0)}}
@media (prefers-reduced-motion:reduce){#rot .ph{animation:none}}
@media (orientation:landscape) and (max-height:520px) and (pointer:coarse){html:not(.rot-ok) #rot{display:flex}}
"""
i=s.find('</style>'); s=s[:i]+css+s[i:]
assert s.count('<body>')==1
s=s.replace('<body>','<body>\n<div id="rot" role="dialog" aria-live="polite"><div class="ph"></div><b>หมุนโทรศัพท์เป็นแนวตั้ง</b><span>เกมนี้ออกแบบให้เล่นแนวตั้ง</span><button type="button" onclick="document.documentElement.classList.add(\'rot-ok\')">เล่นแนวนอนต่อไป</button></div>',1)
# ---- language layer (Thai source; Traditional Chinese, English, Japanese tables)
import json as _json
dicts={l:_json.load(open('/home/claude/src/life_tools/floors_%s.json'%l,encoding='utf-8')) for l in ('zh','en','ja')}
ks=set(dicts['zh']['map'])
for l in ('en','ja'): assert set(dicts[l]['map'])==ks, 'translation tables out of step: '+l+' '+str(sorted(ks^set(dicts[l]['map']))[:5])
i18=open('/home/claude/src/life_tools/i18n.js',encoding='utf-8').read().replace('__DICTS__',_json.dumps(dicts,ensure_ascii=False).replace('</','<\\/'))
assert s.count('<script>')==1
s=s.replace('<script>','<script>\n'+i18,1)
cb='<button id="credB">'; assert cb in s
s=s.replace(cb,'<div id="langs" data-nt role="group" aria-label="Language / 語言 / 言語 / ภาษา"><button data-l="th">ไทย</button><button data-l="zh">中文</button><button data-l="en">English</button><button data-l="ja">日本語</button></div>'+cb,1)
css="""#langs{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin-top:14px}
#langs button{appearance:none;border:1px solid rgba(255,248,234,.4);border-radius:999px;background:none;color:#fff8ea;font:600 14px/1 'Sarabun','Noto Serif TC','Noto Serif JP',sans-serif !important;padding:9px 14px;cursor:pointer;opacity:.8}
#langs button.on{background:#fff8ea;color:#2a2018;opacity:1;cursor:default}
html.zh body,html.zh button,html.zh #txt,html.zh #title *,html.zh #cred *,html.zh #pause *,html.zh #acts *,html.zh #clock,html.zh #more,html.zh #diary .next,html.zh #ffw{font-family:'Noto Serif TC','Songti TC','PMingLiU','Noto Serif CJK TC',serif !important}
html.zh #diary .pg,html.zh #diary .pg *,html.zh .cal,html.zh .cal *{font-family:'LXGW WenKai TC','Noto Serif TC','Kaiti TC','DFKai-SB',serif !important}
html.ja body,html.ja button,html.ja #txt,html.ja #title *,html.ja #cred *,html.ja #pause *,html.ja #acts *,html.ja #clock,html.ja #more,html.ja #diary .next,html.ja #ffw{font-family:'Noto Serif JP','Hiragino Mincho ProN','Yu Mincho','Noto Serif CJK JP',serif !important}
html.ja #diary .pg,html.ja #diary .pg *,html.ja .cal,html.ja .cal *{font-family:'Klee One','Noto Serif JP','Hiragino Maru Gothic ProN','Yu Mincho',serif !important}
html.ja #txt,html.ja #acts button{line-break:strict;word-break:normal}
html.ja #title h1{font-size:32px}
html.en #title h1{font-size:35px;text-wrap:balance}
html.en #diary .pg,html.ja #diary .pg{font-size:16.5px}
@media (max-width:380px){html.en #diary .pg,html.ja #diary .pg{font-size:15.5px;padding-left:18px;padding-right:18px}}
"""
assert '</style>' in s; s=s.replace('</style>',css+'</style>',1)
open('/home/claude/src/floors/index.html','w',encoding='utf-8').write(s)
open('/tmp/chk.js','w').write('\n'.join(re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S)))
print('size',len(s),'cut1',len(old1))
