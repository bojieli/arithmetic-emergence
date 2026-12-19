from analyze import *
def measured(d):
 u,b,v,z,j=load(f'c{d}',d)
 dt=.2/d
 i=max(range(len(u)),key=u.__getitem__)
 peak=dt*(i+.5*(u[i-1]-u[i+1])/(u[i-1]-2*u[i]+u[i+1]))
 ids=range(ceil((peak-5)/dt),floor((peak+5)/dt)+1)
 y=[u[k] for k in ids]
 a=[(u[k+1]-u[k-1])/(2*dt) for k in ids]
 m=dot(a,y)/dot(y,y)
 dy=[q-m*s for q,s in zip(a,y)]
 def sub(x):return [.032**2*x[k] for k in ids]
 def delay(q):return -dot(dy,q)/dot(dy,dy)
 def norm(q):return sqrt(dt*dot(q,q))
 def comp(q):
  shift=delay(q)
  gain=(dot(y,q)+shift*dot(y,a))/dot(y,y)
  resid=[w-B*gain+C*shift for w,B,C in zip(q,y,a)]
  return dict(delay=shift,gain=gain,time_fraction=abs(shift)*norm(dy)/norm(q),
    norm=norm(q),residual=norm(resid)/norm(q))
 direct,scatter,saturate=map(sub,(v,z,j))
 combined=[s+t for s,t in zip(scatter,saturate)]
 total=[s+t for s,t in zip(direct,combined)]
 rec=dict(peak=peak,direct=comp(direct),feedback=comp(scatter),saturation=comp(saturate),combined=comp(combined),total=comp(total))
 if d<=16:
  p,n,bare=[load(f'e{d}-'+name,d)[0] for name in ('.0002','-.0002','0')]
  s=[(p[k]-n[k])/.0004-u[k] for k in ids]
  one=[(p[k]-bare[k])/.0002-u[k] for k in ids]
  error=diff(s,total)
  rec.update(measured=comp(s),one=comp(one),trace_error=norm(error)/norm(total),
    scaled=abs(delay(error))/sum(abs(delay(q)) for q in (direct,scatter,saturate)),relative=abs(delay(error)/delay(total)))
 print(d,*[round(rec[q]['delay']*1e6,7) for q in ('direct','feedback','saturation','combined','total','measured','one') if q in rec],
    round(rec['total']['time_fraction'],5),round(rec['total']['residual'],5),rec.get('relative'))
 return rec
if __name__=='__main__':
 if len(sys.argv)>1:
  for arg in sys.argv[1:]:measured(int(arg))
 else:
  records={d:measured(d) for d in (1,2,4,8,16,32)}
  Path('sign.json').write_text(json.dumps(records,indent=1))
