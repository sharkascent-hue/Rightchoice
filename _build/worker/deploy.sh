#!/bin/bash
set -e
SP=/tmp/claude-0/-home-user-almlab/a6ab916c-7414-5b12-909c-520d55773a7d/scratchpad; cd $SP/worker
rm -rf mods site && cp -r /home/user/almlab/rightchoice site && rm -rf site/_build
python3 - <<'PY'
import os,shutil
files=sorted(os.path.join(d,f) for d,_,fs in os.walk('site') for f in fs)
types={'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'application/javascript; charset=utf-8','.xml':'application/xml','.txt':'text/plain; charset=utf-8','.webmanifest':'application/manifest+json','.webp':'image/webp','.png':'image/png','.jpg':'image/jpeg'}
os.makedirs('mods');imp=[];ent=[]
for i,f in enumerate(files):
  ext=os.path.splitext(f)[1]; m='.bin' if ext in('.webp','.png','.jpg') else '.txt'
  shutil.copy(f,f'mods/{i}{m}'); imp.append(f'import f{i} from "./mods/{i}{m}";'); ent.append(f'  "/{f[5:]}": [f{i}, "{types[ext]}"],')
old=open('index.js').read(); tail=old[old.index('\n// ---- routing'):]
open('index.js','w').write("\n".join(imp)+"\nconst FILES = {\n"+"\n".join(ent)+"\n};\n"+tail)
PY
rm -rf site
CLOUDFLARE_API_TOKEN=dummy npx -y wrangler@3.99.0 deploy 2>&1 | grep -E "Uploaded|ERROR"
