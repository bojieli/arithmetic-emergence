import base64,gzip,json,subprocess
from pathlib import Path
name='1.25_0.5_0.125_1_1_4401.out'
s=f'names={[name]!r}\n'+Path('remote.py').read_text().replace("row['overlap']","0").replace('+(1 if i<3 else -1)*pair(15390)','')
cmd='cd /dev/shm/ae1692 && echo '+base64.b64encode(gzip.compress(s.encode())).decode()+' | base64 -d | gzip -dc | OPENBLAS_NUM_THREADS=1 python3'
d=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))[name]
ref=json.loads((Path('../../round1745/transfer/results/1692/cloudml')/name).read_text())
assert d[0]==json.loads((Path('../../round1692/pair/results/cloudml')/name).read_text())['sha256']
for r in d[1]:
 if r['n']==6:
  for i in range(3):
   row=next(x for x in ref if x['site']==r['site'] and x['i']==i and x['n']==6)
   assert abs(max(r['metrics'][i]['short'])-max(row['short']))<1e-6
   assert abs(r['metrics'][i]['peak']-row['peak'])<1e-8
  print(r['site'],'first pair replay passed')
