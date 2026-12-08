"""Case D changes of 8 Dec 2026 (from the class data, 111 games):
1. inhaler order game: the breathe-out card says "before the dose"; breathing out after the hold is not "into the mouthpiece"
2. red basket (mission 1/4): Clarinase is neither required nor an error and always carries its note
3. rank S no longer needs "no hints" (the super magnifier)
4. a "more below" button on panels that scroll inside themselves (the class plays on tablets)
Run with the test server on 8100 (site_t).  usage: python3 d_dec8_test.py OUT_DIR"""
import os, time, sys, json
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/opt/pw-browsers')
from playwright.sync_api import sync_playwright
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'; os.makedirs(OUT, exist_ok=True)
fails = []
def check(n, c, x=''):
    print(('PASS ' if c else 'FAIL ') + n, '' if c else x); (None if c else fails.append(n))
VP = {'desk': dict(viewport={'width': 1440, 'height': 810}), 'phone': dict(viewport={'width': 844, 'height': 390}, device_scale_factor=2, has_touch=True, is_mobile=True),
      'tab': dict(viewport={'width': 1180, 'height': 820}, has_touch=True, is_mobile=True), 'tabup': dict(viewport={'width': 820, 'height': 1180}, has_touch=True, is_mobile=True)}
with sync_playwright() as p:
    b = p.chromium.launch()
    def page(lang, vp='desk'):
        pg = b.new_page(**VP[vp]); pg._errs = []; pg.on('pageerror', lambda e: pg._errs.append(str(e))); pg.route('**/*fonts.g*/**', lambda r: r.abort())
        pg.goto(f'http://localhost:8100/case-d/?lang={lang}'); time.sleep(2.5); pg.evaluate("()=>document.querySelector('#title').classList.add('hidden')"); return pg
    # ---- 1. order game
    def order(dev, seq, lang='th', vp='desk', shot=None):
        pg = page(lang, vp); pg.evaluate("(d)=>{ window.__r=null; inhSim(d).then(r=>window.__r=r); }", dev); time.sleep(1.0)
        if shot: pg.screenshot(path=f'{OUT}/{shot}_pick.png')
        for k in seq: pg.click(f'#ioPool .io-card[data-k="{k}"]'); time.sleep(0.08)
        pg.click('#ioGo'); time.sleep(0.4); pg.click('#ioSkip'); t0 = time.time()
        while time.time() - t0 < 40 and not pg.locator('.is-sum').count(): time.sleep(0.2)
        if shot: pg.screenshot(path=f'{OUT}/{shot}_sum.png')
        card = pg.inner_text('.is-sum .card'); pg.click('#simCont'); time.sleep(0.5); r = pg.evaluate("()=>window.__r"); e = pg._errs; pg.close(); return r, card, e
    LBL = {'zh': '吸藥前：離開吸嘴，把氣吐乾淨', 'en': 'Before the dose: breathe out fully', 'th': 'ก่อนสูดยา: หายใจออกให้สุด'}
    for lang in ('zh', 'en', 'th'):
        for dev in ('mdi', 'spacer', 'resp'):
            pg = page(lang, 'phone'); pg.evaluate("(d)=>{ inhSim(d); }", dev); time.sleep(1.0)
            t = pg.inner_text('#ioPool .io-card[data-k="out"]'); fit = pg.evaluate("()=>[...document.querySelectorAll('#ioPool .io-card')].every(c=>{ const r=c.getBoundingClientRect(), h=document.querySelector('#isim').getBoundingClientRect(); return c.scrollHeight<=c.clientHeight+2&&c.scrollWidth<=c.clientWidth+2&&r.bottom<=h.bottom+1&&r.right<=h.right+1; })")
            if dev == 'mdi' or lang == 'en': pg.screenshot(path=f'{OUT}/out_card_{lang}_{dev}_phone.png')
            check(f'{lang} {dev}: the breathe-out card says "before the dose" and every card still fits (phone)', LBL[lang] in t and fit, (t, fit)); pg.close()
    for dev, seq in (('mdi', ['shake', 'cap', 'mouth', 'pressin', 'hold', 'out', 'recap']), ('spacer', ['shake', 'cap', 'attach', 'mouth', 'press', 'in', 'hold', 'out'])):
        r, card, e = order(dev, seq, shot=f'out_last_{dev}' if dev == 'mdi' else None)
        check(f'{dev}: breathing out placed after the hold → only "did not breathe out first" (not "into the mouthpiece"), 7/8', r and r['errs'] == ['noOut'] and r['score']['pts'] == 7 and 'ไม่ได้หายใจออกก่อน' in card and 'ใส่ปากกระบอก' not in card and not e, (r, card[:200], e))
    r, card, e = order('mdi', ['shake', 'cap', 'mouth', 'out', 'pressin', 'hold', 'recap'])
    check('mdi: breathing out with the inhaler already in the mouth, before the dose → still "into the mouthpiece"', r and 'outIn' in r['errs'] and not e, (r, e))
    r, card, e = order('resp', ['turn', 'open', 'mouth', 'pressin', 'hold', 'out', 'close'])
    check('resp: breathing out after the hold → only "did not breathe out first"', r and r['errs'] == ['noOut'] and not e, (r, e))
    for dev in ('mdi', 'spacer', 'resp'):
        pg = page('th'); v = pg.evaluate("(d)=>ORD_VALID[d][0]", dev); pg.close(); r, card, e = order(dev, v)
        check(f'{dev}: the correct order is still 8/8 with no errors', r and r['ok'] and r['score']['pts'] == 8 and not r['errs'] and not e, (r, e))
    # ---- 2. red basket
    def basket(ids, lang='th', vp='desk', shot=None):
        pg = page(lang, vp); pg.evaluate("()=>{ window.__r=null; acbSortUI(MISSIONS[0],0,MISSIONS.length).then(r=>window.__r=r); }"); time.sleep(0.8)
        for i in ids: pg.click(f'#acbTray .acard[data-d="{i}"]'); time.sleep(0.1)
        pg.click('#mrOk'); time.sleep(0.6)
        cls = pg.evaluate("()=>Object.fromEntries([...document.querySelectorAll('#medrev .acard')].map(c=>[c.dataset.d,[...c.classList].filter(x=>x!=='acard').join(' ')]))")
        why = pg.evaluate("()=>{ const c=document.querySelector('#medrev .acard[data-d=clarinase] .awhy'); return c?c.textContent:''; }")
        fit = pg.evaluate("()=>{ const h=document.querySelector('#stage').getBoundingClientRect(); return [...document.querySelectorAll('#medrev .acard, #medrev #mrOk')].filter(c=>c.getClientRects().length).map(c=>{ const r=c.getBoundingClientRect(); let s=null; for(let e=c.parentElement;e;e=e.parentElement){ const oy=getComputedStyle(e).overflowY; if((oy==='auto'||oy==='scroll')&&e.scrollHeight>e.clientHeight+4){ s=e; break; } } return [c.dataset.d||c.id, Math.round(r.bottom-h.bottom), s?(s.className||s.id):'']; }); }")
        if shot: pg.screenshot(path=f'{OUT}/{shot}.png')
        r = pg.evaluate("()=>window.__r"); e = pg._errs; pg.close(); return r, cls, why, fit, e
    r, cls, why, fit, e = basket(['benamine', 'peace', 'clarinase'], shot='basket_3_th')
    check('basket: Benamine + Peace + Clarinase → perfect, Clarinase is a note (not an error) and says why', r and r['perfect'] and not r['extra'] and cls['clarinase'] == 'note' and 'ไม่นับผิด' in why and 'pseudoephedrine' in why and not e, (r, cls, why, e))
    r, cls, why, fit, e = basket(['benamine', 'peace'])
    check('basket: Benamine + Peace → perfect; the Clarinase and Spiolto notes are shown anyway', r and r['perfect'] and cls['clarinase'] == 'note' and cls['spiolto'] == 'note' and why and not e, (r, cls, e))
    r, cls, why, fit, e = basket(['clarinase', 'peace'])
    check('basket: Clarinase + Peace → not perfect (Benamine missed), partial', r and not r['perfect'] and r['partial'] and r['missed'] == ['benamine'] and cls['benamine'] == 'miss' and not e, (r, cls, e))
    r, cls, why, fit, e = basket(['clarinase'])
    check('basket: Clarinase alone → not perfect and not partial (both missed)', r and not r['perfect'] and not r['partial'] and len(r['missed']) == 2 and not e, (r, e))
    r, cls, why, fit, e = basket(['benamine', 'peace', 'mopride', 'amtrel'])
    check('basket: a medicine that is not anticholinergic is still an error', r and not r['perfect'] and r['extra'] == ['mopride', 'amtrel'] and cls['mopride'] == 'bad' and not e, (r, cls, e))
    for lang in ('zh', 'en', 'th'):
        for vp in ('desk', 'phone', 'tab', 'tabup'):
            r, cls, why, fit, e = basket(['benamine', 'peace', 'clarinase', 'spiolto', 'mopride'], lang, vp, shot=f'basket_all_{lang}_{vp}')
            bad = [f for f in fit if f[1] > 2 and not f[2]]
            check(f'basket {lang} {vp}: with every note showing, nothing is cut off without a way to scroll', not bad and not e, (fit, e))
    # ---- 2b. the good ending names the mission's two medicines
    pg = page('th'); t = pg.evaluate("()=>document.documentElement.innerHTML")
    check('ending: the good "urine" ending stops Benamine and Peace (and Clarinase)', 'หยุด Benamine กับ Peace แล้ว Clarinase ที่ซื้อเองก็เลิกด้วย' in t and 'Benamine and Peace were stopped, the self-paid Clarinase too' in t and 'Benamine 和鼻福錠（Peace）停了，自費的 Clarinase 也不吃了' in t and 'หยุด Clarinase ที่ซื้อเองกับ Benamine แล้ว' not in t)
    # ---- 3. rank S without the "no hints" condition
    g = pg.evaluate("""()=>{ const S=window.__PD__.S; PROBLEMS.forEach(p=>S.found[p.id]={t:1,ch:1}); S.finalCov=[true,true,true,true,true]; S.trust=7; S.mr.perfect=MISSIONS.length; S.timeout=null; S.visit=20;
      Object.keys(S.myths||{}).forEach(k=>S.myths[k]=0); const alive=mythsAlive().length; S.hints=0; const a=rankGate(); S.hints=2; const b=rankGate(); S.hints=0; computeScore(); const sc0=S.score; S.hints=2; computeScore(); const sc2=S.score;
      return {alive, a:a.gate, b:b.gate, keys:b.list.map(x=>x[0]), d:sc0-sc2, saved:S.gate.list.map(x=>x.k)}; }""")
    check('rank: with everything else right, two uses of the super magnifier still give S; "no hints" is not in the list; each use still costs 80 points', g['alive'] == 0 and g['a'] == 'S' and g['b'] == 'S' and 'g_hints' not in g['keys'] and len(g['keys']) == 6 and g['d'] == 160 and 'g_hints' not in g['saved'], g)
    check('no script errors', not pg._errs, pg._errs); pg.close()
    # ---- 4. "more below" button
    def swipe(pg, x, y, dist):
        cdp = pg.context.new_cdp_session(pg); cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y}]})
        for i in range(1, 11): cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y - dist * i / 10}]}); time.sleep(0.02)
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []}); cdp.detach(); time.sleep(0.4)
    for vp in ('tab', 'phone', 'desk'):
        pg = page('zh', vp); time.sleep(0.6)
        check(f'cue {vp}: no button while nothing needs scrolling (title page hidden, empty stage)', pg.locator('.sc-cue').count() == 0, pg.locator('.sc-cue').count())
        pg.evaluate("""()=>{ const d=document.createElement('div'); d.id='tHost'; d.style.cssText='position:absolute;left:1000px;top:150px;width:420px;height:560px;z-index:50'; d.className='mr-side mr-res ok';
          d.innerHTML='<div class="mr-v">OK</div><div class="mr-x"><b>why</b>'+Array.from({length:14},(_,i)=>'<p>第 '+(i+1)+' 段：說明文字說明文字說明文字說明文字說明文字說明文字。</p>').join('')+'</div><button class="gbtn" id="mrNext">next</button>'; document.querySelector('#stage').appendChild(d); }"""); time.sleep(1.8)
        g = pg.evaluate("()=>{ const c=document.querySelector('.sc-cue'), x=document.querySelector('#tHost .mr-x'); if(!c) return null; const a=c.getBoundingClientRect(), b=x.getBoundingClientRect(), n=document.querySelector('#tHost #mrNext').getBoundingClientRect(); return {t:c.textContent, in:a.left>=b.left&&a.right<=b.right+1&&a.top>=b.top&&a.bottom<=b.bottom+1, clearNext:a.bottom<=n.top+1, w:Math.round(a.width), more:x.scrollHeight-x.clientHeight}; }")
        check(f'cue {vp}: a long explanation shows the ▼ button inside its own panel, clear of the Next button, big enough for a finger', g and g['t'] == '▼' and g['in'] and g['clearNext'] and g['w'] >= 34 and g['more'] > 100, g)
        pg.screenshot(path=f'{OUT}/cue_{vp}.png')
        tops = []
        for _ in range(12):
            if pg.evaluate("()=>document.querySelector('.sc-cue').textContent") == '▲': break
            (pg.tap('.sc-cue', force=True) if vp != 'desk' else pg.click('.sc-cue', force=True)); time.sleep(0.8); tops.append(pg.evaluate("()=>Math.round(document.querySelector('#tHost .mr-x').scrollTop)"))
        end = pg.evaluate("()=>{ const x=document.querySelector('#tHost .mr-x'); return {end:x.scrollTop+x.clientHeight>=x.scrollHeight-6, t:document.querySelector('.sc-cue').textContent}; }")
        check(f'cue {vp}: tapping ▼ pages down to the end ({len(tops)} taps), then the button is ▲', tops and tops == sorted(tops) and tops[0] > 50 and end['end'] and end['t'] == '▲', (tops, end))
        (pg.tap('.sc-cue', force=True) if vp != 'desk' else pg.click('.sc-cue', force=True)); time.sleep(0.9)
        check(f'cue {vp}: ▲ goes back to the top', pg.evaluate("()=>document.querySelector('#tHost .mr-x').scrollTop") < 3 and pg.evaluate("()=>document.querySelector('.sc-cue').textContent") == '▼')
        if vp != 'desk':
            r = pg.evaluate("()=>{ const r=document.querySelector('#tHost .mr-x').getBoundingClientRect(); return [r.left+r.width/2, r.top+r.height*.6]; }"); swipe(pg, r[0], r[1], 120)
            check(f'cue {vp}: a finger swipe still scrolls the panel', pg.evaluate("()=>document.querySelector('#tHost .mr-x').scrollTop") > 40, pg.evaluate("()=>document.querySelector('#tHost .mr-x').scrollTop"))
        pg.evaluate("()=>{ const m=document.createElement('div'); m.id='tCover'; m.style.cssText='position:absolute;inset:0;z-index:90;background:rgba(0,0,0,.5)'; document.querySelector('#stage').appendChild(m); }"); time.sleep(0.8)
        check(f'cue {vp}: the button goes away while something else covers the panel', pg.locator('.sc-cue').count() == 0)
        pg.evaluate("()=>{ document.querySelector('#tCover').remove(); document.querySelector('#tHost').remove(); }"); time.sleep(0.8)
        check(f'cue {vp}: and when the panel closes', pg.locator('.sc-cue').count() == 0 and not pg._errs, pg._errs); pg.close()
    b.close()
print('\nFAILS:', fails if fails else 'none')
