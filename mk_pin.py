#!/usr/bin/env python3
"""The instructor PIN is not in the game pages: the server checks it (Cloudflare Worker secret TEACHER_PIN, or a PIN published from the editor).
This is the change made directly on the live pages on 1 Dec 2026 (main 07c3973), kept here so a build from source does not put the PIN back.
Usage: mk_pin.py page.html [page.html ...]   (each replacement must match exactly once, or the build stops)"""
import re,sys,json
PAIRS=json.loads(r"""[
 [
  "re",
  "\\ \\ TEACHER_PIN:'\\d+',\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ //\\ รหัสหน้าอาจารย์\\ /\\ instructor\\ PIN",
  "  TEACHER_PIN:'',                  // instructor PIN is checked by the server (secret TEACHER_PIN in Cloudflare); a PIN set in the editor stays in this browser until published"
 ],
 [
  "s",
  "  tTitle:['教師後台','Instructor dashboard','หน้าอาจารย์'], tPin:['請輸入教師密碼','Enter instructor PIN','กรอกรหัสอาจารย์'], tWrong:['密碼錯誤','Wrong PIN','รหัสไม่ถูกต้อง'],",
  "  tTitle:['教師後台','Instructor dashboard','หน้าอาจารย์'], tPin:['請輸入教師密碼','Enter instructor PIN','กรอกรหัสอาจารย์'], tWrong:['密碼錯誤','Wrong PIN','รหัสไม่ถูกต้อง'], tWait:['嘗試太多次，請過幾分鐘再試','Too many tries. Please wait a few minutes.','ลองผิดหลายครั้งเกินไป รอสักครู่แล้วลองใหม่'], tNet:['無法連線到伺服器，請檢查網路','Cannot reach the server. Check the internet connection.','เชื่อมต่อเซิร์ฟเวอร์ไม่ได้ ลองเช็กอินเทอร์เน็ต'],"
 ],
 [
  "s",
  "    <div class=\"box\"><label class=\"srow\"><span>${TE('stPin')}</span><input class=\"ein enum\" id=\"stPin\" value=\"${esc(s.TEACHER_PIN||'')}\" placeholder=\"${CONFIG_DEF.TEACHER_PIN}\"></label><p class=\"muted\">🔒 ${TE('stPinWarn')}</p></div>`;",
  "    <div class=\"box\"><label class=\"srow\"><span>${TE('stPin')}</span><input class=\"ein enum\" id=\"stPin\" value=\"${esc(s.TEACHER_PIN||'')}\" placeholder=\"••••\"></label><p class=\"muted\">🔒 ${TE('stPinWarn')}</p></div>`;"
 ],
 [
  "s",
  "  try{ sessionStorage.setItem('phd_tok', String(CONFIG.TEACHER_PIN)); }catch(e){}   // signed in for this browser tab: the case chooser's instructor page (and any case with the same code) opens without asking again",
  "  try{ sessionStorage.setItem('phd_tok', 'ok'); }catch(e){}   // signed in for this browser tab: the case chooser's instructor page (and any case with the same code) opens without asking again"
 ],
 [
  "s",
  "  if(tok&&tok===String(CONFIG.TEACHER_PIN)) P.teacherOK=true;",
  "  if(tok==='ok'||(tok&&CONFIG.TEACHER_PIN&&tok===String(CONFIG.TEACHER_PIN))) P.teacherOK=true;"
 ],
 [
  "s",
  "function teacherLogin(){",
  "/* the instructor PIN is not in this file: the server checks it (secret TEACHER_PIN, or a PIN published from the editor) */\nasync function pinCheck(v){ if(!v) return false; if(CONFIG.TEACHER_PIN&&v===String(CONFIG.TEACHER_PIN)) return true;\n  const url=serverURL(); if(!url) return null;\n  try{ const r=await fetch(url+'/api/pin',{method:'POST', headers:{'Content-Type':'text/plain;charset=UTF-8'}, body:JSON.stringify({pin:v, cls:[cfgKey(CFG_REQ_CLASS||'*'), cfgKey('*')]})});\n    if(r.status===429) return 'wait'; const j=await r.json(); return !!(j&&j.ok); }catch(e){ return null; } }\nfunction teacherLogin(){"
 ],
 [
  "s",
  "   [{t:T('ok'), keep:true, fn:(c)=>{ if(c.querySelector('#pinIn').value===CONFIG.TEACHER_PIN){ P.teacherOK=true; MQ.length=0; nextModal(); openPage('teacher'); } else { sfx.error(); toast(T('tWrong')); } }},{t:T('cancel'),cls:''}]);",
  "   [{t:T('ok'), keep:true, fn:(c)=>{ const v=c.querySelector('#pinIn').value.trim(); if(P.pinBusy) return; P.pinBusy=true; pinCheck(v).then(r=>{ P.pinBusy=false; if(r===true){ P.teacherOK=true; MQ.length=0; nextModal(); openPage('teacher'); } else { sfx.error(); toast(T(r==='wait'?'tWait':r===null?'tNet':'tWrong')); } }); }},{t:T('cancel'),cls:''}]);"
 ]
]""")
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    for kind,old,new in PAIRS:
        if kind=='re':
            s,n=re.subn(old,lambda m:new,s)
        else:
            n=s.count(old); s=s.replace(old,new)
        if n!=1: sys.exit(f'mk_pin: {f}: expected 1 match, got {n}: {old[:70]!r}')
    if re.search(r"TEACHER_PIN:'\d", s): sys.exit(f'mk_pin: {f}: a PIN is still in the page')
    open(f,'w',encoding='utf-8').write(s); print(f,'PIN moved to the server')
