from pathlib import Path
exec(Path('../../round143/delivery/helpers.txt').read_text().split('data=json')[0])
def cubic(ref,p):
 j=bisect_left(ref,p)
 ids=range(j-2,j+2)
 assert 2<=j<=len(ref)-2
 return sum(.1*i*math.prod((p-ref[t])/(ref[i]-ref[t])for t in ids if t!=i) for i in ids)
for d in [8,16,24,32]:
 f=Path('../../round154/aperture/data.json') if d==8 else Path('../../round156/scale/data16.json') if d==16 else Path(f'data{d}.json')
 rows=json.load(open(f))
 def get(k,b):return next(r for j,r in rows if j[11]==k and j[3]==b)
 ref=angle(get(0,-1))
 def value(k,b,mode):return mode(ref,angle(get(k,b))[300])if mode else clock(get(k,b)[:301],ref)[1][-1]
 def gap(mode):return sum((value(k,-1,mode)-value(k,4,mode))*s for k,s in [(.1,1),(-.1,-1)])
 print(d,*[gap(fn)*1e6 for fn in [age,cubic,None]],(gap(cubic)-gap(None))*1e6)
