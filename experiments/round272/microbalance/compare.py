import json
for d,name in enumerate(['coarse','middle'],1):
 o=json.load(open(f'R260-{d}.json'))['16/10']['response']
 u=json.load(open(name+'.json'))
 a=u['1/gate'];b=u['1/extended']
 print(name,'R260 ratio',a['local']/o['theta'],a['centroid']/o['offset'])
 print(name,'exit vs local',a['exit']/a['local'],'local vs exit',a['local']/a['exit'],'neutral fraction',b['neutral']/b['exit'],'neutral/local',b['neutral']/b['local'],'gate received',a['total']/a['exit'])
 print(name,'max closure',max(abs(u['1/'+gate]['closure']/u['1/'+gate]['exit']) for gate in ['gate','extended']))
 print(name,'fifth step',a['exit5']/a['exit'],'null',u['0/gate']['exit']/a['exit'])
