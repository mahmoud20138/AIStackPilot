"""Build a balanced offline shortlist; not a live popularity ranking."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
EXCLUDE=set('UKPLab/sentence-transformers jerryjliu/llama_index microsoft/DeepSpeed ggerganov/whisper.cpp sst/opencode comfyanonymous/ComfyUI NationalSecurityAgency/ghidra amangeldi/MoviePy polarsource/polar erpnext/erpnext returntocorp/semgrep janhq/jan nvidia/Audio2Face-3D NVIDIA/instant-ngp getcursor/cursor openai/whisper BAAI/bge-m3 asafaya/bert-base-arabic obsidianmd/obsidian-releases google/generative-ai-python lmstudio-ai/lms subtitlesai/subtitles-ai yuvalsuede/ai-qa-mcp-server lakeraai/pint-guardrails apache/incubator-devlake'.lower().split())
EXCLUDE.remove('openai/whisper')
seen={}; items=[]
def read_groups(file):
    groups={}
    for line in (ROOT/'catalog'/file).read_text().splitlines():
        if line.startswith('#') or '|' not in line: continue
        c,names=line.split('|',1); c=c.strip(); groups[c]=[]
        for name in names.split():
            k=name.lower()
            if k in EXCLUDE: continue
            if k in seen:
                if c not in seen[k]['categories']: seen[k]['categories'].append(c)
                continue
            item={'id':name,'url':'https://github.com/'+name,'categories':[c],'kind':'repository','verification':'unverified_seed','stars':None,'license':None,'mode':'source-only'}
            seen[k]=item; groups[c].append(item)
    return groups
def take(groups,cap):
    while len(items)<cap and any(groups.values()):
        for g in groups.values():
            if g and len(items)<cap: items.append(g.pop(0))
# Preserve the original 500 order and names. Fill the expansion from remaining
# curated seeds and then from public GitHub topic-search candidates.
curated=read_groups('seeds.txt')
take(curated,500)
take(curated,1000)
new=read_groups('discovered.txt')
take(new,1000)
assert len(items)==1000
for i,x in enumerate(items,1): x['curated_order']=i
(ROOT/'catalog/repositories.json').write_text(json.dumps(items,indent=2)+'\n')
