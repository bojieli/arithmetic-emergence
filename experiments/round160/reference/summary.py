import json
from pathlib import Path
s,d=json.loads(Path('scores.json').read_text())
a=[s[str(i)]for i in range(30)]
for ch in ['clock','mean']:
 for j in range(2):
  print(ch,'raw'if j==0 else 'local',sum(v[ch][j][0]==v['want']for v in a),'of',len(a),'min margin',min(v[ch][j][1]for v in a),'max abs phase error',max(abs(v[ch][j][2])for v in a))
 print(ch,'paired',sum(z['want']==z[ch][0] for z in d[:15]),'of 15','max abs phase error',max(abs(z[ch][2])for z in d[:15]))
 print(ch,'control thresholds',max(s[str(i)][ch][0][1]for i in [30,31,32,33,34,39,40,41]))
 print(ch,'paired controls',[z[ch][0]for z in d[15:19]])
 print(ch,'common drift, relative drift, clean stable, symmetry collision',[z[ch][0]for z in d[19:]])
 print(ch,'single control answers',[s[str(i)][ch][1][0]for i in [30,31,32,33,34,39,40,41]])
 print(ch,'single extra',[s[str(i)][ch][1][0]for i in [35,36,37,38,42,43]])
print('reference floor',min(min(z['references'])for z in a))
