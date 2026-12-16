"""Loopback-only dashboard; no external JS, no cloud service."""
import json, secrets, threading, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import aiwa

HTML=r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AIStackPilot</title><style>
:root{color-scheme:dark;--bg:#0c1220;--panel:#151e30;--line:#29374c;--muted:#9baec7;--accent:#75e3ba}*{box-sizing:border-box}body{background:var(--bg);color:#eef5ff;font:15px system-ui,sans-serif;margin:0}header{border-bottom:1px solid var(--line);padding:20px max(24px,calc((100vw - 1160px)/2));display:flex;justify-content:space-between;align-items:center;gap:20px}header strong{letter-spacing:.04em}small,.muted{color:var(--muted)}main{max-width:1200px;padding:28px 24px;margin:auto}h1{font-size:32px;letter-spacing:-.04em;margin:8px 0}h2{font-size:20px;margin:0 0 14px}p{line-height:1.6}section{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:20px;margin:18px 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(175px,1fr));gap:10px}.pill,.choice{border:1px solid var(--line);border-radius:10px;padding:12px;display:flex;align-items:center;gap:9px;cursor:pointer}.choice:has(input:checked),.pill:has(input:checked){border-color:var(--accent);background:#13332e}.row{display:flex;align-items:center;gap:10px;flex-wrap:wrap}button{font:inherit;font-weight:650;border:1px solid var(--line);border-radius:9px;background:#26354a;color:white;padding:11px 16px;cursor:pointer}button.primary{background:var(--accent);color:#102a23;border-color:transparent}button:disabled{opacity:.45;cursor:not-allowed}input,select{font:inherit;accent-color:var(--accent)}input[type=text],select{background:#0b1424;border:1px solid var(--line);color:white;padding:10px;border-radius:8px}input[type=text]{min-width:220px}#catalog{max-height:350px;overflow:auto;border:1px solid var(--line);border-radius:9px;margin-top:12px}.item{display:flex;align-items:center;gap:12px;padding:10px 12px;border-bottom:1px solid var(--line)}.item>div{flex:1;min-width:0;overflow-wrap:anywhere}.tag{font-size:12px;color:var(--muted);padding:3px 7px;border:1px solid var(--line);border-radius:5px}#summary{overflow-wrap:anywhere}pre{background:#0b1424;overflow:auto;padding:14px;border-radius:8px;white-space:pre-wrap;word-break:break-word;max-height:350px}details{padding:10px 0;border-bottom:1px solid var(--line)}summary{cursor:pointer}a{color:var(--accent)}.warn{color:#f7d38b}.stat{font-size:23px;font-weight:bold}#error{color:#ffa7a7;white-space:pre-wrap}footer{padding:20px 0;color:var(--muted)}

[hidden]{display:none!important}*{box-sizing:border-box}
.path{display:flex;align-items:flex-start;gap:14px;text-align:left;padding:20px;background:#111c2d;border-radius:14px;line-height:1.5}
.path strong{display:block;font-size:19px;margin-bottom:6px}
.path small{display:block;font-size:15px;font-weight:400}
.path:hover,.path:focus-visible{border-color:var(--accent);background:#15332f}
.path b{color:var(--accent);font-size:22px}
#hint{color:#c3d4ed;border-left:3px solid var(--accent);padding-left:12px}
#step{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
#step h2{margin:0;color:var(--accent)}
#chooser .grid{grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr))}
#hardware .choice{cursor:default}#hardware .stat{overflow-wrap:anywhere}
#selection,#review,#step{scroll-margin-top:20px}#actions{max-height:560px;overflow:auto;padding-right:8px}.review-row{display:flex;gap:10px;align-items:flex-start;border-bottom:1px solid var(--line);padding:8px 0}.review-row details{flex:1;min-width:0;border:0;padding:0}.review-row>input{margin-top:5px}.group-title{font-size:12px;color:var(--muted);padding:10px 12px;background:#0b1424;font-weight:700;position:sticky;top:0}.mode-automatic{color:#85bee9}.mode-source-only{color:#f7d38b}.mode-configuration-only{color:#c9b6fa}.mode-existing{color:#80ddbc}.mode-manual{color:#f3cb8a}
@media(max-width:600px){main,header,section{padding:14px}header{gap:14px;font-size:12px}input[type=text]{width:100%;min-width:0}.item{flex-wrap:wrap}.grid{grid-template-columns:1fr 1fr}.choice{padding:9px;min-width:0;overflow-wrap:anywhere}.stat{font-size:18px}.row>*{max-width:100%}}
</style></head><body><header><strong>AISTACKPILOT / WORKSTATION ARCHITECT</strong><small>LOCAL · APPROVAL REQUIRED</small></header><main><h1>Build your AI workstation.</h1><p class="muted">Start with your own list or let Autopilot suggest tools for your project.</p><div id="hardware" class="grid"></div>
<section id="chooser"><h2>How would you like to start?</h2>
<div class="grid">
<button class="path" id="manual" disabled><b aria-hidden="true">☷</b><span><strong>Manual configuration</strong><small>Start empty and pick exact tools. Best for existing projects, fixed dependencies or limited storage.</small></span></button>
<button class="path" id="auto" disabled><b aria-hidden="true">✦</b><span><strong>Autopilot</strong><small>Start with an editable list based on your project and PC. Best for new projects or when you’re unsure what to install.</small></span></button>
</div><p id="hint" role="status">Checking this PC…</p>
<small>Both options continue to Autopilot planning. Nothing installs until you approve.</small></section>
<div id="wizard" hidden>
<section id="step" tabindex="-1"><h2>Autopilot · Project setup</h2><button id="back">Change mode</button><div id="origin"></div></section>
<section><h2>01 / Profiles</h2><div id="profiles" class="grid"></div><h2 style="margin-top:24px">02 / Installation level</h2><div id="levels" class="grid"></div><p class="muted">Targets are component caps, not guarantees. A source checkout is not a configured application.</p><div class="row"><label><input id="live" type="checkbox"> Use downloaded GitHub ranking</label><button id="recommend" class="primary">Generate recommendations</button><button id="refresh">Refresh live catalog</button></div><p id="refreshStatus" class="muted"></p></section><section id="selection" hidden tabindex="-1"><h2>03 / Installation checklist</h2><label>Autopilot project folder <input type="text" id="project" placeholder="Absolute path (optional)"></label><p class="muted">When autopilot-kit is selected, project instructions and skills go here. Leave blank for ~/AIStackPilot-project. Existing conflicting instructions skip the kit.</p><div class="row"><input id="search" type="text" placeholder="Search repositories or tools"><select id="category" aria-label="Filter by category"><option value="profiles">My selected profiles + core</option><option value="all">All categories</option><option value="core">Core essentials</option></select><select id="filter" aria-label="Filter by component type"><option value="all">All components</option><option value="selected">Selected only</option><option value="repo">Repositories</option><option value="tools">Tools & integrations</option></select><button id="selectVisible">Select visible</button><button id="deselectVisible">Deselect visible</button><button id="clear">Clear all</button><span id="count" class="muted"></span></div><p class="muted">Checked rows are included; unchecked rows will not be installed, cloned or exported. Filters only change visibility. Repository options clone source only; manual items are vendor instructions. Bulk selection is never approval.</p><div id="catalog"></div><h2 style="margin-top:24px">Optional local models</h2><div id="models" class="grid"></div><p class="muted">Model downloads are opt-in. Hardware recommendations are estimates.</p><button class="primary" id="preview">Review exact plan</button></section><section id="review" hidden><h2>04 / Autopilot review</h2><p class="warn" id="warning"></p><p id="summary"></p><p class="muted">Review every checked action. Expand an item to see commands, project files, and destination. Uncheck an item to remove it and regenerate the plan; the approval code changes.</p><div id="actions"></div><p>Type the exact approval phrase below. This will execute the reviewed online plan locally. Vendor package managers may prompt for permissions or license terms.</p><div class="row"><input id="approval" type="text" autocomplete="off"><button class="primary" id="install" disabled>Approve & install</button><button id="download">Save plan JSON</button><button id="downloadChecklist">Save checklist TXT</button></div><small id="phrase"></small></section></div><p role="alert" id="error"></p><section><h2>Execution and diagnostics</h2><div class="row"><button id="doctor">Check workstation</button><button id="history">Run history</button></div><pre id="log">No installation started.</pre></section><footer>AIWA · Data stays on this PC. The dashboard does not activate exported MCP configs or transmit API keys. Close the server when finished.</footer></main><script>
const TOKEN=__TOKEN__;const $=id=>document.getElementById(id);let startMode=null,revision=0,data,items=[],selected=new Set(),plan=null,modelSelected=new Set(),busy=false;
const el=(tag,text,cls)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n};
async function api(path,payload){const opt=payload===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json','X-AIWA-Token':TOKEN},body:JSON.stringify(payload)};let r=await fetch(path,opt),x=await r.json();if(!r.ok)throw Error(x.error||r.statusText);return x}
function invalidate(){revision++;plan=null;$('review').hidden=true;$('approval').value='';$('install').disabled=true}
function checkedProfiles(){return [...document.querySelectorAll('#profiles input:checked')].map(x=>x.value)}
function level(){return document.querySelector('#levels input:checked').value}
function choice(parent,txt,val,type,name,checked,cb){let label=el('label',undefined,'choice'),i=el('input');i.type=type;i.name=name;i.value=val;i.checked=checked;i.onchange=cb;label.append(i,el('span',txt));parent.append(label)}
function visibleItems(){
  const q=$('search').value.toLowerCase(),f=$('filter').value,c=$('category').value,profiles=checkedProfiles();
  return items.filter(x=>(!q||(x.id+' '+x.categories.join(' ')+' '+(x.packages||[]).join(' ')+' '+(x.package||'')+' '+(x.note||'')).toLowerCase().includes(q))&&(c==='all'||c==='profiles'&&(x.categories.includes('core')||x.categories.some(y=>profiles.includes(y))||selected.has(x.id))||x.categories.includes(c))&&(f==='all'||f==='selected'&&selected.has(x.id)||f==='repo'&&x.kind==='repository'||f==='tools'&&x.kind!=='repository'));
}
function fillCatalog(){
  const root=$('catalog'),visible=visibleItems();root.replaceChildren();
  const groups=[['Core essentials',x=>x.categories.includes('core')],['Software, agents, skills and integrations',x=>!x.categories.includes('core')&&x.kind!=='repository'],['Source repositories (not runnable installs)',x=>x.kind==='repository']];
  for(const [name,belongs] of groups){
    const group=visible.filter(belongs);if(!group.length)continue;
    root.append(el('div',name+' · '+group.length,'group-title'));
    for(const x of group){
      let row=el('label',undefined,'item'),i=el('input');i.type='checkbox';i.checked=selected.has(x.id);i.value=x.id;
      i.onchange=()=>{i.checked?selected.add(x.id):selected.delete(x.id);invalidate();fillCatalog()};
      let d=el('div');d.append(el('strong',x.id),el('small',' · '+x.categories.join(', ')));
      const extra=x.packages?.join(', ')||x.package||x.extension||x.image||x.note||'';
      if(extra)d.append(el('div',extra,'muted'));
      row.append(i,d,el('span',x.kind==='repository'?'source only':x.kind,'tag'));root.append(row)
    }
  }
  $('count').textContent=selected.size+' selected / '+visible.length+' visible / '+items.length+' total';
}
function resetChoices(){
  invalidate();
  $('selection').hidden=true;
  selected.clear();
  modelSelected.clear();
  for(const box of document.querySelectorAll('#models input'))box.checked=false;
  $('filter').value='all';$('category').value='profiles';$('search').value='';
}
function start(mode){
  resetChoices();
  startMode=mode;
  $('error').textContent='';
  $('chooser').hidden=!!mode;
  $('wizard').hidden=!mode;
  if(!mode){$('manual').focus();return}
  $('origin').textContent=mode==='manual'
    ? 'Manual start · Choose a profile, then pick tools from the full catalog. Your level is a guide only. Include autopilot-kit for ongoing project routing.'
    : 'Autopilot start · Choose profiles and a level to build an editable shortlist. '+data.guide.hint;
  $('recommend').textContent=mode==='manual'?'Choose tools':'Generate recommendations';
  $('step').focus();
}
$('manual').onclick=()=>start('manual');
$('auto').onclick=()=>start('autopilot');
$('back').onclick=()=>start(null);
async function recommendations(){
  if(!checkedProfiles().length)throw Error('Choose at least one profile.');
  resetChoices();
  const request=revision;
  const x=await api('/api/recommend',{mode:startMode,profiles:checkedProfiles(),level:level(),live:$('live').checked});
  if(request!==revision)return;
  items=x.items;selected=new Set(x.selected);
  $('filter').value=startMode==='manual'?'all':'selected';
  fillCatalog();$('selection').hidden=false;$('selection').focus();
}
async function init(){data=await api('/api/init');let h=data.hardware;for(let [label,value] of [['Platform',h.os+' '+h.arch],['Memory',(h.ram_gib??'Unknown')+' GiB'],['GPU',h.gpu.map(g=>g.name+(g.vram_gib?' · '+g.vram_gib+' GiB':'')).join(', ')||'Not detected'],['Disk free',h.free_disk_gib==null?'Unknown':h.free_disk_gib+' GiB']]){let d=el('div',undefined,'choice');let t=el('div');t.append(el('small',label),el('div',value,'stat'));d.append(t);$('hardware').append(d)}for(const p of data.profiles){choice($('profiles'),p.replaceAll('-',' '),p,'checkbox','profile',p==='ai-engineering',resetChoices);let option=el('option',p.replaceAll('-',' '));option.value=p;$('category').append(option)}for(const [k,n] of Object.entries(data.levels))choice($('levels'),k.toUpperCase()+' · '+n,k,'radio','level',k==='base',resetChoices);for(const m of data.models)choice($('models'),m.tag+' · ~'+m.approx_disk_gib+' GiB',m.tag,'checkbox','model',false,e=>{e.target.checked?modelSelected.add(m.tag):modelSelected.delete(m.tag);invalidate()});$('hint').textContent=data.guide.hint+' '+data.guide.models+' local model options. Downloads are optional.';$('manual').disabled=$('auto').disabled=false}
function wrap(fn){return async()=>{try{$('error').textContent='';await fn()}catch(e){$('error').textContent=e.message;$('error').scrollIntoView({block:'nearest'})}}}
$('project').oninput=invalidate;$('recommend').onclick=wrap(recommendations);$('search').oninput=fillCatalog;$('filter').onchange=fillCatalog;$('category').onchange=fillCatalog;$('selectVisible').onclick=()=>{for(const x of visibleItems())selected.add(x.id);invalidate();fillCatalog()};$('deselectVisible').onclick=()=>{for(const x of visibleItems())selected.delete(x.id);invalidate();fillCatalog()};$('clear').onclick=()=>{selected.clear();fillCatalog();invalidate()};$('live').onchange=resetChoices;
function actionDetails(a){
  const lines=[];for(const c of a.commands)lines.push(JSON.stringify(c));
  for(const f of a.create||[])lines.push('Write: '+a.project+'/'+f);
  if(a.mode==='configuration-only'){
    const name=a.kind==='api'?'providers.json':a.kind==='skill'?'ai-workstation-architect/':a.id+'.json';
    lines.push('Export: '+plan.home+'/exports/RUN_ID/'+a.id+'/'+name);
  }
  if(!lines.length)lines.push('No automatic command.');
  return lines.join('\n');
}
async function preview(){
  if(busy)throw Error('Install running');invalidate();const request=revision;
  const next=await api('/api/plan',{mode:startMode,profiles:checkedProfiles(),level:level(),live:$('live').checked,project:$('project').value.trim(),ids:[...selected],models:[...modelSelected]});
  if(request!==revision)return;plan=next;$('review').hidden=false;$('warning').textContent=plan.warning;
  const modes=['automatic','source-only','configuration-only','existing','manual'];
  $('summary').textContent=plan.start_mode+' start · '+plan.actions.length+' checked · '+modes.map(m=>plan.actions.filter(a=>a.mode===m).length+' '+m).join(' · ');
  let root=$('actions');root.replaceChildren();
  for(let a of plan.actions){
    let row=el('div',undefined,'review-row'),box=el('input');box.type='checkbox';box.checked=true;box.setAttribute('aria-label','Include '+a.id);
    box.onchange=wrap(async()=>{if(busy){box.checked=true;return}if(box.checked)return;
      if(a.kind==='model'){modelSelected.delete(a.id.slice(6));for(const i of document.querySelectorAll('#models input'))i.checked=modelSelected.has(i.value)}
      else selected.delete(a.id);fillCatalog();
      if(!selected.size&&!modelSelected.size){invalidate();$('selection').scrollIntoView({block:'nearest'});return}
      await preview()
    });
    let d=el('details');let summary=el('summary',a.id+' — '+a.mode,'mode-'+a.mode);
    d.append(summary,el('p',a.note||''),el('pre',actionDetails(a)));
    if(a.url){let link=el('a',a.url);link.href=a.url;link.target='_blank';link.rel='noopener noreferrer';d.append(link)}
    row.append(box,d);root.append(row)
  }
  $('phrase').textContent='INSTALL '+plan.digest.slice(0,12);$('approval').value='';$('install').disabled=true;$('review').scrollIntoView({behavior:'smooth'})
}
$('preview').onclick=wrap(preview);
$('downloadChecklist').onclick=()=>{if(!plan)return;const lines=['AIStackPilot installation checklist','Plan SHA256: '+plan.digest,plan.warning,''];for(const a of plan.actions)lines.push('[x] '+a.id+' ['+a.mode+']',a.note||'',a.url||'',actionDetails(a),'');lines.push('Checked means proposed, not installed. Transitive vendor dependencies may vary.');let u=URL.createObjectURL(new Blob([lines.join('\n')],{type:'text/plain'}));let a=el('a');a.href=u;a.download='aiwa-checklist.txt';a.click();URL.revokeObjectURL(u)};
$('approval').oninput=()=>{$('install').disabled=!plan||busy||$('approval').value!==$('phrase').textContent};$('download').onclick=()=>{if(!plan)return;let u=URL.createObjectURL(new Blob([JSON.stringify(plan,null,2)],{type:'application/json'}));let a=el('a');a.href=u;a.download='aiwa-plan.json';a.click();URL.revokeObjectURL(u)};
$('install').onclick=wrap(async()=>{if(!plan)return;await api('/api/install',{digest:plan.digest,phrase:$('approval').value});busy=true;$('install').disabled=true;$('log').textContent='Starting approved plan…';poll()});async function poll(){try{let x=await api('/api/status');$('log').textContent=x.log.join('\n');busy=x.running;if(busy)setTimeout(poll,1000);else invalidate()}catch(e){$('error').textContent=e.message}}
$('doctor').onclick=wrap(async()=>{$('log').textContent=JSON.stringify(await api('/api/doctor'),null,2)});$('history').onclick=wrap(async()=>{$('log').textContent=JSON.stringify(await api('/api/history'),null,2)});
$('refresh').onclick=wrap(async()=>{$('refresh').disabled=true;$('refreshStatus').textContent='Fetching GitHub metadata…';try{let x=await api('/api/discover',{});$('refreshStatus').textContent=x.count+' ranked candidates. '+(x.errors.length?'Partial results: '+x.errors.length+' query errors.':'Queries completed.');$('live').checked=true;resetChoices();if(startMode)await recommendations()}finally{$('refresh').disabled=false}});wrap(init)();
</script></body></html>'''

def serve(port=0,open_browser=True):
    token=secrets.token_urlsafe(32); shared={'plan':None,'running':False,'log':[]}; guard=threading.Lock()
    class Handler(BaseHTTPRequestHandler):
        def output(self,data,status=200,ctype='application/json'):
            b=data.encode() if isinstance(data,str) else json.dumps(data).encode(); self.send_response(status); self.send_header('Content-Type',ctype+'; charset=utf-8'); self.send_header('Content-Length',str(len(b))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.send_header('X-Frame-Options','DENY'); self.send_header('Referrer-Policy','no-referrer'); self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; frame-ancestors 'none'; object-src 'none'; base-uri 'none'"); self.end_headers(); self.wfile.write(b)
        def host_ok(self): return self.headers.get('Host')==f'127.0.0.1:{self.server.server_port}'
        def do_GET(self):
            if not self.host_ok(): return self.output({'error':'Invalid host'},403)
            try:
                if self.path=='/': return self.output(HTML.replace('__TOKEN__',json.dumps(token)),ctype='text/html')
                if self.path=='/api/init':
                    h=aiwa.hardware(); return self.output({'hardware':h,'profiles':aiwa.PROFILES,'levels':aiwa.LIMITS,'models':aiwa.models(h),'guide':aiwa.setup_guide(h)})
                if self.path=='/api/doctor': return self.output(aiwa.doctor())
                if self.path=='/api/history': return self.output(aiwa.state())
                if self.path=='/api/status':
                    with guard: return self.output({'running':shared['running'],'log':shared['log'][-1000:]})
                return self.output({'error':'Not found'},404)
            except Exception as e: return self.output({'error':str(e)},500)
        def do_POST(self):
            if not self.host_ok() or self.headers.get('Origin')!=f'http://127.0.0.1:{self.server.server_port}' or not secrets.compare_digest(self.headers.get('X-AIWA-Token',''),token): return self.output({'error':'Local authorization required'},403)
            try:
                size=int(self.headers.get('Content-Length','0'))
                if size<0 or size>200000: raise ValueError('Invalid request size')
                x=json.loads(self.rfile.read(size)); live=bool(x.get('live'))
                if self.path=='/api/recommend': return self.output({'items':aiwa.tools()+aiwa.catalog(live),'selected':aiwa.setup_ids(x.get('mode','autopilot'), x['profiles'], x['level'], live)})
                if self.path=='/api/plan':
                    with guard:
                        if shared['running']: raise ValueError('Install running')
                        ids=x['ids']; allowed={r['id'] for r in aiwa.tools()+aiwa.catalog(live)}
                        if not isinstance(ids,list) or not set(ids)<=allowed: raise ValueError('Unknown selection')
                        project=x.get('project') or None
                        if project and not Path(project).expanduser().is_absolute(): raise ValueError('Use an absolute project path')
                        p=aiwa.guided_plan(x['profiles'],x['level'],x.get('mode','autopilot'),ids,live=live,model_tags=x['models'],project=project); aiwa.validate(p); shared['plan']=p
                    return self.output(p)
                if self.path=='/api/install':
                    with guard:
                        p=shared['plan']
                        if shared['running'] or not p or x.get('digest')!=p['digest'] or x.get('phrase')!='INSTALL '+p['digest'][:12]: return self.output({'error':'Exact reviewed plan and phrase required'},403)
                        shared.update(plan=None,running=True,log=[])
                    def emit(s):
                        with guard: shared['log'].append(str(s))
                    def job():
                        try:
                            r=aiwa.apply(p,p['digest'],emit=emit); emit('Run '+r['id']+' finished. Inspect results in history.'); emit(json.dumps(r['results'],indent=2))
                        except Exception as e: emit('ERROR: '+str(e))
                        finally:
                            with guard: shared['running']=False
                    threading.Thread(target=job,daemon=False).start(); return self.output({'started':True})
                if self.path=='/api/discover': return self.output(aiwa.discover())
                return self.output({'error':'Not found'},404)
            except (ValueError,KeyError,TypeError,RuntimeError) as e: return self.output({'error':str(e)},400)
            except Exception as e: return self.output({'error':str(e)},500)
    server=ThreadingHTTPServer(('127.0.0.1',port),Handler); url=f'http://127.0.0.1:{server.server_port}'; print('AIWA dashboard:',url,flush=True)
    if open_browser: webbrowser.open(url)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
