x=[list(map(float,line.split())) for line in open("traces.txt")]
for h in [.5,.25]:
 for i in range(13):
  a=[r for r in x if r[0]==h and r[1]==i]
  assert len(a)==161
  start,mid,end=a[0],a[80],a[-1]
  print(h,i,'L2 TV wave/E energy_drift charge_drift H20 at 0,640,1280 aligned', *['%.6g'%v for v in [*end[2:4],sum(end[19:21])/start[14],max(abs(r[14]/start[14]-1) for r in a),max(abs(r[8]-1) for r in a),start[5],mid[5],end[5],end[-1]]])
  if i==1: assert end[2]<1e-7
