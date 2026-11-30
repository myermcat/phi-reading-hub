"""Practice sets for exam 2: one page per week, split into parts, with short answers.

Differences from the exam 1 builder, all of them things she asked for:
  - a week is one page, cut into parts with a visible break at each chapter
  - short-answer questions alongside the multiple choice, with a model answer and a
    self-mark that feeds the score
  - every question carries its source. "reading" means it was written from the chapter
    before the lecture happened. "lecture" means it came from her posted notes afterwards.
"""
import os, re, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from hint_terms import GLOSS

LETTERS = "ABCD"
_TERMKEYS = sorted(GLOSS, key=len, reverse=True)

def hint_block(topic, stem, opts, hint):
    text = topic + " " + stem + " " + " ".join(t for t, _ in (opts or []))
    plain = re.sub(r"<[^>]+>", " ", text).lower()
    rows, taken = [], []
    for k in _TERMKEYS:
        if k not in plain:
            continue
        label, gloss = GLOSS[k]
        if label in taken:
            continue
        taken.append(label); rows.append((label, gloss))
    out = ""
    if rows:
        out += '<ul class="terms">' + "".join('<li><b>%s</b>: %s</li>' % r for r in rows) + "</ul>"
    return out + '<p class="nudge">%s</p>' % hint

def balance(items, key):
    """Spread the right answer over A to D, deterministically, so B is not a free guess."""
    mcq = [i for i, it in enumerate(items) if it[1] == "mcq"]
    targets = [n % 4 for n in range(len(mcq))]
    random.Random(key).shuffle(targets)
    items = list(items)
    for idx, t in zip(mcq, targets):
        part, kind, topic, stem, opts, a, hint, src = items[idx]
        k = (t - (a - 1)) % 4
        items[idx] = (part, kind, topic, stem, opts[-k:] + opts[:-k] if k else opts, t + 1, hint, src)
    return items

SRC = {"reading": ("from the reading", "r"), "lecture": ("from the lecture", "l")}

HINT_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/></svg>')
MODEL_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
             '<path d="M4 4h16v12H5.2L4 17.5z"/></svg>')

import hashlib, json

def qkey(topic):
    """Stable per-question key: the topic line, hashed. Survives a stem rewrite,
    an insertion anywhere in the set, and a reordering."""
    return hashlib.sha1(topic.encode("utf-8")).hexdigest()[:8]

def render(items, parts):
    out, n, seen = [], 0, set()
    for part, kind, topic, stem, opts, a, hint, src in items:
        if part not in seen:
            seen.add(part)
            pid, label, title, note = next(p for p in parts if p[0] == part)
            out.append('<li class="pbreak" id="part-%s"><div class="pb"><div class="k">%s</div>'
                       '<h2>%s</h2><p>%s</p></div></li>' % (pid, label, title, note))
        n += 1
        tag, cls = SRC[src]
        topline = '<p class="topic">%s <span class="src-tag %s">%s</span></p>' % (topic, cls, tag)
        if kind == "mcq":
            o = "".join(
                '<li><button type="button" class="opt"><span class="lt">%s</span><span>%s</span>'
                '</button><p class="why">%s</p></li>' % (LETTERS[k], t, w)
                for k, (t, w) in enumerate(opts))
            out.append(
                '<li class="q" id="q%d" data-k="%s" data-part="%s" data-a="%d">%s'
                '<p class="stem"><span class="n">%d</span> %s</p><ol class="opts">%s</ol>'
                '<div class="tools"><button type="button" class="tool t-hint">%sHint</button>'
                '<button type="button" class="tool t-clear">Clear</button></div>'
                '<div class="panel hint">%s</div><div class="verdict"></div></li>'
                % (n, qkey(topic), part, a, topline, n, stem, o, HINT_SVG,
                   hint_block(topic, stem, opts, hint)))
        else:
            out.append(
                '<li class="q sa" id="q%d" data-k="%s" data-part="%s">%s'
                '<p class="stem"><span class="n">%d</span> %s</p>'
                '<p class="write">Write your answer out before you open anything. '
                'Reading a model answer you have not attempted teaches almost nothing.</p>'
                '<div class="tools"><button type="button" class="tool t-hint">%sHint</button>'
                '<button type="button" class="tool t-model">%sModel answer</button>'
                '<button type="button" class="tool t-clear">Clear</button></div>'
                '<div class="panel hint">%s</div><div class="panel model">%s</div>'
                '<div class="mark"><span class="q2">Compare it with yours.</span>'
                '<button type="button" class="mk" data-v="1">I had the core of it</button>'
                '<button type="button" class="mk" data-v="0">I missed things</button></div></li>'
                % (n, qkey(topic), part, topline, n, stem, HINT_SVG, MODEL_SVG,
                   hint_block(topic, stem, None, hint), opts))
    return "".join(out)

CSS = """
  :root{--paper:#EDEFEC;--surface:#F6F7F4;--sunk:#E3E6E1;--ink:#191D1A;--ink-soft:#414944;
    --muted:#6E766F;--rule:#D2D8D1;--rule-soft:#E1E5DF;--accent:#1F6B57;--accent-wash:#CFE3DA;
    --good:#1F6B57;--good-wash:#D6E9E0;--bad:#9B2C2C;--bad-wash:#F2DCDC;--hot:#8E6318;--hot-wash:#F0E4CB;
    --display:"Newsreader",Georgia,serif;--body:"Source Sans 3",-apple-system,"Segoe UI",sans-serif;
    --mono:"IBM Plex Mono","SF Mono",Menlo,monospace;color-scheme:light}
  @media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
    --paper:#141815;--surface:#1B201D;--sunk:#10130F;--ink:#E4E8E3;--ink-soft:#B4BCB6;--muted:#8B948D;
    --rule:#2C332E;--rule-soft:#232925;--accent:#64BFA1;--accent-wash:#214136;--good:#64BFA1;
    --good-wash:#1E3A30;--bad:#E08080;--bad-wash:#3B2222;--hot:#D9A957;--hot-wash:#352C1C;color-scheme:dark}}
  :root[data-theme="dark"]{--paper:#141815;--surface:#1B201D;--sunk:#10130F;--ink:#E4E8E3;
    --ink-soft:#B4BCB6;--muted:#8B948D;--rule:#2C332E;--rule-soft:#232925;--accent:#64BFA1;
    --accent-wash:#214136;--good:#64BFA1;--good-wash:#1E3A30;--bad:#E08080;--bad-wash:#3B2222;
    --hot:#D9A957;--hot-wash:#352C1C;color-scheme:dark}
  *{box-sizing:border-box}
  body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--body);font-size:17px;
       line-height:1.55;-webkit-font-smoothing:antialiased;padding-bottom:72px}
  .shell{max-width:1120px;margin:0 auto;padding:32px 24px 80px;display:grid;gap:30px}
  @media (min-width:1040px){.shell{grid-template-columns:166px minmax(0,1fr);gap:40px;align-items:start}}
  .wrap{display:flex;flex-direction:column;gap:26px;min-width:0}
  a{color:var(--accent)}
  .site{position:sticky;top:0;z-index:70;background:var(--paper);border-bottom:1px solid var(--rule)}
  .site .in{max-width:1120px;margin:0 auto;padding:0 24px;height:50px;display:flex;align-items:center;
            justify-content:space-between;gap:14px}
  .site a,.site .cur{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase}
  .site a{text-decoration:none;color:var(--accent)}
  .site .cur{color:var(--muted)}
  .eyebrow{font-family:var(--mono);font-size:11.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted)}
  h1{font-family:var(--display);font-weight:600;font-size:clamp(31px,5.2vw,44px);line-height:1.07;
     letter-spacing:-.015em;margin:10px 0 0;text-wrap:balance}
  .standfirst{font-family:var(--display);font-size:clamp(17px,2.3vw,19.5px);line-height:1.5;
              color:var(--ink-soft);max-width:60ch;margin:13px 0 0}
  p{margin:0;max-width:74ch}
  .when{background:var(--hot-wash);border-left:3px solid var(--hot);padding:13px 17px;font-size:15.5px;
        color:var(--ink-soft);display:flex;flex-direction:column;gap:6px}
  .when b{color:var(--ink)}

  ol.quiz{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:1px;background:var(--rule)}
  li.q{background:var(--surface);padding:21px 22px 17px;display:flex;flex-direction:column;gap:13px;
       border-left:3px solid transparent;scroll-margin-top:64px}
  li.q.ok{border-left-color:var(--good)} li.q.no{border-left-color:var(--bad)}
  li.pbreak{background:var(--paper);padding:0;scroll-margin-top:64px}
  .pb{background:var(--accent);color:var(--paper);padding:15px 22px;display:flex;flex-direction:column;gap:4px}
  .pb .k{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;opacity:.82}
  .pb h2{margin:0;font-family:var(--display);font-size:23px;font-weight:600;line-height:1.15}
  .pb p{font-size:14.5px;opacity:.88;max-width:72ch}
  .topic{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);
         display:flex;gap:9px;align-items:baseline;flex-wrap:wrap}
  .src-tag{border:1px solid var(--rule);padding:1px 6px;letter-spacing:.07em}
  .src-tag.r{color:var(--muted)} .src-tag.l{color:var(--hot);border-color:var(--hot)}
  .stem{font-size:18px;line-height:1.45;max-width:68ch}
  .stem .n{font-family:var(--mono);font-size:12px;color:var(--accent);margin-right:9px;font-weight:500}
  .write{font-size:14.5px;color:var(--muted);max-width:68ch}

  ol.opts{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}
  ol.opts>li{display:flex;flex-direction:column}
  button.opt{display:flex;gap:11px;width:100%;text-align:left;font:inherit;font-size:16px;color:var(--ink);
             background:var(--paper);border:1px solid var(--rule);padding:10px 13px;cursor:pointer;
             line-height:1.4;align-items:flex-start}
  button.opt:hover:not(:disabled){border-color:var(--accent)}
  button.opt .lt{font-family:var(--mono);font-size:13px;color:var(--muted);flex:none;padding-top:1px}
  li.q.done button.opt{cursor:default}
  li.q.done button.opt.pick-right{background:var(--good-wash);border-color:var(--good)}
  li.q.done button.opt.pick-right .lt{color:var(--good)}
  li.q.done button.opt.pick-wrong{background:var(--bad-wash);border-color:var(--bad)}
  li.q.done button.opt.pick-wrong .lt{color:var(--bad)}
  .why{display:none}
  .verdict{display:none;flex-direction:column;gap:9px;font-size:15.5px;line-height:1.5;padding:13px 16px;
           max-width:70ch;border-left:3px solid var(--rule);background:var(--sunk)}
  li.q.done .verdict{display:flex}
  li.q.done.ok .verdict{border-left-color:var(--good)}
  li.q.done.no .verdict{border-left-color:var(--bad)}
  .verdict p{margin:0;color:var(--ink-soft);max-width:68ch} .verdict b{color:var(--ink)}
  .verdict .head{font-family:var(--mono);font-size:11px;letter-spacing:.09em;text-transform:uppercase}
  li.q.ok .verdict .head{color:var(--good)} li.q.no .verdict .head{color:var(--bad)}
  .verdict .yours{padding-top:3px;border-top:1px solid var(--rule)}

  .tools{display:flex;gap:8px;flex-wrap:wrap}
  button.tool{display:inline-flex;align-items:center;gap:7px;font:inherit;font-family:var(--mono);
              font-size:10.5px;letter-spacing:.09em;text-transform:uppercase;color:var(--muted);
              background:none;border:1px solid var(--rule);padding:6px 11px;cursor:pointer}
  button.tool:hover{color:var(--ink)} button.tool svg{width:14px;height:14px;flex:none}
  button.tool.on{color:var(--accent);border-color:var(--accent)}
  button.t-clear{display:none}
  li.q.done button.t-clear,li.q.ok button.t-clear,li.q.no button.t-clear{display:inline-flex}
  .panel{display:none;font-size:15.5px;line-height:1.5;padding:12px 15px;max-width:72ch}
  .panel.open{display:block}
  .panel ul.terms{margin:0 0 9px;padding-left:17px;display:flex;flex-direction:column;gap:5px;font-size:15px}
  .panel ul.terms li{line-height:1.4} .panel ul.terms b{color:var(--ink)}
  .panel .nudge{margin:0}
  .panel ul.terms + .nudge{padding-top:9px;border-top:1px solid var(--rule)}
  .hint{background:var(--hot-wash);color:var(--ink-soft);border-left:3px solid var(--hot)}
  .model{background:var(--sunk);color:var(--ink-soft);border-left:3px solid var(--accent)}
  .model b{color:var(--ink)}
  .mark{display:none;gap:9px;align-items:center;flex-wrap:wrap}
  li.q.sa.shown .mark{display:flex}
  .mark .q2{font-size:14.5px;color:var(--muted)}
  button.mk{font:inherit;font-size:14.5px;color:var(--ink-soft);background:var(--paper);
            border:1px solid var(--rule);padding:6px 12px;cursor:pointer}
  button.mk:hover{border-color:var(--accent)}
  li.q.sa.ok button.mk[data-v="1"]{background:var(--good-wash);border-color:var(--good);color:var(--good)}
  li.q.sa.no button.mk[data-v="0"]{background:var(--bad-wash);border-color:var(--bad);color:var(--bad)}

  nav.qrail{display:none}
  @media (min-width:1040px){
    nav.qrail{display:block;position:sticky;top:74px;align-self:start;max-height:calc(100vh - 100px);
              overflow-y:auto;scrollbar-width:thin}
    nav.qrail .k{font-family:var(--mono);font-size:10px;letter-spacing:.11em;text-transform:uppercase;
                 color:var(--muted);margin-bottom:8px}
    nav.qrail .k.pt{margin-top:13px;color:var(--accent)}
    nav.qrail .grid{display:grid;grid-template-columns:repeat(5,1fr);gap:5px}
    nav.qrail a{display:flex;align-items:center;justify-content:center;height:27px;font-family:var(--mono);
                font-size:12px;color:var(--muted);text-decoration:none;border:1px solid var(--rule);
                background:var(--paper)}
    nav.qrail a:hover{border-color:var(--accent);color:var(--ink)}
    nav.qrail a.ok{background:var(--good-wash);border-color:var(--good);color:var(--good)}
    nav.qrail a.no{background:var(--bad-wash);border-color:var(--bad);color:var(--bad)}
    nav.qrail a.sa{border-style:dashed}
    nav.qrail .legend{margin-top:13px;display:flex;flex-direction:column;gap:6px;font-size:12px;color:var(--muted)}
    nav.qrail .legend span{display:flex;align-items:center;gap:8px}
    nav.qrail .legend i{width:11px;height:11px;border:1px solid var(--rule);display:block;flex:none}
    nav.qrail .legend i.ok{background:var(--good-wash);border-color:var(--good)}
    nav.qrail .legend i.no{background:var(--bad-wash);border-color:var(--bad)}
    nav.qrail .legend i.sa{border-style:dashed}
  }
  .finish{display:flex;flex-direction:column;gap:14px;align-items:flex-start}
  button.big{font:inherit;font-size:16px;color:var(--paper);background:var(--accent);border:none;
             padding:13px 26px;cursor:pointer;font-weight:600}
  button.big:hover{opacity:.9}
  .result{display:none;flex-direction:column;gap:9px;width:100%}
  .result.open{display:flex}
  .result .big-score{font-family:var(--display);font-size:38px;line-height:1.1;color:var(--ink)}
  .result .note{font-size:15.5px;color:var(--ink-soft)}
  .result .jump{display:flex;gap:8px;flex-wrap:wrap}
  .result .jump a{font-family:var(--mono);font-size:11px;letter-spacing:.06em;text-decoration:none;
                  color:var(--bad);border:1px solid var(--bad);padding:5px 9px}
  .bar{position:fixed;left:0;right:0;bottom:0;z-index:80;background:var(--surface);
       border-top:1px solid var(--rule);height:52px;display:flex;align-items:center}
  .bar .in{max-width:1120px;margin:0 auto;padding:0 24px;width:100%;display:flex;align-items:center;
           justify-content:space-between;gap:16px}
  .bar .tick{font-family:var(--mono);font-size:13px;color:var(--ink)}
  .bar .tick i{font-style:normal;color:var(--muted)}
  .bar button{font:inherit;font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;
              color:var(--accent);background:none;border:1px solid var(--rule);padding:7px 13px;cursor:pointer}
  .bar button:hover{border-color:var(--accent)}
  @media (max-width:560px){.shell{padding:24px 15px 70px}li.q{padding:17px 15px 14px}.pb{padding:13px 15px}}
"""

JS = r"""
(function(){
  var KEY='__KEY__', L='ABCD', OLD=__OLDKEYS__, CLEAR=__CLEAR__;
  var qs=[].slice.call(document.querySelectorAll('li.q'));
  var state={};
  try{state=JSON.parse(localStorage.getItem(KEY)||'{}')||{};}catch(e){state={};}
  // Answers used to be stored against a question's position in the list, so inserting
  // one anywhere moved every answer after it onto the wrong question. They are stored
  // against the question itself now. OLD is the previous order, so an existing store
  // gets carried across once; an answer whose question is gone is dropped.
  (function migrate(){
    var num=false, k;
    for(k in state){ if(/^\d+$/.test(k)) num=true; }
    if(!num) return;
    var out={};
    for(k in state){
      if(!/^\d+$/.test(k)) { out[k]=state[k]; continue; }
      var id=OLD[+k];
      if(id!=null && state[k]!=null) out[id]=state[k];
    }
    state=out;
    try{localStorage.setItem(KEY,JSON.stringify(state));}catch(e){}
  })();
  // questions named for a one-time clear, where an edit left an answer that cannot be trusted
  (function clearOnce(){
    if(!CLEAR.length) return;
    var tag='_c:'+CLEAR.join(',');
    if(state[tag]) return;
    CLEAR.forEach(function(k){ delete state[k]; });
    state[tag]=1;
    try{localStorage.setItem(KEY,JSON.stringify(state));}catch(e){}
  })();
  function kof(q){return q.dataset.k;}
  function save(){try{localStorage.setItem(KEY,JSON.stringify(state));}catch(e){}}
  function answered(){var n=0;qs.forEach(function(q){if(state[kof(q)]!=null)n++;});return n;}
  function clearOne(q,i){
    delete state[kof(q)]; save();
    q.classList.remove('shown','ok','no','done');
    q.querySelectorAll('.panel').forEach(function(p){p.classList.remove('open');});
    q.querySelectorAll('.tool').forEach(function(t){t.classList.remove('on');});
    paint(q,i); tick();
  }
  function correct(){var n=0;qs.forEach(function(q){var v=state[kof(q)];
    if(v==null)return;
    if(q.classList.contains('sa')){ if(v===1)n++; }
    else if(v===+q.dataset.a)n++; });return n;}

  var cells=[];
  (function rail(){
    var host=document.getElementById('qrail'); if(!host)return;
    var part=null, grid=null;
    qs.forEach(function(q,i){
      if(q.dataset.part!==part){
        part=q.dataset.part;
        var lab=document.createElement('div'); lab.className='k pt';
        lab.textContent=document.querySelector('#part-'+part+' .k').textContent;
        host.appendChild(lab);
        grid=document.createElement('div'); grid.className='grid'; host.appendChild(grid);
      }
      var a=document.createElement('a'); a.href='#'+q.id; a.textContent=String(i+1);
      if(q.classList.contains('sa')) a.classList.add('sa');
      grid.appendChild(a); cells.push(a);
    });
  })();
  function paintRail(){
    cells.forEach(function(a,i){
      var q=qs[i], v=state[kof(q)], right;
      if(v==null){a.classList.remove('ok','no');return;}
      right = q.classList.contains('sa') ? v===1 : v===+q.dataset.a;
      a.classList.toggle('ok',right); a.classList.toggle('no',!right);
    });
  }
  function tick(){
    var n=answered();
    document.getElementById('tick').innerHTML = n
      ? n+' of '+qs.length+' done <i>&middot; '+correct()+' right</i>'
      : 'Pick an option to begin';
    paintRail();
  }
  function verdict(q,i){
    var p=state[kof(q)], a=+q.dataset.a, v=q.querySelector('.verdict');
    var whys=[].slice.call(q.querySelectorAll('p.why')).map(function(w){return w.innerHTML;});
    if(p==null){v.innerHTML='';return;}
    var h='';
    if(p===a){ h+='<p class="head">Correct &middot; '+L[a-1]+'</p><p>'+whys[a-1]+'</p>'; }
    else{ h+='<p class="head">Not quite &middot; the answer is '+L[a-1]+'</p>';
          h+='<p><b>'+L[a-1]+'.</b> '+whys[a-1]+'</p>';
          h+='<p class="yours"><b>Why '+L[p-1]+' fails.</b> '+whys[p-1]+'</p>'; }
    v.innerHTML=h;
  }
  function paint(q,i){
    var v=state[kof(q)];
    if(q.classList.contains('sa')){
      q.classList.toggle('ok',v===1); q.classList.toggle('no',v===0);
      return;
    }
    var a=+q.dataset.a, done=v!=null;
    q.querySelectorAll('button.opt').forEach(function(b,k){
      b.classList.remove('pick-right','pick-wrong'); b.disabled=done;
      if(!done)return;
      if(k+1===a)b.classList.add('pick-right'); else if(k+1===v)b.classList.add('pick-wrong');
    });
    q.classList.toggle('done',done);
    q.classList.toggle('ok',done&&v===a); q.classList.toggle('no',done&&v!==a);
    verdict(q,i);
  }
  qs.forEach(function(q,i){
    q.querySelectorAll('button.opt').forEach(function(b,k){
      b.addEventListener('click',function(){
        if(state[kof(q)]!=null)return; state[kof(q)]=k+1; save(); paint(q,i); tick();
      });
    });
    q.querySelectorAll('button.mk').forEach(function(b){
      b.addEventListener('click',function(){ state[kof(q)]=+b.dataset.v; save(); paint(q,i); tick(); });
    });
    var h=q.querySelector('.hint'), m=q.querySelector('.model');
    var hb=q.querySelector('.t-hint');
    if(hb) hb.addEventListener('click',function(){
      h.classList.toggle('open'); this.classList.toggle('on',h.classList.contains('open'));
    });
    var cb=q.querySelector('.t-clear');
    if(cb) cb.addEventListener('click',function(){ clearOne(q,i); });
    var mb=q.querySelector('.t-model');
    if(mb) mb.addEventListener('click',function(){
      m.classList.toggle('open'); this.classList.toggle('on',m.classList.contains('open'));
      q.classList.toggle('shown',m.classList.contains('open'));
    });
    paint(q,i);
  });
  tick();
  document.getElementById('check').addEventListener('click',function(){
    var n=correct(), un=qs.length-answered();
    document.getElementById('bigscore').textContent=n+' out of '+qs.length;
    var msg='That is '+Math.round(n/qs.length*100)+' per cent. ';
    if(un>0) msg+=un+' question'+(un===1?' is':'s are')+' still open. ';
    msg+= n===qs.length?'Nothing left here.':'The jumps below go to the ones you missed.';
    document.getElementById('resnote').textContent=msg;
    var j=document.getElementById('jump'); j.innerHTML='';
    qs.forEach(function(q,i){
      var v=state[kof(q)], right = q.classList.contains('sa') ? v===1 : v===+q.dataset.a;
      if(right)return;
      var a=document.createElement('a'); a.href='#'+q.id; a.textContent='Q'+(i+1); j.appendChild(a);
    });
    document.getElementById('result').classList.add('open');
    document.getElementById('result').scrollIntoView({behavior:'smooth',block:'center'});
  });
  document.getElementById('reset').addEventListener('click',function(){
    state={}; save();
    qs.forEach(function(q,i){
      paint(q,i); q.classList.remove('shown','ok','no','done');
      q.querySelectorAll('.panel').forEach(function(p){p.classList.remove('open');});
      q.querySelectorAll('.tool').forEach(function(t){t.classList.remove('on');});
    });
    document.getElementById('result').classList.remove('open');
    tick(); window.scrollTo({top:0,behavior:'smooth'});
  });
})();
"""

PAGE = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%2064%2064'%3E%3Crect%20width='64'%20height='64'%20rx='14'%20fill='%231F6B57'/%3E%3Cpath%20d='M22%2024a10%2010%200%200%201%2020%200c0%206-7%207-9%2012'%20fill='none'%20stroke='%23fff'%20stroke-width='6'%20stroke-linecap='round'/%3E%3Ccircle%20cx='32'%20cy='48'%20r='4'%20fill='%23fff'/%3E%3C/svg%3E">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;1,6..72,400&family=Source+Sans+3:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>__CSS__</style>
<header class="site"><div class="in">
  <a href="./">Exam 2 practice</a><span class="cur">__CRUMB__</span>
</div></header>
<div class="shell">
  <nav class="qrail" aria-label="Questions">
    <div class="k">Questions</div>
    <div id="qrail"></div>
    <div class="legend">
      <span><i class="ok"></i>right</span><span><i class="no"></i>wrong</span>
      <span><i></i>not yet</span><span><i class="sa"></i>short answer</span>
    </div>
  </nav>
  <main class="wrap">
    <div>
      <div class="eyebrow">__EYEBROW__</div>
      <h1>__H1__</h1>
      <p class="standfirst">__STAND__</p>
    </div>
    <div class="when">__WHEN__</div>
    <ol class="quiz">__BODY__</ol>
    <div class="finish">
      <button type="button" class="big" id="check">Show my score</button>
      <div class="result" id="result">
        <div class="big-score" id="bigscore"></div>
        <p class="note" id="resnote"></p>
        <div class="jump" id="jump"></div>
      </div>
    </div>
  </main>
</div>
<div class="bar"><div class="in">
  <span class="tick" id="tick"></span>
  <button type="button" id="reset">Start over</button>
</div></div>
<script>__JS__</script>
</html>
"""

def build(items, parts, out, title, crumb, eyebrow, h1, stand, when, key, old_topics=None, clear_topics=()):
    ordered = balance(items, key)
    body = render(ordered, parts)
    old = [qkey(t) for t in (old_topics if old_topics is not None else [i[2] for i in ordered])]
    clear = [qkey(t) for t in clear_topics]
    page = (PAGE.replace("__CSS__", CSS).replace("__JS__", JS.replace("__KEY__", key).replace("__OLDKEYS__", json.dumps(old)).replace("__CLEAR__", json.dumps(clear)))
                .replace("__TITLE__", title).replace("__CRUMB__", crumb)
                .replace("__EYEBROW__", eyebrow).replace("__H1__", h1)
                .replace("__STAND__", stand).replace("__WHEN__", when).replace("__BODY__", body))
    p = os.path.join(REPO, out)
    open(p, "w", encoding="utf-8").write(page)
    return p, len([i for i in items if i[1] == "mcq"]), len([i for i in items if i[1] == "short"])

if __name__ == "__main__":
    from bank2_week6 import ITEMS as W6, PARTS as W6P
    p, m, s = build(
        W6, W6P, "exam-2/week-6.html", "PHI2394 Week 6 Practice", "Week 6",
        "PHI 2394 B00 &middot; exam 2 practice &middot; week 6",
        "Week 6: how do we know, and what don't we know",
        "Crasnow and Intemann chapters 4 and 5. Multiple choice and short answer, "
        "with the source of every question marked.",
        "<b>One class this week, Wednesday 14 October</b>, because Monday was Thanksgiving. "
        "Both chapters are for that one class, so there is no stopping point in the middle: "
        "the two parts below are the two chapters.<br>"
        "<b>Every question here is marked <i>from the reading</i></b>, which means it was written "
        "from the chapters before the lecture happened and can be answered from them. "
        "Questions marked <i>from the lecture</i> get added after Wednesday.",
        "phi2394-e2-w6-v1")
    print("built", os.path.relpath(p, REPO), m, "multiple choice,", s, "short answer")
