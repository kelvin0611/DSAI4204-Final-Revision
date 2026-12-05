"""DSAI4204 final revision kit builder.
Usage:  cd final/_src && python3 build.py P2-seqarm.html [more pages...]
Reads parts/<page>, wraps it with nav/CSS/JS, writes out/<page> and ../<page>,
and copies every slide screenshot the page uses from ../../../_revision/slides_jpg
into ../img/ (and out/img/ for local preview)."""
import json, re, sys, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent
PAGES = [("index.html", "總覽"), ("P1-arm.html", "P1 ARM"), ("P2-seqarm.html", "P2 Seq ARM"),
         ("P3-tree.html", "P3 Tree"), ("P4-nb-knn-ens.html", "P4 NB·kNN·Ensemble"),
         ("P5-kmeans-hier.html", "P5 k-means·Hier"), ("P6-dbscan.html", "P6 DBSCAN"),
         ("P7-preprocess.html", "P7 Preprocess·FE"), ("P8-dw.html", "P8 DW")]
FOOTER = "DSAI4204 Data Mining &amp; Data Warehousing · Final 溫習包"
SLIDES_SRC = ROOT.parent.parent.parent / "_revision" / "slides_jpg"

CSS = r"""
:root{color-scheme:light;--bg:#F2F4F7;--card:#FFFFFF;--ink:#15202B;--mut:#566273;--line:#D2D9E1;--acc:#BF4A14;--acc2:#0B7472;--soft:#D9EFEE;--ok:#17733A;--okbg:#DCF1E3;--bad:#B42318;--badbg:#FADFDB;--code:#E9EDF2;--warn:#8F6200;--warnbg:#F6EBCB;--blue:#3D4BAA;--bluebg:#E2E6F8;--accbg:#FAE6DA}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-padding-top:56px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 -apple-system,BlinkMacSystemFont,"PingFang HK","Noto Sans HK","Microsoft JhengHei",sans-serif}
nav.top{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--line);display:flex;gap:4px;overflow-x:auto;padding:8px 12px;scrollbar-width:none}
nav.top::-webkit-scrollbar{display:none}
nav.top a{flex:none;text-decoration:none;color:var(--mut);font-size:14px;padding:5px 11px;border-radius:999px;border:1px solid var(--line);white-space:nowrap}
nav.top a.on{background:var(--ink);color:var(--bg);border-color:var(--ink)}
main{max-width:860px;margin:0 auto;padding:20px 16px 80px}
h1{font-size:26px;line-height:1.3;margin:12px 0 4px}h2{font-size:21px;margin:40px 0 10px;padding-top:8px;border-top:2px solid var(--ink)}
h3{font-size:17px;margin:26px 0 8px}h4{font-size:15px;margin:18px 0 6px;color:var(--acc2)}
.sub{color:var(--mut);margin:0 0 16px}
p,li,td,th{overflow-wrap:anywhere}
a{color:var(--acc2)}
code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.88em;background:var(--code);padding:1px 5px;border-radius:4px}
pre{background:var(--code);border:1px solid var(--line);border-radius:8px;padding:12px;overflow-x:auto;font-size:13.5px;line-height:1.55;margin:10px 0;white-space:pre-wrap;overflow-wrap:anywhere}
pre code{background:none;padding:0;font-size:inherit}
.tw{overflow-x:auto;margin:10px 0;-webkit-overflow-scrolling:touch}
table{border-collapse:collapse;width:100%;font-size:14.5px}
th,td{border:1px solid var(--line);padding:6px 9px;text-align:left;vertical-align:top}
th{background:var(--soft);font-weight:600}
td.c,th.c{text-align:center}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:14px 0}
.toc{columns:2;column-gap:20px;font-size:14.5px;padding-left:18px}@media(max-width:560px){.toc{columns:1}}
.tag{display:inline-block;white-space:nowrap;font-size:12px;padding:1px 8px;border-radius:999px;border:1px solid var(--line);color:var(--mut);margin-right:4px;vertical-align:middle}
.t-must{background:var(--badbg);color:var(--bad);border-color:transparent}.t-likely{background:var(--warnbg);color:var(--warn);border-color:transparent}.t-know{background:var(--okbg);color:var(--ok);border-color:transparent}
.tip,.warn,.memo{padding:10px 14px;margin:12px 0;border-left:4px solid}
.tip{background:var(--soft);border-color:var(--acc2)}.warn{background:var(--warnbg);border-color:var(--warn)}.memo{background:var(--okbg);border-color:var(--ok)}
.tip>b:first-child,.warn>b:first-child,.memo>b:first-child{display:block;margin-bottom:2px}
.tip ul,.warn ul,.memo ul{margin:4px 0;padding-left:20px}
.key{background:var(--accbg);border-left:4px solid var(--acc);padding:12px 16px;margin:14px 0}
.key>b:first-child{display:block;color:var(--acc);margin-bottom:4px}
.key ul{margin:4px 0;padding-left:20px}
details.ans{border:1px dashed var(--acc);border-radius:10px;margin:10px 0;background:var(--card)}
details.ans>summary{cursor:pointer;padding:8px 14px;color:var(--acc);font-weight:600;list-style:none}
details.ans>summary::-webkit-details-marker{display:none}
details.ans>summary::before{content:"▸ "}details.ans[open]>summary::before{content:"▾ "}
details.ans>div{padding:0 14px 12px}
.q{font-weight:600;margin-top:18px}
.faq dt{font-weight:600;margin-top:16px}.faq dd{margin:4px 0 0 0;padding-left:12px;border-left:2px solid var(--line)}
.faq dd ul{margin:4px 0;padding-left:18px}
svg{max-width:100%;height:auto;display:block;margin:10px auto}
.katex svg{margin:0;max-width:none}
svg text{fill:var(--ink);font-family:inherit}
svg .ln{stroke:var(--ink);fill:none;stroke-width:1.4}
svg .bx{fill:var(--card);stroke:var(--ink);stroke-width:1.2}
svg .hl{fill:var(--soft);stroke:var(--acc2);stroke-width:1.4}
svg .ac{fill:var(--accbg);stroke:var(--acc);stroke-width:1.4}
svg .gy{fill:#E6E8EC;stroke:#9AA4B1;stroke-width:1.2}
svg .bl{fill:var(--bluebg);stroke:var(--blue);stroke-width:1.4}
svg .wn{fill:var(--warnbg);stroke:var(--warn);stroke-width:1.4}
svg .ok{fill:var(--okbg);stroke:var(--ok);stroke-width:1.4}
svg .small{font-size:11px;fill:var(--mut)}svg .b{font-weight:700}
svg .tacc{fill:var(--acc);font-weight:700}svg .tok{fill:var(--ok);font-weight:700}svg .tbad{fill:var(--bad);font-weight:700}
.done{display:flex;align-items:center;gap:8px;font-size:14px;color:var(--mut);margin:6px 0 0}
.done input{width:18px;height:18px}
.concept{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:6px 16px 12px;margin:18px 0}
.concept>h3{margin-top:14px}
.lab{display:inline-block;font-size:12.5px;font-weight:700;color:#fff;background:var(--acc2);border-radius:6px;padding:1px 8px;margin:14px 0 4px}
.lab.why{background:var(--blue)}.lab.pic{background:var(--warn)}.lab.eg{background:var(--acc)}.lab.trap{background:var(--bad)}.lab.one{background:var(--ink)}
.one{font-weight:600;background:var(--soft);border-radius:8px;padding:6px 10px;margin:6px 0}
figure.fig{margin:14px 0;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px;overflow-x:auto}
figure.fig svg{max-width:420px}
figure.fig figcaption{font-size:13.5px;color:var(--mut);text-align:center;margin-top:6px}
ol.steps{padding-left:0;list-style:none;counter-reset:s}
ol.steps>li{counter-increment:s;position:relative;padding:8px 10px 8px 42px;margin:8px 0;background:var(--card);border:1px solid var(--line);border-radius:10px}
ol.steps>li::before{content:counter(s);position:absolute;left:10px;top:8px;width:22px;height:22px;border-radius:50%;background:var(--acc2);color:#fff;font-size:13px;font-weight:700;text-align:center;line-height:22px}
.fx{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:6px 12px;margin:12px 0;overflow-x:auto;text-align:center}
.katex-display{margin:.4em 0;overflow-x:auto;overflow-y:hidden;padding:4px 0}
.practice{border:1px solid var(--line);border-radius:14px;background:var(--card);padding:14px 16px;margin:16px 0}
.practice .src{font-family:ui-monospace,Menlo,monospace;font-size:12px;color:var(--mut);display:block}
.practice h4{margin-top:6px}
.read{background:var(--bluebg);border-radius:10px;padding:8px 12px;margin:10px 0}
.read>b:first-child{display:block;color:var(--blue)}
.read ul{margin:4px 0;padding-left:20px}
.k3{background:var(--accbg);border-radius:10px;padding:8px 12px;margin:10px 0}
.k3>b:first-child{display:block;color:var(--acc)}
.k3 ul,.k3 ol{margin:4px 0;padding-left:20px}
.eng{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--ink);border-radius:8px;padding:8px 12px;margin:10px 0;font-size:15px}
.eng>b:first-child{display:block;font-size:12.5px;color:var(--mut);letter-spacing:.04em}
.mark{background:var(--okbg);border-radius:10px;padding:8px 12px;margin:10px 0;font-size:14.5px}
.mark>b:first-child{display:block;color:var(--ok)}
.mark ul{margin:4px 0;padding-left:20px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media(max-width:600px){.grid2{grid-template-columns:1fr}}
.prog{display:flex;flex-direction:column;gap:6px}.prog .row{display:flex;justify-content:space-between;gap:10px;font-size:14.5px;border-bottom:1px solid var(--line);padding:4px 0}
/* MCQ */
.mcq{margin:18px 0}
.mcq .bar{position:sticky;top:46px;z-index:5;background:var(--bg);display:flex;justify-content:space-between;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid var(--line);font-size:14px}
.mcq .bar button{font:inherit;font-size:13px;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:8px;padding:3px 10px;cursor:pointer}
.mq{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:12px 0}
.mq .stem{margin-bottom:8px}.mq .stem p{margin:4px 0}
.mq .num{font-size:12px;color:var(--mut)}
.mq .multi{font-size:12px;font-weight:700;color:var(--blue);background:var(--bluebg);border-radius:6px;padding:0 6px;margin-left:6px}
.opt{display:flex;gap:8px;width:100%;text-align:left;font:inherit;font-size:15px;background:var(--bg);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:8px 10px;margin:6px 0;cursor:pointer}
.opt>span:first-child{font-weight:700;color:var(--mut);flex:none}.opt>span:last-child{overflow-wrap:anywhere;min-width:0}
.opt.pick{border-color:var(--blue);background:var(--bluebg)}
.opt.right{background:var(--okbg);border-color:var(--ok)}.opt.wrong{background:var(--badbg);border-color:var(--bad)}.opt.miss{border:2px dashed var(--ok)}
.opt:disabled{cursor:default;opacity:1}
.mq .submit{font:inherit;font-size:13.5px;font-weight:600;border:1px solid var(--blue);background:var(--blue);color:#fff;border-radius:8px;padding:5px 12px;cursor:pointer;margin-top:4px}
.exp{margin-top:8px;padding:8px 12px;border-radius:8px;background:var(--soft);font-size:14.5px;overflow-wrap:anywhere}
.exp .v{font-weight:700}.exp ul{margin:4px 0;padding-left:18px}.exp li{margin:2px 0}
.exp .h{display:block;font-weight:700;color:var(--acc2);margin-top:6px;font-size:13px}
/* fill */
input.blank{font-family:ui-monospace,Menlo,monospace;font-size:13px;background:var(--card);color:var(--ink);border:1px solid var(--acc);border-radius:5px;padding:1px 4px;margin:0 1px;max-width:100%}
input.blank.ok{border-color:var(--ok);background:var(--okbg)}input.blank.bad{border-color:var(--bad);background:var(--badbg)}input.blank.shown{border-style:dashed}
.bn{display:inline-block;min-width:1.35em;text-align:center;font-size:10.5px;font-weight:600;color:var(--card);background:var(--acc);border-radius:999px;margin-right:2px}
.fillbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:8px}
.btn{font:inherit;font-size:13.5px;font-weight:600;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:8px;padding:6px 12px;cursor:pointer}.btn.pri{background:var(--acc);border-color:var(--acc);color:#fff}
.fillmsg{font-size:13.5px;color:var(--mut)}
/* stacked tables on phones */
@media(max-width:600px){table.stack tr:first-child:has(th){display:none}table.stack,table.stack tbody,table.stack tr,table.stack td{display:block;width:100%}
table.stack tr{border:1px solid var(--line);border-radius:10px;margin:0 0 10px;background:var(--card);padding:4px 0}
table.stack td{border:0;border-bottom:1px dashed var(--line);padding:6px 12px}table.stack td:last-child{border-bottom:0}
table.stack td::before{content:attr(data-label);display:block;font-size:12px;font-weight:700;color:var(--acc2)}}
/* screenshots */
details.shot{border:1px solid var(--line);border-radius:10px;background:var(--card);margin:10px 0}
details.shot>summary{cursor:pointer;padding:8px 12px;font-size:14px;color:var(--acc2);font-weight:600;list-style:none}
details.shot>summary::-webkit-details-marker{display:none}
details.shot>summary::before{content:"▸ "}details.shot[open]>summary::before{content:"▾ "}
details.shot>figure{margin:0;padding:0 12px 10px}
details.shot img{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:6px;background:#fff;cursor:zoom-in}
details.shot ul{margin:8px 0 0;padding-left:20px;font-size:14.5px}
details.shot li{margin:3px 0}
details.shot.paper>summary{color:var(--acc)}
#lb{position:fixed;inset:0;z-index:100;background:rgba(10,15,20,.92);display:none;overflow:auto;cursor:zoom-out}
#lb.on{display:block}#lb img{display:block;width:auto;max-width:none;min-width:100%;margin:0 auto}
@media(min-width:900px){#lb img{min-width:0;max-width:96vw;margin:2vh auto}}
#lb .x{position:fixed;top:10px;right:12px;color:#fff;font-size:15px;background:rgba(0,0,0,.5);border-radius:8px;padding:4px 10px}
footer{color:var(--mut);font-size:13px;text-align:center;margin-top:50px}
.nowrap{white-space:nowrap}.mono{font-family:ui-monospace,Menlo,monospace}
"""

JS = r"""
(function(){
var PAGE=document.body.dataset.page;
function ld(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}}
function sv(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function tex(el){if(window.renderMathInElement)renderMathInElement(el,{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\(',right:'\\)',display:false}],throwOnError:false})}
document.querySelectorAll('h2[id]').forEach(function(h){
  var key='done:'+PAGE+':'+h.id;var l=document.createElement('label');l.className='done';
  var c=document.createElement('input');c.type='checkbox';c.checked=!!ld(key,false);
  c.onchange=function(){sv(key,c.checked)};l.appendChild(c);l.appendChild(document.createTextNode('呢部分溫完'));
  h.insertAdjacentElement('afterend',l);
});
// MCQ / T-F / multi-select.  q = {t,s,o,a (int or [ints]),why,ox[],kw,trap,long}
var L='ABCDEFGH';
function same(x,y){if(x.length!==y.length)return false;x=x.slice().sort();y=y.slice().sort();return x.every(function(v,i){return v===y[i]})}
document.querySelectorAll('.mcq').forEach(function(box){
  var id=box.dataset.set, data=JSON.parse(box.querySelector('script').textContent);
  var key='mcq:'+PAGE+':'+id, st=ld(key,{});
  var bar=document.createElement('div');bar.className='bar';
  var sc=document.createElement('span');var rs=document.createElement('button');rs.textContent='重做呢套';
  bar.appendChild(sc);bar.appendChild(rs);box.appendChild(bar);
  function ok(q,ans){return Array.isArray(q.a)?same(q.a,ans||[]):ans===q.a}
  function score(){var a=0,c=0;data.forEach(function(q,i){if(st[i]!==undefined){a++;if(ok(q,st[i]))c++}});
    sc.textContent='答咗 '+a+'/'+data.length+' · 啱 '+c;sv(key,st);sv('mcqsum:'+PAGE+':'+id,{a:a,c:c,n:data.length})}
  data.forEach(function(q,i){
    var multi=Array.isArray(q.a), d=document.createElement('div');d.className='mq';
    d.innerHTML='<div class="num">'+id+(i+1)+(q.t?' · '+q.t:'')+(multi?'<span class="multi">可以揀多過一個</span>':'')+'</div><div class="stem">'+q.s+'</div>';
    var btns=[],pick=[];
    q.o.forEach(function(o,j){var b=document.createElement('button');b.className='opt';
      b.innerHTML='<span>'+L[j]+'</span><span>'+o+'</span>';
      b.onclick=function(){if(multi){var k=pick.indexOf(j);if(k<0)pick.push(j);else pick.splice(k,1);b.classList.toggle('pick')}else{st[i]=j;show();score()}};
      btns.push(b);d.appendChild(b)});
    var sub=null;if(multi){sub=document.createElement('button');sub.className='submit';sub.textContent='提交答案';sub.onclick=function(){st[i]=pick.slice();show();score()};d.appendChild(sub)}
    var ex=document.createElement('div');ex.className='exp';ex.hidden=true;d.appendChild(ex);
    function show(){
      if(st[i]===undefined){pick=[];btns.forEach(function(b){b.disabled=false;b.className='opt'});if(sub)sub.hidden=false;ex.hidden=true;return}
      var ans=st[i], A=multi?q.a:[q.a], U=multi?ans:[ans];
      btns.forEach(function(b,j){b.disabled=true;var inA=A.indexOf(j)>=0,inU=U.indexOf(j)>=0;
        b.className='opt'+(inA&&inU?' right':(inU?' wrong':(inA?(multi?' miss':' right'):'')))});
      if(sub)sub.hidden=true;
      var good=ok(q,ans), lab=A.map(function(x){return L[x]}).join(', ');
      var h=good?'<span class="v" style="color:var(--ok)">答啱！</span>':'<span class="v" style="color:var(--bad)">答錯。</span>';
      if(multi){var p=0;U.forEach(function(x){p+=A.indexOf(x)>=0?1:-1});h+=' <span style="color:var(--mut)">（期中計分法：'+Math.max(0,p)+' / '+A.length+'）</span>'}
      h+='<span class="h">答案：'+lab+'</span>'+(q.why||'');
      if(q.ox){h+='<span class="h">逐個選項</span><ul>'+q.ox.map(function(x,j){return '<li><b>'+L[j]+' '+(A.indexOf(j)>=0?'✓':'✗')+'</b> '+x+'</li>'}).join('')+'</ul>'}
      if(q.kw)h+='<span class="h">關鍵詞</span>'+q.kw;
      if(q.trap)h+='<span class="h">易錯</span>'+q.trap;
      if(q.long)h+='<span class="h">變長題點答</span>'+q.long;
      ex.innerHTML=h;ex.hidden=false;tex(ex)}
    d._show=show;show();box.appendChild(d);
  });
  rs.onclick=function(){st={};box.querySelectorAll('.mq').forEach(function(d){d._show()});score()};
  score();
});
// fill-in blanks
function norm(s){return s.replace(/[“”"]/g,"'").replace(/[‘’]/g,"'").replace(/[⟨〈]/g,'<').replace(/[⟩〉]/g,'>').replace(/\s+/g,'').toLowerCase()}
document.querySelectorAll('input.blank').forEach(function(inp){var alts=inp.dataset.ans.split('§');var w=Math.max.apply(null,alts.map(function(a){return a.length}));inp.style.width=Math.min(Math.max(w,3)+2,30)+'ch';inp.setAttribute('autocomplete','off');inp.setAttribute('spellcheck','false');inp.addEventListener('input',function(){inp.classList.remove('ok','bad','shown')})});
document.querySelectorAll('.fill').forEach(function(box){var inputs=box.querySelectorAll('input.blank');var msg=box.querySelector('.fillmsg');
 box.querySelector('[data-check]').addEventListener('click',function(){var r=0;inputs.forEach(function(inp){var v=norm(inp.value);var ok=inp.dataset.ans.split('§').some(function(a){return norm(a)===v});inp.classList.remove('ok','bad','shown');inp.classList.add(ok?'ok':'bad');if(ok)r++});msg.textContent='答啱 '+r+' / '+inputs.length+(r===inputs.length?'，全對！':'：紅色格再諗下，或者撳「顯示答案」。')});
 box.querySelector('[data-show]').addEventListener('click',function(){inputs.forEach(function(inp){inp.value=inp.dataset.ans.split('§')[0];inp.classList.remove('ok','bad');inp.classList.add('shown')});msg.textContent='已填入答案（虛線格）。'});
 box.querySelector('[data-clear]').addEventListener('click',function(){inputs.forEach(function(inp){inp.value='';inp.classList.remove('ok','bad','shown')});msg.textContent=''})});
// stacked tables on phones: label cells with their column header
document.querySelectorAll('table.stack').forEach(function(t){var hs=[].map.call(t.querySelectorAll('tr:first-child th'),function(h){return h.textContent});
 t.querySelectorAll('tr').forEach(function(r,i){if(i===0)return;[].forEach.call(r.children,function(c,j){if(hs[j])c.setAttribute('data-label',hs[j])})})});
// screenshot lightbox
var lb=document.createElement('div');lb.id='lb';lb.innerHTML='<span class="x">✕ 撳任何位置關閉</span><img alt="">';document.body.appendChild(lb);
lb.onclick=function(){lb.classList.remove('on')};
document.addEventListener('keydown',function(e){if(e.key==='Escape')lb.classList.remove('on')});
document.querySelectorAll('details.shot img').forEach(function(im){im.addEventListener('click',function(){lb.querySelector('img').src=im.src;lb.querySelector('img').alt=im.alt;lb.classList.add('on')})});
// progress panel (index)
var pp=document.getElementById('progress');
if(pp){var pages=JSON.parse(pp.dataset.pages);var html='';
  pages.forEach(function(p){var n=0,m=0,a=0,c=0;
    for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);
      if(k.indexOf('done:'+p[0]+':')===0&&ld(k,false))n++;
      if(k.indexOf('mcqsum:'+p[0]+':')===0){var s=ld(k,{});a+=s.a||0;c+=s.c||0;m+=s.n||0}}
    html+='<div class="row"><a href="'+p[0]+'">'+p[1]+'</a><span>'+(m||n?'溫完 '+n+' 部分 · MC '+a+'/'+m+'（啱 '+c+'）':'未開始')+'</span></div>'});
  pp.innerHTML=html}
})();
"""

def expand(body):
    # $$...$$ on its own line -> boxed display formula
    return re.sub(r'(?m)^\$\$(.+?)\$\$\s*$', lambda m: '<div class="fx">$$' + m.group(1) + '$$</div>', body)

def copy_shots(html):
    for key, page in sorted(set(re.findall(r'src="img/([A-Za-z0-9]+)/(p\d+)\.jpg"', html))):
        s = SLIDES_SRC / key / (page + ".jpg")
        if not s.exists():
            print("  !! missing slide image", s); continue
        for dst_root in (ROOT / "out" / "img", ROOT.parent / "img"):
            d = dst_root / key; d.mkdir(parents=True, exist_ok=True)
            t = d / s.name
            if not t.exists() or t.stat().st_size != s.stat().st_size:
                shutil.copyfile(s, t)

def build(fname):
    body = expand((ROOT / "parts" / fname).read_text())
    title = re.sub('<.*?>', '', re.search(r'<h1>(.*?)</h1>', body).group(1))
    nav = "".join(f'<a href="{f}"{" class=on" if f == fname else ""}>{n}</a>' for f, n in PAGES)
    body = body.replace("{{PAGES}}", json.dumps(PAGES, ensure_ascii=False).replace('"', '&quot;'))
    for blk in re.findall(r'<div class="mcq"[^>]*><script type="application/json">(.*?)</script>', body, re.S):
        json.loads(blk)  # fail loudly on invalid MC JSON
    html = f"""<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>{title}</title><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css"><style>{CSS}</style></head><body data-page="{fname}"><nav class="top">{nav}</nav><main>{body}<footer>{FOOTER}</footer></main><script>{JS}</script><script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script><script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js" onload="renderMathInElement(document.body,{{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'\\\\(',right:'\\\\)',display:false}}],throwOnError:false}})"></script></body></html>"""
    (ROOT / "out").mkdir(exist_ok=True)
    (ROOT / "out" / fname).write_text(html)
    (ROOT.parent / fname).write_text(html)
    copy_shots(html)
    print(fname, len(html), "bytes")

if __name__ == "__main__":
    for f in sys.argv[1:]:
        build(f)
