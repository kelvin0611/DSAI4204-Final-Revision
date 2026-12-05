"""Render out/<page> at 390 / 820 / 1280 px with local KaTeX; report overflow, KaTeX errors/warnings, JS errors.
Also opens every <details>, answers every MC and presses every fill 'show answer' to render all states."""
import sys, os
from playwright.sync_api import sync_playwright
NM = '/opt/npm-tools/node_modules/katex/dist/'
kx = open(NM + 'katex.min.js').read(); ar = open(NM + 'contrib/auto-render.min.js').read(); css = open(NM + 'katex.min.css').read()
bad = False
with sync_playwright() as p:
    b = p.chromium.launch()
    for f in sys.argv[1:]:
        for w in (390, 820, 1280):
            pg = b.new_page(viewport={'width': w, 'height': 900})
            def route(r):
                u = r.request.url
                if 'katex.min.js' in u: r.fulfill(body=kx, content_type='application/javascript')
                elif 'auto-render' in u: r.fulfill(body=ar, content_type='application/javascript')
                elif 'katex.min.css' in u: r.fulfill(body=css, content_type='text/css')
                elif u.startswith('file:'): r.continue_()
                else: r.abort()
            pg.route('**/*', route); errs = []; warns = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: (warns if m.type in ('warning', 'error') else []).append(m.text))
            pg.goto('file://' + os.path.abspath('out/' + f)); pg.wait_for_timeout(900)
            pg.evaluate("""()=>{document.querySelectorAll('details').forEach(d=>d.open=true);
              document.querySelectorAll('.mq').forEach(q=>{const o=q.querySelector('.opt');o.click();const s=q.querySelector('.submit');if(s)s.click()});
              document.querySelectorAll('.fill [data-show]').forEach(x=>x.click())}""")
            pg.wait_for_timeout(500)
            r = pg.evaluate("""()=>{const W=document.documentElement.clientWidth;const over=[];
              document.querySelectorAll('main *').forEach(e=>{const R=e.getBoundingClientRect();
                if(R.right>W+1 && !e.closest('.tw,.katex-display,.katex-mathml,pre,.fx,figure.fig,#lb,nav') ) over.push(e.tagName+'.'+e.className+':'+(e.textContent||'').slice(0,40))});
              return {sw:document.documentElement.scrollWidth,cw:W,over:over.slice(0,8),nover:over.length,
                ke:document.querySelectorAll('.katex-error').length,kx:document.querySelectorAll('.katex').length,
                raw:[...document.querySelectorAll('main p,main li,main td,.exp')].filter(e=>/\\\\\\(|\\$\\$/.test(e.textContent)).length}}""")
            ww = [x for x in warns if 'Failed to load resource' not in x]
            flag = r['sw'] > r['cw'] or r['nover'] or r['ke'] or errs or ww or r['raw']
            bad = bad or flag
            print(f"{f} @{w}: scrollW={r['sw']} clientW={r['cw']} overflowEls={r['nover']} katex={r['kx']} katexErr={r['ke']} rawTeX={r['raw']} jsErr={errs[:3]} warn={ww[:3]}", ('<-- CHECK ' + str(r['over'])) if flag else 'OK')
            pg.close()
    b.close()
print('PROBLEMS' if bad else 'ALL CHECKS OK')
