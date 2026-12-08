/* ---- "more below" button (8 Dec 2026, from the class feedback: "some pages need pulling down to see everything, but they do not slide").
   The class plays on tablets. Several panels hold more than fits (a mission's explanation, the medicine cards, the question cards,
   the follow-up report, the results list) and scroll inside themselves, with nothing on screen saying so, and a finger on a card
   that can be dragged does not scroll its basket. Every such panel now shows a round button in its bottom-right corner while there
   is more to see: a tap moves the panel down by most of a page; at the end it turns into "back to the top". Swiping still works.
   (In the simulated tablet every one of these panels does scroll under a finger, so the report could not be reproduced here; the button
   works by a tap and does not depend on swiping. No -webkit-overflow-scrolling: untested on old iPads inside the scaled stage.) ---- */
(()=>{
  const SEL='#cards,#epiBox,#fSteps,#hsUI .bd,#isim .is-sum .card,#lkUI .op,#mCard,#medrev .acb-bin,#medrev .bag ul,#mnUI .bd,#trayItems,.cqcard,.gcard,.mr-grid,.mr-x,.mr-side,.rpane,.rpanel';
  const st=document.createElement('style'); st.id='scCueCss'; st.textContent=`
.sc-cue{position:fixed;z-index:400;border:0;border-radius:50%;padding:0;background:#3d7bff;color:#fff;font-weight:900;line-height:1;display:flex;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 0 0 3px #fff,0 5px 14px rgba(0,0,0,.4);animation:scCue 1.1s ease-in-out infinite;-webkit-tap-highlight-color:transparent;touch-action:manipulation}
.sc-cue.up{background:#8a86a8;animation:none;opacity:.9}
@keyframes scCue{0%,100%{transform:translateY(-3px)}50%{transform:translateY(4px)}}`;
  document.head.appendChild(st);
  const cues=new Map();   // panel -> button
  const seen=new WeakMap();   // panel -> how many checks in a row it has needed scrolling (cards sliding in make a list look too long for a moment)
  const drop=el=>{ const b=cues.get(el); if(b){ b.remove(); cues.delete(el); } };
  const tick=()=>{
    const stage=document.querySelector('#stage'), vw=innerWidth, vh=innerHeight;
    const k=stage&&stage.offsetWidth?stage.getBoundingClientRect().width/stage.offsetWidth:1, size=Math.round(Math.max(34,Math.min(60,54*k)));
    const live=new Set();
    document.querySelectorAll(SEL).forEach(el=>{
      if(!el.getClientRects().length) return;
      const more=el.scrollHeight-el.clientHeight; if(more<=12||el.clientHeight<=0){ seen.delete(el); return; }
      const oy=getComputedStyle(el).overflowY; if(oy!=='auto'&&oy!=='scroll') return;
      const r=el.getBoundingClientRect(); if(r.width<size*2||r.height<size*1.5||r.bottom<=0||r.top>=vh||r.right<=0||r.left>=vw) return;
      const x=Math.min(vw-2,Math.max(2,r.left+r.width/2)), y=Math.min(vh-2,Math.max(2,r.top+r.height/2)), top=document.elementFromPoint(x,y);
      if(!top||!(el.contains(top)||top.classList.contains('sc-cue'))) return;          // something else is in front of this panel
      const n=(seen.get(el)||0)+1; seen.set(el,n); if(n<3&&!cues.has(el)) return;       // only after about a second
      let b=cues.get(el);
      if(!b){ b=document.createElement('button'); b.type='button'; b.className='sc-cue'; document.body.appendChild(b); cues.set(el,b);
        b.addEventListener('click',e=>{ e.stopPropagation(); const end=el.scrollTop+el.clientHeight>=el.scrollHeight-6;
          el.scrollTo({top:end?0:el.scrollTop+Math.max(80,el.clientHeight*.75), behavior:'smooth'}); setTimeout(tick,350); }); }
      const end=el.scrollTop+el.clientHeight>=el.scrollHeight-6;
      b.classList.toggle('up',end); b.textContent=end?'▲':'▼'; b.setAttribute('aria-label',end?'top':'more');
      b.style.width=b.style.height=size+'px'; b.style.fontSize=Math.round(size*.46)+'px';
      b.style.left=Math.round(Math.min(vw,r.right)-size-8*k-4)+'px'; b.style.top=Math.round(Math.min(vh,r.bottom)-size-8*k-4)+'px';
      live.add(el);
    });
    [...cues.keys()].forEach(el=>{ if(!live.has(el)) drop(el); });
  };
  setInterval(tick,350);
  document.addEventListener('scroll',()=>requestAnimationFrame(tick),true);
  addEventListener('resize',tick);
})();
