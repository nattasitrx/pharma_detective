/* ---- language layer: Thai is the source text; in any other language every Thai text node is swapped on the fly ---- */
const I18=(()=>{ const ALL=__DICTS__, TH=/[฀-๿]/, LANGS=['th','zh','en','ja'];
  let lang='th'; try{ const q=new URLSearchParams(location.search).get('lang'), nv=(navigator.language||'').toLowerCase(); lang=q||localStorage.getItem('lee4lang')||(/^zh/.test(nv)?'zh':/^ja/.test(nv)?'ja':'th'); }catch(e){}
  if(!LANGS.includes(lang)) lang='th';
  const D=ALL[lang]||{map:{},ctx:{}}, M=D.map, CTX=D.ctx;
  const RX={
   zh:{snd:'聲音：', calm:'減少畫面晃動：', lock:n=>'玩完前一天，第 '+n+' 天才會開啟', mins:(n,x)=>'這一天大約 '+n+' 分鐘'+(x?' · 中途可以休息，回來再接著玩':''),
       start:(n,x)=>'開始第 '+n+' 天 · '+x, cont:n=>'從上次停下的地方繼續 · 第 '+n+' 天', go:n=>'前往第 '+n+' 天', step:(a,b)=>'第 '+a+' 步 / 共 '+b+' 步', pill:x=>'吞下第'+x+'顆', drawer:'藥抽屜：',
       html:'zh-Hant', font:'family=LXGW+WenKai+TC&family=Noto+Serif+TC:wght@400;600'},
   en:{snd:'Sound: ', calm:'Reduce motion: ', lock:n=>'Day '+n+' opens when you finish the day before', mins:(n,x)=>'This day takes about '+n+' minutes'+(x?' · you can stop and come back':''),
       start:(n,x)=>'Start Day '+n+' · '+x, cont:n=>'Continue Day '+n+' where you left off', go:n=>'Go to Day '+n, step:(a,b)=>'Step '+a+' of '+b, pill:x=>'Swallow pill '+x.toLowerCase(), drawer:'Medicine drawer: ',
       html:'en', font:''},
   ja:{snd:'音：', calm:'画面の動きを減らす：', lock:n=>n+'日目は、前の日を終えると開きます', mins:(n,x)=>'この日は約'+n+'分'+(x?' · 途中で休んで、あとから続けられます':''),
       start:(n,x)=>n+'日目を始める · '+x, cont:n=>'前回の続きから · '+n+'日目', go:n=>n+'日目へ', step:(a,b)=>a+'歩目 / '+b+'歩', pill:x=>x+'錠目を飲みこむ', drawer:'薬の引き出し：',
       html:'ja', font:'family=Klee+One:wght@400;600&family=Noto+Serif+JP:wght@400;600'} }[lang];
  const R=RX?[
    [/^เสียง: (.+)$/, m=>RX.snd+tr(m[1])], [/^ลดการเคลื่อนไหว: (.+)$/, m=>RX.calm+tr(m[1])],
    [/^วันที่ (\d+) จะเปิดเมื่อเล่นวันก่อนหน้าจบ$/, m=>RX.lock(m[1])], [/^วันนี้ใช้เวลาราว (\d+) นาที(.*)$/, m=>RX.mins(m[1],m[2])],
    [/^เริ่มวันที่ (\d+) · (.+)$/, m=>RX.start(m[1],tr(m[2]))], [/^เล่นต่อ วันที่ (\d+) จากที่ค้างไว้$/, m=>RX.cont(m[1])],
    [/^ไปวันที่ (\d+)$/, m=>RX.go(m[1])], [/^ก้าวที่ (\d+) จาก (\d+)$/, m=>RX.step(m[1],m[2])],
    [/^กลืนเม็ดที่(.+)$/, m=>RX.pill(tr(m[1]))], [/^ลิ้นชักยา: (.+)$/, m=>RX.drawer+tr(m[1])],
    [/^(.+?) · (.+)$/, m=>tr(m[1])+' · '+tr(m[2])] ]:[];
  function tr(s){ if(!TH.test(s)) return s; if(M[s]!=null) return M[s]; for(const [re,f] of R){ const m=re.exec(s); if(m) return f(m); } (window.__miss=window.__miss||[]).push(s); return s; }
  function node(n){ const s=n.nodeValue; if(!s||!TH.test(s)) return; const p=n.parentElement; if(p&&p.closest('[data-nt],script,style')) return; const k=s.trim(); let z=null;
    if(p) for(const sel in CTX){ if(CTX[sel][k]!=null&&p.closest(sel)){ z=CTX[sel][k]; break; } }
    if(z==null) z=tr(k); if(z!==k) n.nodeValue=s.replace(k,z); }
  function walk(el){ if(el.nodeType===3){ node(el); return; } if(el.nodeType!==1) return; const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT); let n; const a=[]; while(n=w.nextNode()) a.push(n); a.forEach(node); }
  if(lang!=='th'){ const h=document.documentElement; h.lang=RX.html; h.classList.add(lang); document.title=M['สี่ชั้นของลุงหลี่'];
    if(RX.font){ const l=document.createElement('link'); l.rel='stylesheet'; l.href='https://fonts.googleapis.com/css2?'+RX.font+'&display=swap'; document.head.appendChild(l); }
    walk(document.body);
    new MutationObserver(ms=>{ for(const m of ms){ if(m.type==='characterData') node(m.target); else m.addedNodes.forEach(walk); } }).observe(document.body,{childList:true,subtree:true,characterData:true}); }
  document.querySelectorAll('#langs button').forEach(b=>{ const l=b.dataset.l; b.classList.toggle('on',l===lang); b.onclick=()=>{ if(l===lang) return; try{ localStorage.setItem('lee4lang',l); }catch(e){} const u=new URL(location.href); u.searchParams.delete('lang'); location.replace(u.href); }; });
  return {lang,tr}; })();
