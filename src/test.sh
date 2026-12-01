#!/usr/bin/env bash
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
gcc -O3 "$SRC/decode_test.c" -o /tmp/decode_test
python - <<'PY2'
import json,subprocess
for s in ['WVS','EVS']:
 m=json.load(open('/tmp/'+s+'.json'));d=m['idx']
 with open('/tmp/'+s+'_test.csv','w') as f:
  f.write(','.join(d)+'\n');f.flush()
  subprocess.run(['/tmp/decode_test','/tmp/'+s+'.bin',str(m['nslots']),str(d['S003']),str(d['S020']),*map(str,d.values())],stdout=f,check=True)
PY2
