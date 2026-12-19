from calc import *
from assess import assess,rad
out={}
for d in (1,2,3):
 bank={str(R):[calcval[2] for calcval in calc(r['ref'],R,d).values()] for R in range(36,81)}
 for R in ({1:[37,79],2:[37,43],3:[36]}[d]):
  rows={tag:calc(tag,R,d) for tag in tags}
  dist={tag:min(D([q[2] for q in row.values()],v) for v in bank.values()) for tag,row in rows.items()}
  lim=min((v,tag) for tag,v in dist.items() if tag!=r['ref'])
  selected=list(dict.fromkeys([r['ref'],'01034','00000',lim[1]]))
  out[f'{d}/{R}']=dict(bank=bank,free={tag:rows[tag] for tag in selected},dist=dist,closest=lim[1],selected=selected)
  print(d,R,lim,'smooth target',assess(rows[r['ref']],r['ref'])['margin'],flush=True)
Path('forecast.json').write_text(json.dumps(out))
