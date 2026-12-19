"""Small loopback-only dashboard. No external assets, no cloud service."""
import json
import secrets
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import aiwa

HTML = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AIStackPilot</title><style>
:root{color-scheme:dark}*{box-sizing:border-box}body{margin:0;background:#0c1220;color:#eef5ff;font:15px system-ui,sans-serif}
header{padding:18px max(20px,calc((100vw - 960px)/2));border-bottom:1px solid #29374c;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
main{max-width:960px;margin:auto;padding:24px 20px 48px}h1{font-size:30px;margin:0 0 6px}h2{font-size:19px;margin:0 0 12px}
section{background:#151e30;border:1px solid #29374c;border-radius:14px;padding:18px;margin:16px 0}
.muted,.tiny{color:#9baec7}.tiny{font-size:13px}.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:10px 0}
button{font:inherit;font-weight:600;border:1px solid #29374c;border-radius:8px;background:#26354a;color:white;padding:10px 14px;cursor:pointer}
button.primary{background:#75e3ba;color:#102a23;border-color:transparent}button:disabled{opacity:.45;cursor:not-allowed}
input[type=text]{font:inherit;background:#0b1424;border:1px solid #29374c;color:white;padding:9px 11px;border-radius:7px;min-width:260px}
label.item{display:flex;gap:10px;padding:9px 4px;border-bottom:1px solid #29374c;align-items:flex-start;cursor:pointer}
label.item>div{flex:1}.tag{font-size:12px;color:#9baec7;border:1px solid #29374c;padding:2px 6px;border-radius:5px}
.group{font-size:12px;letter-spacing:.06em;color:#75e3ba;margin:14px 0 4px}pre{background:#0b1424;padding:12px;border-radius:8px;white-space:pre-wrap;overflow-wrap:anywhere;max-height:300px;overflow:auto}
#error{color:#ffa7a7;white-space:pre-wrap}.warn{color:#f7d38b}a{color:#75e3ba}
@media(max-width:600px){input[type=text]{min-width:0;width:100%}header,main,section{padding:14px}}
</style></head><body><header><strong>AISTACKPILOT</strong><small class="muted">Curated agent plugins · local · approval required</small></header><main>
<h1>Set up your agent plugins.</h1><p class="muted">A short, reviewed list. Nothing installs until you type the approval phrase yourself.</p>
<div id="hardware" class="row"></div>
<section><h2>1 / Choose plugins</h2><div id="plugins"></div>
<div class="row"><label>Project folder for the skill kit <input id="project" type="text" placeholder="Absolute path (optional)"></label></div>
<p class="tiny">The kit writes project instructions and skills only into that folder. Existing differing files are never overwritten.</p>
<label><input type="checkbox" id="setup" checked> Install skills and register MCP servers in Codex automatically after approval. Uncheck to export these items only.</label>
<button id="preview" class="primary">Review exact plan</button></section>
<section id="review" hidden><h2>2 / Review and approve</h2><p class="warn" id="warning"></p><pre id="actions"></pre>
<div class="row"><input id="approval" type="text" autocomplete="off" placeholder="Type the phrase shown below">
<button id="install" class="primary" disabled>Approve, install &amp; set up</button><button id="save">Save plan JSON</button></div>
<p class="tiny" id="phrase"></p></section>
<p id="error" role="alert"></p><section><h2>Diagnostics</h2><div class="row"><button id="doctor">Check workstation</button></div><pre id="log">No installation started.</pre></section>
</main><script>
const TOKEN=__TOKEN__,$=id=>document.getElementById(id);let plan=null,busy=false;
async function api(path,payload){const opts=payload===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json','X-AIWA-Token':TOKEN},body:JSON.stringify(payload)};const r=await fetch(path,opts),x=await r.json();if(!r.ok)throw Error(x.error||r.statusText);return x}
const el=(tag,text,cls)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n};
function invalidate(){plan=null;$('review').hidden=true;$('approval').value='';$('install').disabled=true}
function checked(){return [...document.querySelectorAll('#plugins input:checked')].map(x=>x.value)}
async function init(){const d=await api('/api/init'),hw=d.hardware;
 for(const [k,v] of [['Platform',hw.os+' '+hw.arch],['Memory',(hw.ram_gib??'Unknown')+' GiB'],['Disk free',(hw.free_disk_gib??'Unknown')+' GiB']])$('hardware').append(el('span',k+': '+v+'  '));
 let group='';for(const p of d.plugins){if(p.group!==group){group=p.group;$('plugins').append(el('div',group,'group'))}
  const row=el('label','item'),box=el('input');box.type='checkbox';box.value=p.id;box.checked=d.default.includes(p.id);box.onchange=invalidate;
  const body=el('div');body.append(el('strong',p.id),el('div',p.summary,'muted'));row.append(box,body,el('span',p.kind,'tag'));$('plugins').append(row)}}
function wrap(fn){return async()=>{try{$('error').textContent='';await fn()}catch(e){$('error').textContent=e.message;$('error').scrollIntoView({block:'nearest'})}}}
async function preview(){if(busy)throw Error('Install running');invalidate();const project=$('project').value.trim();
 plan=await api('/api/plan',{ids:checked(),project:project,setup:$('setup').checked});$('review').hidden=false;$('warning').textContent=plan.warning;
 $('actions').textContent=plan.actions.map((a,i)=>`[${i+1}] ${a.id} [${a.mode}]\n    ${a.note||''}\n`+(a.mode==='automatic'?(a.commands||[]).map(c=>'    '+JSON.stringify(c)).join('\n'):'')+(a.steps||[]).map(s=>'    Step: '+s).join('\n')+(a.create||[]).map(f=>'    Write: '+a.project+'/'+f).join('\n')).join('\n');
 $('phrase').textContent='Type INSTALL '+plan.digest.slice(0,12)+' to approve this exact plan';$('review').scrollIntoView({behavior:'smooth'})}
async function poll(){try{const x=await api('/api/status');$('log').textContent=x.log.join('\n');busy=x.running;if(busy)setTimeout(poll,1000);else invalidate()}catch(e){$('error').textContent=e.message}}
$('preview').onclick=wrap(preview);$('project').oninput=invalidate;$('setup').onchange=invalidate;
$('approval').oninput=()=>{$('install').disabled=!plan||busy||$('approval').value!=='INSTALL '+plan.digest.slice(0,12)};
$('save').onclick=()=>{if(!plan)return;const u=URL.createObjectURL(new Blob([JSON.stringify(plan,null,2)],{type:'application/json'})),a=el('a');a.href=u;a.download='aiwa-plan.json';a.click();URL.revokeObjectURL(u)};
$('install').onclick=wrap(async()=>{if(!plan)return;await api('/api/install',{digest:plan.digest,phrase:$('approval').value});busy=true;$('install').disabled=true;$('log').textContent='Starting approved plan…';poll()});
$('doctor').onclick=wrap(async()=>{$('log').textContent=JSON.stringify(await api('/api/doctor'),null,2)});
wrap(init)();
</script></body>'''


def serve(port=0, open_browser=True):
    token = secrets.token_urlsafe(32)
    shared = {'plan': None, 'running': False, 'log': []}
    guard = threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        def output(self, data, status=200, ctype='application/json'):
            body = data.encode() if isinstance(data, str) else json.dumps(data).encode()
            self.send_response(status)
            self.send_header('Content-Type', ctype + '; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('X-Frame-Options', 'DENY')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('Content-Security-Policy',
                             "default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; "
                             "frame-ancestors 'none'; object-src 'none'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(body)

        def local(self):
            return self.headers.get('Host') == f'127.0.0.1:{self.server.server_port}'

        def do_GET(self):
            if not self.local():
                return self.output({'error': 'Invalid host'}, 403)
            try:
                if self.path == '/':
                    return self.output(HTML.replace('__TOKEN__', json.dumps(token)), ctype='text/html')
                if self.path == '/api/init':
                    return self.output({'hardware': aiwa.hardware(), 'plugins': aiwa.plugins(),
                                        'default': aiwa.DEFAULT})
                if self.path == '/api/doctor':
                    return self.output(aiwa.doctor())
                if self.path == '/api/status':
                    with guard:
                        return self.output({'running': shared['running'], 'log': shared['log'][-1000:]})
                return self.output({'error': 'Not found'}, 404)
            except Exception as exc:
                return self.output({'error': str(exc)}, 500)

        def do_POST(self):
            origin = f'http://127.0.0.1:{self.server.server_port}'
            if (not self.local() or self.headers.get('Origin') != origin or
                    not secrets.compare_digest(self.headers.get('X-AIWA-Token', ''), token)):
                return self.output({'error': 'Local authorization required'}, 403)
            try:
                size = int(self.headers.get('Content-Length', '0'))
                if not 0 <= size <= 100000:
                    raise ValueError('Invalid request size')
                x = json.loads(self.rfile.read(size))
                if self.path == '/api/plan':
                    with guard:
                        if shared['running']:
                            raise ValueError('Install running')
                        ids = x.get('ids')
                        if not isinstance(ids, list) or not ids or len(ids) != len(set(ids)):
                            raise ValueError('Choose at least one distinct plugin')
                        if not set(ids) <= set(aiwa.plugin_map()):
                            raise ValueError('Unknown plugin')
                        project = x.get('project') or None
                        if project and not Path(project).expanduser().is_absolute():
                            raise ValueError('Use an absolute project path')
                        p = aiwa.make_plan(ids, project, x.get('setup', True))
                        aiwa.validate(p)
                        shared['plan'] = p
                    return self.output(p)
                if self.path == '/api/install':
                    with guard:
                        p = shared['plan']
                        if (shared['running'] or not p or x.get('digest') != p['digest'] or
                                x.get('phrase') != 'INSTALL ' + p['digest'][:12]):
                            return self.output({'error': 'Exact reviewed plan and phrase required'}, 403)
                        shared.update(plan=None, running=True, log=[])
                    def emit(line):
                        with guard:
                            shared['log'].append(str(line))
                    def job():
                        try:
                            run = aiwa.apply(p, p['digest'], emit=emit)
                            emit('Run ' + run['id'] + ' finished: ' +
                                 ', '.join(r['status'] for r in run['results']))
                        except Exception as exc:
                            emit('ERROR: ' + str(exc))
                        finally:
                            with guard:
                                shared['running'] = False
                    threading.Thread(target=job, daemon=False).start()
                    return self.output({'started': True})
                return self.output({'error': 'Not found'}, 404)
            except (ValueError, KeyError, TypeError, RuntimeError) as exc:
                return self.output({'error': str(exc)}, 400)
            except Exception as exc:
                return self.output({'error': str(exc)}, 500)

    server = ThreadingHTTPServer(('127.0.0.1', port), Handler)
    url = f'http://127.0.0.1:{server.server_port}'
    print('AIStackPilot dashboard:', url, flush=True)
    if open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
