from trial import *
def main():
 a=json.load(open('results.json'));b=json.load(open('folded.json'))
 assert max(a['stencil'].values())<3e-12
 assert max(z['div']for z in a['grid'])<1e-11
 t=a['grid'][-1]
 assert all(t[k]<.002 for k in ('fixed','boost_fixed','filtered','boost_filtered','off_remainder_error'))
 assert t['raw']>.1 and t['wrong']>.3 and t['boost_raw']>.9 and t['off_unmatched']>.8
 for g in b['rows']:
  x,y,z=g['peaks'][-3:]
  if g['recenter']or g['v']==[0,0,0]:
   assert all(3.98<u[k]/v[k]<4.02 for u,v in ((x,y),(y,z))for k in ('fixed','boost','off'))
  elif g['v'][2]:
   assert 1.9<y['fixed']/z['fixed']<2.2
 assert b['symmetry']['error']>.007
 out=[]
 for n in [16,32,64,128,256]:
  # Equal temporal frequencies with opposite signs and axial transfer.
  h=.2/n; peaks=[];divs=[]
  for r in range(5):
   for b in range(5 if r else 1):
    v=(0.,)*3; m=mass(r,b,v)
    w=sqrt(m+c2*.53**2)
    p=block(-w,[.53,0,0]);q=block(w,[.53,0,0])
    T,d=compare(r,b,n,v,p,q);divs.append(d)
    peaks.append(diff(T[1],kg(p,q,m)))
  # Unmatched folded x harmonics, for the improvement term only.
  x=(2*pi/5+.31*h,-.18*h,.47*h)
  K=[0,*[2*sin(t/2)/h for t in x]]
  out.append(dict(n=n,static_max=max(peaks),div=max(divs),raw_alias=norm(improvement(K)),filtered_alias=norm(improvement(K,filt(x)))))
 assert out[-1]['static_max']<.0002 and out[-1]['filtered_alias']<1e-6
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
