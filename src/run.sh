#!/usr/bin/env bash
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
python "$SRC/read_sav.py" > /tmp/meta.log
gcc -O3 "$SRC/decode.c" -o /tmp/decode
python - <<'PY'
import json,subprocess
for s in ['WVS','EVS']:
    m=json.load(open('/tmp/'+s+'.json')); d=m['idx']
    with open('/tmp/'+s+'.csv','w') as f:
        f.write(','.join(d)+'\n'); f.flush()
        subprocess.run(['/tmp/decode','/tmp/'+s+'.bin',str(m['nslots']),str(d['S003']),str(d['S020']),*map(str,d.values())],stdout=f,check=True)
PY
python "$SRC/clean.py"
