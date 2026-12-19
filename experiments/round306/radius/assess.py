from choose import *
g=json.loads(Path('bounds.json').read_text())
rad=g['radius']
def norm(y):return math.sqrt(sum(u*u for u in y))
V=[[x/norm(v) for x in v] for v in g['curve']]
def assess(row,tag):
 vals=[row[str(t)] for t in times]
 y=[v[2] for v in vals]
 err=norm([max(abs(x-s) for s in v) for v,x in zip(vals,y)])
 n=norm(y)
 c=max(abs(sum(u*v for u,v in zip(y,q))) for q in V)/n
 d=math.sqrt(max(0,2-2*c))
 margin=(rad-d)*(1 if tag==r['ref'] else -1)
 arc=2*math.sin(math.asin(err/n)/2) if err<n else 2
 robust=margin-arc
 noise=max(0,(math.sin(2*math.asin(max(margin,0)/2))*n-err)/math.sqrt(len(y)))
 return dict(distance=d,margin=margin,bound=robust,norm=n,shift=arc,noise=noise)
def run():
 out={}
 for key,rows in json.loads(Path('held.json').read_text()).items():
  result={tag:assess(row,tag) for tag,row in rows.items()}
  pos=result[r['ref']]
  limit=min(result,key=lambda tag:result[tag]['bound'])
  fp=sum(r['classes'][k] for k,x in result.items() if k!=r['ref'] and x['margin']<0)
  un=sum(r['classes'][k] for k,x in result.items() if x['bound']<0)
  mn=min(x['margin'] for x in result.values())
  noise=min(x['noise'] for x in result.values())
  out[key]=dict(labels=result,limit=limit,fp=fp,uncertified=un,exact=mn,noise=noise)
  print(key,'positive',round(pos['margin'],6),'min',round(mn,6),'fp',fp,'bound',limit,round(result[limit]['bound'],6),un,'noise',round(noise,7))
 Path('summary.json').write_text(json.dumps(out))
if __name__=='__main__':run()
