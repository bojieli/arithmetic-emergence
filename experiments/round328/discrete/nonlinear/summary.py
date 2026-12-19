from score import *
for d in ('1','2','4','8'):
 G=json.loads(Path(d+'.json').read_text())
 print('d',d,'tau',tau,'max linear err',max(abs(z['score']-limits[d][tag][key.split('/')[-1]]['score']) for key,g in G.items() if key.split('/')[1]=='0' for tag,z in g.items()))
 for key,g in G.items():
  c=Counter(z['state'] for tag,z in g.items() if tag!='01234')
  v=g['01234']
  print(d,key,v['state'],v['score'],c[1],c[0],c[-1])
