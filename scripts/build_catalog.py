"""Build a balanced offline shortlist; not a live popularity ranking."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
EXCLUDE=set('UKPLab/sentence-transformers jerryjliu/llama_index microsoft/DeepSpeed ggerganov/whisper.cpp sst/opencode comfyanonymous/ComfyUI NationalSecurityAgency/ghidra amangeldi/MoviePy polarsource/polar erpnext/erpnext returntocorp/semgrep janhq/jan nvidia/Audio2Face-3D NVIDIA/instant-ngp getcursor/cursor openai/whisper BAAI/bge-m3 asafaya/bert-base-arabic obsidianmd/obsidian-releases google/generative-ai-python lmstudio-ai/lms subtitlesai/subtitles-ai yuvalsuede/ai-qa-mcp-server lakeraai/pint-guardrails apache/incubator-devlake'.lower().split())
# keep canonical whisper in content list
EXCLUDE.remove('openai/whisper')
groups={}; seen={}; aliases={}
for line in (ROOT/'catalog/seeds.txt').read_text().splitlines():
    if line.startswith('#') or '|' not in line: continue
    c,names=line.split('|',1); c=c.strip(); groups[c]=[]
    for name in names.split():
        k=name.lower()
        if k in EXCLUDE: continue
        if k in seen:
            seen[k]['categories'].append(c); continue
        item={'id':name,'url':'https://github.com/'+name,'categories':[c],'kind':'repository','verification':'unverified_seed','stars':None,'license':None,'mode':'source-only'}
        seen[k]=item; groups[c].append(item)
# Round robin preserves representation, not star ranking.
items=[]
while len(items)<500 and any(groups.values()):
    for g in groups.values():
        if g and len(items)<500: items.append(g.pop(0))
assert len(items)==500
for i,x in enumerate(items,1): x['curated_order']=i
(ROOT/'catalog/repositories.json').write_text(json.dumps(items,indent=2)+'\n')
