from run import *
def cycles(x,sign):
 pilot=signal(x[1][150:],6)
 written=signal(x[sign],6)
 a,b=angles(written),angles(pilot)
 ratio=[(u-v-a[0]+b[0])/math.tau for u,v in zip(a,b)]
 events=[]
 for i,(l,r) in enumerate(zip(ratio,ratio[1:])):
  if round(l)!=round(r):
   events.append(dict(t=.4*(i+1),delta=round(r)-round(l),amplitude=min(abs(written[j]) for j in [i,i+1]),projection=(written[i+1]*pilot[i+1].conjugate()).real*(-1)**sign/(abs(written[i+1])*abs(pilot[i+1]))))
 return dict(relative_turns=ratio[-1],transitions=events,late_turns=[ratio[j] for j in [240,270,300]])
if __name__=='__main__':
 rows=[]
 for d in [-1,0,1,2]:
  x=read(d)
  for j in [2,3]:
   y=cycles(x,j);rows.append(dict(d=d,sign=j,**y))
   print(d,j,round(y['relative_turns'],3),[(round(r['t'],1),r['delta']) for r in y['transitions']])
 Path('cycles.json').write_text(json.dumps(rows,indent=2)+'\n')
