import json
s=json.load(open('results.json'))
r=s['summary'];p=s['comparisons']
def bylot(prefix,index='label'):
 return [r[prefix+str(k)][ch][index]for k in range(5)]
for ch,i in [('clock','0'),('mean','1')]:
 print(ch)
 for prefix in ['train','first','second']:
  print(prefix,bylot(prefix),[[y['ref']for y in x]for x in bylot(prefix,'obs')])
 for kind in ['fresh','combined']:
  print(kind,[p[str(k)][i][kind]['label']for k in range(5)])
 print('earliest change',max(z[i]['early']for z in p.values()))
 for prefix in ['three','thirdless']:
  print(prefix,[r[prefix+str(k)][ch]['label']for k in (1,2)])
 print('false',[k for k,z in r.items()if z['want']==5 and z[ch]['label']!=5])
for group in [['train'+str(i)for i in range(5)],['three1','three2']]:
 for j in range(len(r[group[0]]['enclosure'])):
  print(group[0],j,[(min(q),max(q))for q in zip(*(r[k]['enclosure'][j]for k in group))])
print('Q drift',max(z['drift']for z in r.values()))
