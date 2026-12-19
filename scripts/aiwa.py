#!/usr/bin/env python3
"""AIWA: approval-gated workstation planner. Python 3.10+, stdlib only."""
import argparse, datetime as dt, getpass, hashlib, json, os, platform, re, secrets, shutil, subprocess, sys, tempfile, time, urllib.parse, urllib.request
from pathlib import Path
import starter
ROOT=Path(__file__).resolve().parents[1]
HOME=Path(os.environ.get('AIWA_HOME',str(Path.home()/'.aiwa'))).expanduser().resolve()
LIMITS={'base':20,'mid':50,'pro':100,'pro-max':400}
PROFILES=['ai-engineering','rag-knowledge','software-engineering','art-design','content-creation','research-data','automation-business','mcp-agents','security-privacy','local-ai-beginners','game-development']
ENV_KEYS={'OpenAI':'OPENAI_API_KEY','Anthropic':'ANTHROPIC_API_KEY','Google Gemini':'GEMINI_API_KEY','OpenRouter':'OPENROUTER_API_KEY','Hugging Face':'HF_TOKEN','Groq':'GROQ_API_KEY','Mistral':'MISTRAL_API_KEY','Together':'TOGETHER_API_KEY','GitHub':'GH_TOKEN','Azure OpenAI':'AZURE_OPENAI_API_KEY','DeepSeek':'DEEPSEEK_API_KEY','Cohere':'COHERE_API_KEY','xAI':'XAI_API_KEY','Fireworks':'FIREWORKS_API_KEY','Tavily':'TAVILY_API_KEY'}
TOPICS=dict(zip(PROFILES,['llm','rag','ai-coding','stable-diffusion','text-to-speech','machine-learning','automation','mcp','ai-security','local-llm','game-development']))
REPO_RE=re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,99}/[A-Za-z0-9_][A-Za-z0-9_.-]{0,99}\Z')
def valid_repo(s): return isinstance(s,str) and bool(REPO_RE.fullmatch(s)) and not any(p in ('.','..') for p in s.split('/'))
def read_json(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def write_json(p,x):
    p=Path(p); p.parent.mkdir(parents=True,exist_ok=True); t=p.with_name(p.name+'.tmp'); t.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n',encoding='utf-8'); t.replace(p)
def catalog(live=False):
    p=HOME/'live-catalog.json' if live and (HOME/'live-catalog.json').exists() else ROOT/'catalog/repositories.json'
    data=read_json(p); rows=[x for x in data if valid_repo(x.get('id')) and not x.get('archived')]
    # The previous 500-entry live snapshot is incomplete under the new catalog cap.
    if live and p==HOME/'live-catalog.json' and len({x['id'].lower() for x in rows})<1000:
        return catalog(False)
    return rows
def tools(): return read_json(ROOT/'catalog/tools.json')
def providers(): return {name:{'environment_variable':key,'configured':bool(os.environ.get(key))} for name,key in ENV_KEYS.items()}
def safe_run(args,**kwargs):
    # Windows .cmd npm/code wrappers use cmd.exe internally; only fixed catalog arguments are passed.
    args=[str(x) for x in args]; exe=shutil.which(args[0]) or args[0]
    return subprocess.run([exe,*args[1:]],shell=False,**kwargs)
def probe(args):
    try:
        p=safe_run(args,capture_output=True,text=True,timeout=4); return p.stdout.strip() if p.returncode==0 else ''
    except (OSError,subprocess.TimeoutExpired): return ''
def hardware():
    system=platform.system(); ram=None; gpu=[]
    try:
        if system=='Linux': ram=round(int(Path('/proc/meminfo').read_text().split('MemTotal:')[1].split()[0])/1024**2,1)
        elif system=='Darwin': ram=round(int(probe(['sysctl','-n','hw.memsize']))/1024**3,1)
        elif system=='Windows':
            import ctypes
            class Mem(ctypes.Structure): _fields_=[('length',ctypes.c_ulong),('load',ctypes.c_ulong),*[(n,ctypes.c_ulonglong) for n in ['total','avail','page','availpage','virtual','availvirtual','extended']]]
            m=Mem(); m.length=ctypes.sizeof(m); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)); ram=round(m.total/1024**3,1)
    except (ValueError,OSError,IndexError,AttributeError): pass
    for l in probe(['nvidia-smi','--query-gpu=name,memory.total','--format=csv,noheader,nounits']).splitlines():
        try:
            n,v=l.rsplit(',',1); gpu.append({'name':n.strip(),'vram_gib':round(int(v)/1024,1)})
        except ValueError: pass
    if not gpu and system=='Darwin' and platform.machine()=='arm64': gpu=[{'name':'Apple Silicon unified memory','vram_gib':None}]
    disk=shutil.disk_usage(Path.home()); return {'os':system,'arch':platform.machine(),'cpu':os.cpu_count(),'ram_gib':ram,'gpu':gpu,'free_disk_gib':round(disk.free/1024**3,1),'executables':{x:bool(shutil.which(x)) for x in ['git','python','python3','node','npm','winget','brew','apt-get','docker','ollama','code','codex','claude','opencode','gemini','nvidia-smi']}}
def models(hw):
    v=max([g.get('vram_gib') or 0 for g in hw['gpu']]+[0]); r=hw.get('ram_gib') or 0; d=hw.get('free_disk_gib') or 0
    candidates=[('qwen2.5:0.5b',1,4,2),('qwen2.5:3b',3,8,5),('qwen2.5:7b',6,16,9),('qwen2.5:14b',11,24,15),('qwen2.5:32b',23,48,30)]
    return [{'tag':tag,'approx_disk_gib':disk,'fit':'GPU likely' if v>=vr else 'CPU/unified memory; slower','note':'Quantization, context length and runtime overhead affect fit.'} for tag,vr,ram,disk in candidates if r>=4 and ((v>=vr and r>=min(ram,8)) or r>=ram) and d>=disk+5]
def check_model_budget(tags,hw):
    if not tags: return
    available={m['tag']:m for m in models(hw)}
    if any(tag not in available for tag in tags): raise ValueError('Selected model does not fit detected hardware')
    if sum(available[t]['approx_disk_gib'] for t in set(tags))+5>hw.get('free_disk_gib',0): raise ValueError('Combined model disk estimate exceeds free space')
def portable(p):
    return {'format':1,'profiles':p['profiles'],'level':p['level'],'ids':[a['id'] for a in p['actions'] if a['kind']!='model'],'models':[a['id'].removeprefix('model:') for a in p['actions'] if a['kind']=='model'],'note':'Replan on target PC; no credentials, machine paths or approval included.'}
def health_score(results):
    eligible=[r for r in results if r.get('health')!='manual']; passed=sum(r.get('health')=='passed' for r in eligible); failed=sum(r.get('health')=='failed' for r in eligible)
    return {'score':round(100*passed/len(eligible)) if eligible and passed+failed else None,'passed':passed,'failed':failed,'unverified':len(eligible)-passed-failed,'manual':len(results)-len(eligible),'scope':'Checks actually performed; unverified items do not earn credit.'}
def scan_text(name,content):
    patterns={'network-to-shell':r'(curl|wget|invoke-webrequest)[^\n]{0,500}\|\s*(bash|sh|pwsh|powershell|iex)\b','privilege-escalation':r'\b(sudo|runas)\b|Start-Process[^\n]+-Verb\s+RunAs','encoded-execution':r'(?i:encodedcommand|base64\s+-d\s*\|)','destructive-command':r'\brm\s+-[^\n]*r[^\n]*f\s|Remove-Item[^\n]*-Recurse[^\n]*-Force','package-lifecycle':r'"(?:preinstall|postinstall|prepare)"\s*:'}
    return [k for k,v in patterns.items() if re.search(v,content,re.I)]
def inspect_repo(path):
    files=[]; findings=[]
    # Inspect bounded text files, never follow symlinks and never run repository code.
    for base,dirs,names in os.walk(path,followlinks=False):
        dirs[:]=[d for d in dirs if d!='.git' and not (Path(base)/d).is_symlink()]
        for name in names:
            f=Path(base)/name
            if f.is_symlink() or not f.is_file(): continue
            if f.suffix.lower() not in ('.sh','.ps1','.bat','.cmd') and name.lower() not in ('package.json','setup.py','pyproject.toml','dockerfile','makefile','install.py'): continue
            if len(files)>=150: return {'files':files,'findings':findings,'limited':True,'verdict':'manual-review-required'}
            try:
                if f.stat().st_size>262144: continue
                rel=str(f.relative_to(path)); files.append(rel)
                for flag in scan_text(rel,f.read_text(encoding='utf-8',errors='replace')): findings.append({'file':rel,'flag':flag})
            except OSError: continue
    return {'files':files,'findings':findings,'limited':False,'verdict':'manual-review-required'}
def select(profiles,level,live=False):
    if not profiles or any(x not in PROFILES for x in profiles): raise ValueError('Choose one or more valid profiles')
    cap=LIMITS[level]; candidates=[x for x in catalog(live) if set(x['categories'])&set(profiles)]
    # Shared essentials first, followed by a balanced, deduplicated repository selection.
    t=[x for x in tools() if 'core' in x['categories'] or set(x['categories'])&set(profiles)]
    # Base: essential components plus a selection of source projects. Higher tiers add all matching recipes.
    if level=='base': t=t[:min(11,cap)]
    elif level=='mid': t=t[:min(26,cap)]
    # Offer documentation and browser adapters once, without running servers.
    ids={x['id'] for x in t}
    t.extend(x for x in tools() if x['kind']=='mcp' and x['id'] not in ids)
    return (t+candidates)[:cap]
def setup_guide(hw):
    limited = (hw.get('ram_gib') or 0) < 8 or (hw.get('free_disk_gib') or 0) < 15
    return {
        'limited': limited,
        'hint': ('Memory or free space is low or unknown. Try Manual for a few tools. '
                 'Autopilot will omit Python stacks, container images and source clones.'
                 if limited else
                 'This PC meets the initial memory and disk checks. Try Autopilot for a new project '
                 'or Manual for an existing toolchain. Check total download size before installing.'),
        'models': len(models(hw))
    }


def setup_ids(mode, profiles, level, live=False, chosen=None, hw=None):
    candidates = select(profiles, level, live)
    if mode == 'manual':
        return list(dict.fromkeys(chosen or []))
    if mode != 'autopilot':
        raise ValueError('Choose manual or autopilot')
    limited = setup_guide(hw or hardware())['limited']
    return [x['id'] for x in candidates
            if not limited or x['kind'] not in ('venv', 'container', 'repository')]


def guided_plan(profiles, level, mode, ids, **options):
    if mode not in ('manual','autopilot'):
        raise ValueError('Choose a starting mode')
    if not ids and not options.get('model_tags'):
        raise ValueError('Select at least one component or model')
    p = make_plan(profiles, level, only=ids, **options)
    if set(ids) - {item['id'] for item in p['actions']}:
        raise ValueError('Unknown component. Refresh the catalog and select again.')
    p['start_mode'] = mode
    p['review_mode'] = 'autopilot'
    executables = p['hardware']['executables']
    prerequisites = {'repository': 'git', 'npm': 'npm', 'extension': 'code',
                     'container': 'docker', 'model': 'ollama'}
    missing = sorted({exe for item in p['actions']
                      if item['mode'] in ('automatic', 'source-only')
                      and (exe := prerequisites.get(item['kind']))
                      and not executables.get(exe)})
    if missing:
        p['warning'] += ' Missing from PATH now: ' + ', '.join(missing) + '. Verify prerequisites before dependent steps. You may need to reopen the terminal.'
    if 'autopilot-kit' not in ids:
        p['warning'] += ' Project lead files are excluded. Autopilot only reviews this setup.'
    p['digest'] = digest(p)
    return p


def tui_plan():
    hw = hardware()
    print('Manual: pick exact tools for existing dependencies or tight storage.')
    print('Autopilot: start with suggested tools for the project and PC.')
    print(setup_guide(hw)['hint'])
    print('Both continue to Autopilot for planning. You approve before installation.')
    mode = input('Choose [manual/autopilot]: ').strip().lower()
    if mode not in ('manual', 'autopilot'):
        raise ValueError('Choose manual or autopilot')
    print('Autopilot / Project setup')
    for i, name in enumerate(PROFILES, 1):
        print(f'{i:2}. {name}')
    indices = [int(x) for x in input('Profile numbers separated by commas: ').split(',')]
    if any(i < 1 or i > len(PROFILES) for i in indices):
        raise ValueError('Unknown profile')
    profiles = [PROFILES[i-1] for i in indices]
    level = input('Level [base/mid/pro/pro-max]: ').strip() or 'base'
    if level not in LIMITS:
        raise ValueError('Unknown level')
    candidates = [x for x in tools()+catalog() if 'core' in x['categories'] or set(x['categories']) & set(profiles)]
    recommended = set(setup_ids('autopilot', profiles, level, hw=hw)) if mode == 'autopilot' else set()
    # Include cross-profile essentials selected by the planner.
    candidates += [x for x in tools() if x['id'] in recommended and x['id'] not in {r['id'] for r in candidates}]
    for i, item in enumerate(candidates, 1):
        print(f"[{'x' if item['id'] in recommended else ' '}] {i:3}. {item['id']} ({item['kind']})")
    if mode == 'manual':
        raw = input('Select row numbers or exact IDs (spaces or commas): ').replace(',', ' ').split()
        ids = [candidates[int(x)-1]['id'] if x.isdigit() and 1 <= int(x) <= len(candidates) else x for x in raw]
    else:
        raw = input('Edit checklist: -N removes, +N adds; plain N removes; blank keeps selection: ')
        for entry in raw.replace(',', ' ').split():
            n = int(entry.lstrip('+-'))
            if not 1 <= n <= len(candidates): raise ValueError('Invalid checklist number')
            item = candidates[n-1]['id']
            if entry.startswith('+'): recommended.add(item)
            else: recommended.discard(item)
        ids = [x['id'] for x in candidates if x['id'] in recommended]
    print('Model suggestions:', models(hw))
    tags = input('Optional model tags (spaces or commas), blank for none: ').replace(',', ' ').split()
    return guided_plan(profiles, level, mode, ids, model_tags=tags)


def native_command(t,hw):
    system=hw['os']; e=hw['executables']
    if system=='Windows' and e.get('winget') and t.get('winget'): return ['winget','install','--id',t['winget'],'--exact','--source','winget']
    if system=='Darwin' and e.get('brew'):
        if t.get('brew_cask'): return ['brew','install','--cask',t['brew_cask']]
        if t.get('brew'): return ['brew','install',t['brew']]
    if system=='Linux' and e.get('apt-get') and t.get('apt'): return ['apt-get','install',t['apt']] + (['npm'] if t['id']=='node' else [])
    return None
def action_for(t,hw,offline=False,project=None):
    a={k:t[k] for k in ['id','kind','categories'] if k in t}; k=t['kind']; a['mode']='automatic'; a['commands']=[]
    if k=='starter':
        a.update(starter.action(project or os.environ.get('AIWA_PROJECT') or Path.home()/'AIStackPilot-project'))
    elif k=='repository':
        a.update(mode='source-only',url='https://github.com/'+t['id'],verification=t.get('verification','unverified'),stars=t.get('stars'),license=t.get('license'),revision=t.get('revision'),note='Clone source only; no scripts, builds or dependencies executed. Review repository before use.')
        a['commands']=[['git','clone','--no-recurse-submodules','https://github.com/'+t['id']+'.git',str(repo_path(t['id']))]]
    elif k=='native':
        cmd=native_command(t,hw); a['commands']=[cmd] if cmd else []; a['exe']=t['exe']
        if (t['id'] == 'node' and cmd and cmd[0] == 'apt-get'
                and hw['executables'].get('node') and not hw['executables'].get('npm')):
            a.update(commands=[['apt-get', 'install', 'npm']],
                     note='Node.js detected. Install missing npm using apt. May require privileges.')
        elif hw['executables'].get(t['exe']) or shutil.which(t['exe']): a['mode']='existing'; a['note']='Executable already detected; unchanged.'
        elif not cmd: a['mode']='manual'; a['note']='No supported local package manager recipe; use official installation docs.'
        else: a['note']='System package manager may require privilege or vendor prompts. Review license and dependencies. No automatic privilege escalation.'
    elif k=='npm':
        a['commands']=[['npm','install','-g','--ignore-scripts',t['package']]]; a['exe']=t['exe']; a['note']='Global npm install with lifecycle scripts disabled. Some CLIs may require a separately approved vendor setup step.'
        if shutil.which(t['exe']): a['mode']='existing'
    elif k=='venv':
        dest=venv_path(t['id']); a['commands']=[[sys.executable,'-m','venv',str(dest)],[str(venv_python(dest)),'-m','pip','install','--only-binary=:all:',*t['packages']]]; a['note']='Isolated venv, floating versions; binary wheels only, no source builds. CPU/default wheels; GPU builds need separate validated recipe.'
    elif k=='extension': a['commands']=[['code','--install-extension',t['extension']]]; a['note']='Extension marketplace install; code may execute when editor loads.'
    elif k=='container': a['commands']=[['docker','pull',t['image']]]; a['note']='Pull only; no running containers or exposed ports. Floating tag; review digest before deployment.'
    elif k=='manual': a.update(mode='manual',url=t['url'],note=t['note'])
    elif k=='mcp': a.update(mode='configuration-only',note='Generate reviewable client snippets; does not activate server.',url=t.get('url'),command=t.get('command'),args=t.get('args'))
    elif k=='api': a.update(mode='configuration-only',note='Write provider/environment variable guide; never stores secrets.')
    elif k=='skill': a.update(mode='configuration-only',note='Export portable skill folder for manual placement; no overwrite of agent settings.')
    # Heavy packages are only attempted on a known minimum memory/disk budget.
    if k in ('venv','container') and ((hw.get('ram_gib') or 0)<8 or (hw.get('free_disk_gib') or 0)<15): a.update(mode='manual',commands=[],note='Insufficient or unknown RAM/disk for this stack; manually assess compatibility.')
    if offline and k not in ('repository','mcp','api','skill','manual','starter') and a['mode']!='existing': a.update(mode='manual',note='Offline mode: no network package installs; provision vendor offline installers separately.',commands=[])
    return a
def repo_path(s):
    if not valid_repo(s): raise ValueError('Invalid repository name')
    return HOME/'repos'/s.split('/')[0]/s.split('/')[1]
def venv_path(s): return HOME/'venvs'/s
def venv_python(p): return p/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
def digest(p): return hashlib.sha256(json.dumps({k:v for k,v in p.items() if k!='digest'},sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
def make_plan(profiles,level,exclude=None,include=None,live=False,model_tags=None,offline=False,only=None,project=None):
    hw=hardware(); rows=select(profiles,level,live); excluded=set(exclude or []); all_items={x['id']:x for x in tools()+catalog(live)}
    if only is not None: rows=[all_items[x] for x in dict.fromkeys(only) if x in all_items]
    for x in include or []:
        if x not in all_items: raise ValueError('Unknown catalog item: '+x)
        if x not in {a['id'] for a in rows}: rows.append(all_items[x])
    actions=[action_for(t,hw,offline,project) for t in rows if t['id'] not in excluded]
    # Run selected native prerequisites before CLIs, extensions and source downloads.
    actions.sort(key=lambda a: a['kind'] != 'native')
    check_model_budget(model_tags or [],hw)
    allowed={m['tag'] for m in models(hw)}
    for tag in dict.fromkeys(model_tags or []):
        if tag not in allowed: raise ValueError('Model not recommended for detected hardware: '+tag)
        actions.append({'id':'model:'+tag,'kind':'model','mode':'manual' if offline else 'automatic','commands':[] if offline else [['ollama','pull',tag]],'note':'Explicit model opt-in. Model tag may change; review model license. Offline download not supported.'})
    p={'schema':1,'created':dt.datetime.now(dt.timezone.utc).isoformat(),'home':str(HOME),'profiles':profiles,'level':level,'hardware':hw,'offline':offline,'live_catalog':live,'actions':actions,'model_recommendations':models(hw),'providers':providers(),'warning':'Versions/tags are floating unless explicitly resolved; external package managers can install dependencies. Source-only projects are not runnable installations. Costs and exact disk use may be unknown.'}; p['digest']=digest(p); return p
def validate(p):
    if p.get('schema')!=1 or p.get('digest')!=digest(p) or p.get('home')!=str(HOME): raise ValueError('Plan changed, invalid, or belongs to a different AIWA home. Regenerate and review.')
    if p['hardware']['os']!=platform.system() or p['hardware']['arch']!=platform.machine(): raise ValueError('Plan belongs to a different platform')
    check_model_budget([a['id'].removeprefix('model:') for a in p['actions'] if a['kind']=='model'], hardware())
    # Reject custom command injection: recipes are reconstructed from bundled catalog.
    table={x['id']:x for x in tools()}; repo_ids={x['id'] for x in catalog(p.get('live_catalog',False))}; seen=set()
    for a in p['actions']:
        k=a['kind']; i=a['id']
        if i in seen: raise ValueError('Duplicate action: '+i)
        seen.add(i)
        if k=='repository':
            if i not in repo_ids or not valid_repo(i) or a.get('url')!='https://github.com/'+i or a['mode']!='source-only': raise ValueError('Invalid source action')
            if a['commands']!=[['git','clone','--no-recurse-submodules','https://github.com/'+i+'.git',str(repo_path(i))]]: raise ValueError('Repository command mismatch')
        elif k=='model':
            tag=i.removeprefix('model:'); allowed={m['tag'] for m in models(p['hardware'])}
            if a['mode']!=('manual' if p['offline'] else 'automatic') or tag not in allowed or a['commands']!=([] if p['offline'] else [['ollama','pull',tag]]): raise ValueError('Invalid model command')
        else:
            if i not in table or k!=table[i]['kind']: raise ValueError('Unknown recipe')
            expected=action_for(table[i],p['hardware'],p['offline'],a.get('project'))
            if k=='starter' and a!=expected: raise ValueError('Project files or kit changed. Regenerate plan.')
            if a['commands']!=expected['commands']: raise ValueError('Recipe command mismatch')
            if a['mode'] not in (expected['mode'],'existing'): raise ValueError('Recipe mode mismatch')
    return True
def checklist(p):
    lines = []
    if p.get('review_mode'):
        lines.append('Autopilot review | Starting selection: '+p['start_mode'])
    lines.append(f"{p['level'].upper()} | {len(p['actions'])} selected components | {', '.join(p['profiles'])} | {p['hardware']['os']}")
    lines.append(p['warning'])
    for n,a in enumerate(p['actions'],1):
        lines.append(f"[x] {n:3}. {a['id']} [{a['mode']}] {a.get('url') or ''}")
        if a.get('note'): lines.append('    '+a['note'])
        for cmd in a['commands']: lines.append('    '+json.dumps(cmd,ensure_ascii=False))
        for name in a.get('create',[]): lines.append('    Write: '+str(Path(a['project'])/name))
        if a['mode']=='configuration-only':
            suffix={'api':'providers.json','mcp':a['id']+'.json','skill':'ai-workstation-architect/'}[a['kind']]
            lines.append('    Export: '+str(HOME/'exports'/'RUN_ID'/a['id']/suffix))
    lines.append('Plan SHA256: '+p['digest'])
    lines.append('Model recommendations: '+json.dumps(p['model_recommendations']))
    lines.append('Checked means included in the proposed plan, not installed. Transitive dependencies and vendor prompts may vary.')
    return '\n'.join(lines)+'\n'

def show_plan(p):
    print(checklist(p),end='')

def approve(p):
    if not sys.stdin.isatty(): raise PermissionError('Installation requires an interactive human approval. Use the web dashboard or terminal.')
    show_plan(p); phrase='INSTALL '+p['digest'][:12]; return p['digest'] if input('Type '+phrase+' to approve this exact plan: ')==phrase else None
def git_env(): return {**os.environ,'GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':os.devnull,'GIT_TERMINAL_PROMPT':'0','GIT_ALLOW_PROTOCOL':'https:file'}
def git(args,**kw): return safe_run(['git','-c','core.hooksPath='+os.devnull,'-c','protocol.ext.allow=never',*args],env=git_env(),**kw)
def state(): return read_json(HOME/'state.json') if (HOME/'state.json').exists() else {'runs':[]}
def save_state(s): write_json(HOME/'state.json',s)
def offline_file(folder,a,manifest):
    rel=manifest.get('files',{}).get(a['id']); folder=Path(folder).resolve()
    if not rel or not isinstance(rel,dict): raise ValueError('Offline bundle missing '+a['id'])
    path=(folder/rel['file']).resolve()
    if path.parent!=folder or not path.is_file() or sha_file(path)!=rel['sha256']: raise ValueError('Offline bundle failed integrity check: '+a['id'])
    return path
def sha_file(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()
def config_action(a,dest):
    dest.mkdir(parents=True,exist_ok=True); k=a['kind']; i=a['id']
    if k=='api': write_json(dest/'providers.json',{'providers':providers(),'local_endpoints':{'Ollama':'http://127.0.0.1:11434','LM Studio':'http://127.0.0.1:1234/v1'},'instruction':'Set API keys using vendor login, OS credential manager, or session environment. Do not paste keys into AI chat or commit them. Presence is not authentication.'})
    elif k=='mcp':
        name=i.removeprefix('mcp-'); url=a.get('url'); spec={'url':url} if url else {'command':a['command'],'args':a['args']}
        op={'type':'remote','url':url,'enabled':False} if url else {'type':'local','command':[a['command'],*a['args']],'enabled':False}
        write_json(dest/(i+'.json'),{'claude_or_generic':{'mcpServers':{name:({'type':'http',**spec} if url else spec)}},'opencode':{'mcp':{name:op}},'codex_command':['codex','mcp','add',name,'--url',url] if url else ['codex','mcp','add',name,'--',a['command'],*a['args']],'note':'Review trust, authentication, scope and client version before applying. No secrets or automatic activation.'})
    elif k=='skill':
        # Copy the complete skill payload; no live agent config is overwritten.
        target=dest/'ai-workstation-architect'; target.mkdir(exist_ok=False)
        for f in ['SKILL.md','README.md','scripts','catalog']:
            src=ROOT/f; shutil.copytree(src,target/f,ignore=shutil.ignore_patterns('__pycache__')) if src.is_dir() else shutil.copy2(src,target/f)
def apply(p,approval,bundle=None,emit=print):
    validate(p)
    if not approval or not secrets.compare_digest(approval,p['digest']): raise PermissionError('Exact plan not approved')
    if p['offline'] and not bundle and any(x['kind']=='repository' for x in p['actions']): raise ValueError('Offline plan requires --bundle')
    HOME.mkdir(parents=True,exist_ok=True); lock=HOME/'install.lock'
    try: lock.mkdir()
    except FileExistsError: raise RuntimeError('Another operation or stale lock exists: '+str(lock))
    try:
        s=state(); run={'id':dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+secrets.token_hex(3),'plan':p,'results':[]}; s['runs'].append(run); save_state(s)
        manifest=read_json(Path(bundle)/'manifest.json') if bundle else {}; dest=HOME/'exports'/run['id']
        for a in p['actions']:
            i=a['id']; k=a['kind']; result={'id':i,'status':'pending','owned_paths':[]}; run['results'].append(result); save_state(s); emit(f"[{i}] {a['mode']}")
            try:
                if a['mode'] in ('manual','existing'): result['status']=a['mode']
                elif k=='starter':
                    starter.install(a,result,lambda: save_state(s))
                elif k=='repository':
                    path=repo_path(i)
                    if path.exists(): result.update(status='existing',note='Destination exists; no overwrite.')
                    else:
                        src=str(offline_file(bundle,a,manifest)) if p['offline'] else a['url']+'.git'; path.parent.mkdir(parents=True,exist_ok=True); result['owned_paths'].append(str(path)); save_state(s)
                        git(['clone','--no-recurse-submodules',src,str(path)],check=True,timeout=1800); result.update(status='source-cloned',revision=git(['-C',str(path),'rev-parse','HEAD'],capture_output=True,text=True,check=True,timeout=10).stdout.strip(),security_review=inspect_repo(path))
                elif k in ('api','mcp','skill'):
                    target=dest/i; result['owned_paths']=[str(target)]; save_state(s); config_action(a,target); result.update(status='exported')
                elif k=='venv' and venv_path(i).exists(): result.update(status='existing',note='Venv exists; no overwrite.')
                else:
                    if k=='venv': result['owned_paths'].append(str(venv_path(i))); save_state(s)
                    if (k in ('native','npm') and a.get('exe') and shutil.which(a['exe'])
                            and not (i == 'node' and 'npm' in a['commands'][0] and not shutil.which('npm'))): result.update(status='existing',note='Detected after plan creation; unchanged.')
                    elif k=='extension' and any(x.lower()==a['commands'][0][-1].lower() for x in probe(['code','--list-extensions']).splitlines()): result.update(status='existing')
                    else:
                        if k=='model' and i.removeprefix('model:') in {line.split()[0] for line in probe(['ollama','list']).splitlines() if line.split()}: result.update(status='existing',note='Model already in shared Ollama store.'); save_state(s); continue
                        for c in a['commands']: safe_run(c,check=True,timeout=3600,env={key:val for key,val in os.environ.items() if key not in set(ENV_KEYS.values())|{'GITHUB_TOKEN','OPENROUTER_API_KEY','AWS_SECRET_ACCESS_KEY','AWS_SESSION_TOKEN'}})
                        result['status']='command-completed'; result['note']='Command succeeded; use doctor and vendor smoke test to validate functionality.'
                emit('  '+result['status'])
            except (OSError,ValueError,subprocess.SubprocessError) as exc: result.update(status='failed',note=str(exc)[:500]); emit('  FAILED: '+result['note'])
            save_state(s)
        return run
    finally: lock.rmdir()
def discover():
    """Rank public GitHub search results by stars across AI-focused topics; no code execution."""
    collected={}; token=os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN'); errors=[]
    for profile,topic in TOPICS.items():
        for page in (1,2):
            q=urllib.parse.urlencode({'q':f'topic:{topic} stars:>100 archived:false fork:false','sort':'stars','order':'desc','per_page':100,'page':page})
            headers={'Accept':'application/vnd.github+json','User-Agent':'AIWA-catalog'}
            if token: headers['Authorization']='Bearer '+token
            try:
                with urllib.request.urlopen(urllib.request.Request('https://api.github.com/search/repositories?'+q,headers=headers),timeout=25) as r: data=json.load(r)
                for item in data.get('items',[]):
                    name=item.get('full_name');
                    if not valid_repo(name) or item.get('archived') or item.get('fork'): continue
                    k=name.lower(); row=collected.setdefault(k,{'id':name,'url':'https://github.com/'+name,'categories':[],'kind':'repository','mode':'source-only','verification':'github-metadata-only','stars':item.get('stargazers_count',0),'license':(item.get('license') or {}).get('spdx_id'),'pushed_at':item.get('pushed_at'),'archived':False}); row['categories'].append(profile)
            except (OSError,ValueError) as exc: errors.append(profile+' page '+str(page)+': '+str(exc))
            time.sleep(2 if token else 7)
    ranked=sorted(collected.values(),key=lambda r:(-r['stars'],r['id'].lower()))[:1000]
    if len(ranked)==1000 and not errors: write_json(HOME/'live-catalog.json',ranked)
    elif ranked: write_json(HOME/'partial-live-catalog.json',ranked)
    return {'count':len(ranked),'complete_1000':len(ranked)==1000 and not errors,'saved_to':str(HOME/('live-catalog.json' if len(ranked)==1000 and not errors else 'partial-live-catalog.json')) if ranked else None,'errors':errors,'method':'stars descending among results of 22 paginated topic queries, not global ranking'}
def bundle_create(p,folder):
    validate(p); folder=Path(folder).resolve(); folder.mkdir(parents=True,exist_ok=True); m={'format':1,'files':{},'note':'Git source bundles only; package installers and model weights not included.'}
    for a in p['actions']:
        if a['kind']!='repository': continue
        name=a['id'].replace('/','--')+'-'+hashlib.sha256(a['id'].encode()).hexdigest()[:10]+'.bundle'; f=folder/name
        if f.exists(): raise ValueError('Bundle already exists: '+name)
        with tempfile.TemporaryDirectory() as temp:
            mirror=Path(temp)/'repo.git'; git(['clone','--mirror',a['url']+'.git',str(mirror)],check=True,timeout=1800); git(['-C',str(mirror),'bundle','create',str(f),'--all'],check=True,timeout=1800)
        m['files'][a['id']]={'file':name,'sha256':sha_file(f)}; write_json(folder/'manifest.json',m)
    write_json(folder/'manifest.json',m); return m
def check_result(a,r):
    k=a['kind']; status=r['status']; i=a['id']; paths=r.get('owned_paths',[])
    if status=='failed': return 'failed','Installation failed'
    if status=='manual': return 'manual','Manual setup required'
    if status=='pending': return 'unverified','Interrupted or pending'
    if k=='starter':
        x=starter.action(a['project'])
        if x['mode']!='existing' or x['manifest']!=a['manifest']: return 'failed','Project kit incomplete or modified'
        return 'passed','Project instructions and skills match bundled files. Agent behavior requires a live check.'
    if k=='repository': return 'unverified','Source checkout only; not an operational installation'
    if k in ('api','mcp','skill'): return 'unverified','Export only; activation/authentication not tested'
    if k=='venv':
        exe=venv_python(venv_path(i)); ok=probe([str(exe),'-m','pip','check']); return ('passed','pip dependency check passed') if 'No broken requirements found' in ok else ('failed','venv dependency check did not pass')
    if k=='model':
        ok=i.removeprefix('model:') in {l.split()[0] for l in probe(['ollama','list']).splitlines() if l.split()}; return ('unverified' if ok else 'failed','Model present; inference not tested' if ok else 'Model not listed')
    if k in ('native','npm'):
        exe=a.get('exe'); out=probe([exe,'--version']) if exe else ''; return ('passed','Version command completed: '+out[:150]) if out else ('unverified','Version command not confirmed')
    if k=='extension': return 'unverified','Extension activation not tested'
    if k=='container': return 'unverified','Image pulled; service not started'
    return 'unverified','No smoke test available'
def doctor():
    s=state(); last=s['runs'][-1] if s['runs'] else None; rows=[]
    if last:
        actions={a['id']:a for a in last['plan']['actions']}
        for r in last['results']:
            health,detail=check_result(actions[r['id']],r); rows.append({**r,'health':health,'health_detail':detail,'owned_paths_exist':all(Path(x).exists() for x in r.get('owned_paths',[]))})
    return {'hardware':hardware(),'providers':providers(),'last_run':None if not last else {'id':last['id'],'results':rows,'health':health_score(rows)},'runtime_versions':{x:probe([x,'--version'])[:200] for x in ['git','node','npm','docker','ollama','nvidia-smi'] if shutil.which(x)},'note':'Version/dependency checks are not full end-to-end validation.'}
def rollback(run_id):
    s=state(); runs=[r for r in s['runs'] if r['id']==run_id];
    if not runs: raise ValueError('Unknown run')
    r=runs[0]; paths=set(x for a in r['results'] for x in a.get('owned_paths',[])); approved=[]
    for x in paths:
        path=Path(x).resolve(); root=HOME.resolve();
        if not any(path.is_relative_to(root/sub) and path!=root/sub for sub in ['repos','venvs','exports']): raise ValueError('Unsafe rollback path')
        if any(x in y.get('owned_paths',[]) for later in s['runs'][s['runs'].index(r)+1:] for y in later['results']): raise ValueError('Path referenced by a later run: '+x)
        approved.append(path)
    project_files=[]
    for item in r['results']:
        if item['id']=='autopilot-kit' and item.get('created_files'):
            a=next(v for v in r['plan']['actions'] if v['id']==item['id'])
            project_files=list(starter.rollback_files(a,item))
            print('Unmodified project kit files to quarantine (edits and memory remain):',*project_files,sep='\n')
    print('Rollback moves owned files to quarantine, not deletion. External system packages, npm, images, extensions, models remain.'); print('\n'.join(map(str,approved)))
    if not sys.stdin.isatty() or input('Type ROLLBACK '+run_id+': ')!='ROLLBACK '+run_id: raise PermissionError('Rollback not approved')
    q=HOME/'quarantine'/run_id; q.mkdir(parents=True,exist_ok=False)
    for x in approved:
        if x.exists(): dest=q/x.relative_to(HOME); dest.parent.mkdir(parents=True,exist_ok=True); shutil.move(str(x),str(dest))
    for x in project_files:
        dest=q/'project'/x.relative_to(Path(a['project']))
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.move(str(x),str(dest))
    r['rolled_back']=True; save_state(s)
def cli():
    ap=argparse.ArgumentParser(description=__doc__); sub=ap.add_subparsers(dest='cmd',required=True)
    for x in ['scan','catalog','discover','doctor','providers','tui','web','history']: sub.add_parser(x)
    p=sub.add_parser('plan'); p.add_argument('--mode',choices=['manual','autopilot']); p.add_argument('--project'); p.add_argument('--profiles',nargs='+',choices=PROFILES,default=['ai-engineering']); p.add_argument('--level',choices=LIMITS,default='base'); p.add_argument('--include',nargs='*'); p.add_argument('--exclude',nargs='*'); p.add_argument('--model',action='append'); p.add_argument('--live',action='store_true'); p.add_argument('--offline',action='store_true'); p.add_argument('--out',default='aiwa-plan.json')
    p=sub.add_parser('checklist'); p.add_argument('plan'); p.add_argument('--out')
    p=sub.add_parser('apply'); p.add_argument('plan'); p.add_argument('--bundle')
    p=sub.add_parser('bundle'); p.add_argument('plan'); p.add_argument('folder')
    for x in ['rollback','uninstall']: p=sub.add_parser(x); p.add_argument('run_id')
    for x in ['repair','update','resume']: p=sub.add_parser(x); p.add_argument('run_id'); p.add_argument('--out',default='aiwa-maintenance-plan.json')
    p=sub.add_parser('export-profile'); p.add_argument('plan'); p.add_argument('out')
    p=sub.add_parser('import-profile'); p.add_argument('profile'); p.add_argument('--out',default='aiwa-plan.json')
    p=sub.add_parser('install-skill'); p.add_argument('client',choices=['codex','claude','opencode','gemini'])
    p=sub.add_parser('add-mcp'); p.add_argument('client',choices=['codex','claude','gemini']); p.add_argument('server',choices=[x['id'] for x in tools() if x['kind']=='mcp' and x.get('url')])
    p=sub.add_parser('store-key'); p.add_argument('provider',choices=ENV_KEYS)
    p=sub.add_parser('run-agent'); p.add_argument('provider',choices=ENV_KEYS); p.add_argument('agent',choices=['codex','claude','opencode','gemini'])
    p=sub.add_parser('init-project'); p.add_argument('folder'); p.add_argument('--out',default='project-plan.json')
    a=ap.parse_args()
    if a.cmd=='scan': print(json.dumps(hardware(),indent=2))
    elif a.cmd=='catalog': print(json.dumps({'profiles':PROFILES,'repositories':catalog(),'tools':tools()},indent=2))
    elif a.cmd=='discover': print(json.dumps(discover(),indent=2))
    elif a.cmd=='doctor': print(json.dumps(doctor(),indent=2))
    elif a.cmd=='providers': print(json.dumps(providers(),indent=2))
    elif a.cmd=='history': print(json.dumps(state(),indent=2))
    elif a.cmd=='init-project':
        p=make_plan(['mcp-agents'],'base',only=['autopilot-kit'],project=a.folder)
        show_plan(p)
        if p['actions'][0]['mode']=='manual': return 1
        write_json(a.out,p); print('Review and apply with: apply',a.out)
    elif a.cmd=='plan':
        if a.mode:
            ids = setup_ids(a.mode, a.profiles, a.level, a.live)
            ids = [i for i in dict.fromkeys(ids + (a.include or [])) if i not in (a.exclude or [])]
            p = guided_plan(a.profiles, a.level, a.mode, ids, live=a.live, offline=a.offline,
                            model_tags=a.model, project=a.project)
        else:
            p = make_plan(a.profiles,a.level,a.exclude,a.include,a.live,a.model,a.offline,project=a.project)
        write_json(a.out,p)
        show_plan(p)
        print('Saved',a.out)
    elif a.cmd=='checklist':
        p=read_json(a.plan); validate(p); content=checklist(p)
        if a.out: Path(a.out).write_text(content,encoding='utf-8'); print('Saved',a.out)
        else: print(content,end='')
    elif a.cmd=='apply': p=read_json(a.plan); r=apply(p,approve(p),a.bundle); print(json.dumps(r['results'],indent=2)); return 1 if any(x['status']=='failed' for x in r['results']) else 0
    elif a.cmd=='bundle':
        p=read_json(a.plan); show_plan(p)
        if not sys.stdin.isatty() or input('Type BUNDLE '+p['digest'][:12]+' to download source bundles: ')!='BUNDLE '+p['digest'][:12]: raise PermissionError('Bundle download not approved')
        print(json.dumps(bundle_create(p,a.folder),indent=2))
    elif a.cmd in ('rollback','uninstall'): rollback(a.run_id)
    elif a.cmd in ('repair','update','resume'):
        r=next((r for r in state()['runs'] if r['id']==a.run_id),None)
        if not r: raise ValueError('Unknown run')
        old=r['plan']; done={x['id'] for x in r['results'] if x['status'] not in ('failed','pending')}; selected=[x['id'] for x in old['actions'] if a.cmd=='update' or x['id'] not in done]; p=make_plan(old['profiles'],old['level'],project=next((x['project'] for x in old['actions'] if x['kind']=='starter'),None),live=old.get('live_catalog',False),offline=old.get('offline',False),only=[x for x in selected if not x.startswith('model:')],model_tags=[x.removeprefix('model:') for x in selected if x.startswith('model:')]); write_json(a.out,p); show_plan(p); print('Maintenance plan saved; existing installs are deliberately not upgraded or overwritten automatically. Review vendor commands for in-place updates; quarantine failed owned paths before retry.')
    elif a.cmd=='tui':
        p=tui_plan()
        r=apply(p,approve(p))
        print(json.dumps(r['results'],indent=2))
        return int(any(x['status']=='failed' for x in r['results']))
    elif a.cmd=='export-profile': p=read_json(a.plan); validate(p); write_json(a.out,portable(p)); print('Saved',a.out)
    elif a.cmd=='import-profile':
        x=read_json(a.profile); p=make_plan(x['profiles'],x['level'],only=x['ids'],model_tags=x.get('models',[]),live=True); missing=set(x['ids'])-{v['id'] for v in p['actions']}; print('Missing catalog IDs:',sorted(missing)); write_json(a.out,p); show_plan(p)
    elif a.cmd=='install-skill':
        root=Path.home()/({'codex':'.agents/skills','claude':'.claude/skills','opencode':'.config/opencode/skills','gemini':'.gemini/skills'}[a.client]); dest=root/'ai-workstation-architect'; print('Copy skill to',dest)
        if dest.exists(): raise ValueError('Skill already exists; back it up before replacing.')
        if not sys.stdin.isatty() or input('Type INSTALL SKILL: ')!='INSTALL SKILL': raise PermissionError('Not approved')
        dest.mkdir(parents=True)
        for f in ['SKILL.md','README.md','scripts','catalog']:
            src=ROOT/f; shutil.copytree(src,dest/f,ignore=shutil.ignore_patterns('__pycache__')) if src.is_dir() else shutil.copy2(src,dest/f)
        print('Skill copied. Restart client and verify discovery.')
    elif a.cmd=='add-mcp':
        t=next(x for x in tools() if x['id']==a.server); name='aiwa-'+t['id'].removeprefix('mcp-'); url=t['url']
        cmds={'codex':['codex','mcp','add',name,'--url',url],'claude':['claude','mcp','add','--transport','http',name,'--scope','user',url],'gemini':['gemini','mcp','add','--transport','http','--scope','user',name,url]}
        cmd=cmds[a.client]; print('Register remote server:',json.dumps(cmd)); print('This enables an external MCP service; review its trust and data-sharing policy. Use the client’s normal tool confirmations.')
        if not sys.stdin.isatty() or input('Type ADD MCP '+name+': ')!='ADD MCP '+name: raise PermissionError('Not approved')
        # Avoid replacing a pre-existing server; client must list successfully first.
        listed=safe_run([a.client,'mcp','list'],capture_output=True,text=True,timeout=30)
        if listed.returncode!=0 or name in listed.stdout or name in listed.stderr: raise ValueError('Server already present or client listing failed; no modification made.')
        safe_run(cmd,check=True,timeout=60); print('Registered. Use client MCP listing and authentication workflow to validate.')
    elif a.cmd in ('store-key','run-agent'):
        try: import keyring
        except ImportError: raise RuntimeError('Install Python keyring with a secure OS backend separately, or use vendor login/session environment.')
        backend=keyring.get_keyring(); module=type(backend).__module__
        if not module.startswith(('keyring.backends.Windows','keyring.backends.macOS','keyring.backends.SecretService','keyring.backends.kwallet')): raise RuntimeError('Secure OS credential backend not confirmed; refusing to store/retrieve secrets.')
        key=ENV_KEYS[a.provider]
        if a.cmd=='store-key':
            if not sys.stdin.isatty(): raise PermissionError('Interactive secret entry required')
            value=getpass.getpass('API key (hidden): ')
            if not value: raise ValueError('Empty credential')
            keyring.set_password('AIWA',key,value); print('Stored in OS keyring')
        else:
            if not sys.stdin.isatty() or input('Type LAUNCH '+a.agent+': ')!='LAUNCH '+a.agent: raise PermissionError('Not approved')
            value=keyring.get_password('AIWA',key)
            if not value: raise ValueError('Credential not stored')
            return safe_run([a.agent],env={**os.environ,key:value}).returncode
    elif a.cmd=='web':
        from dashboard import serve; serve()
    return 0
if __name__=='__main__':
    try: sys.exit(cli())
    except (ValueError,PermissionError,RuntimeError,OSError,KeyError,IndexError,subprocess.SubprocessError) as e: print('AIWA:',e,file=sys.stderr); sys.exit(2)
