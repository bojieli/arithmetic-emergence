from matrix import *
k0=2*pi/20
cell=[eig(r,0.)[0] for r in range(3)]
def coeff(n,r,p,q,law):
 k=K0/n**2;h=.2/n;U=[x+y for x,y in zip(p,q)]
 def mode(P,a,blend):
  t=[z*h*k0 for z in P]
  return k*cell[a]+sum(4*k*(.8*sin(x/2)**2+.2*sin(2*x)**2) if blend else axial(x,k,W-k) for x in t)
 E=lambda P,a:mode(P,a,law)
 filt=lambda P:D(mode(P,0,0))
 filter=filt(q)*(1. if r else filt(p)*filt(U))
 return .5*n*n/(W*k0*k0)*filter*(E(p,r)+E(U,r)+(-1 if r else 1)*E(q,0))
def calculate():
 rows=[]
 for n in (1,4,8,32,128,512):
  for law in (0,1):
   for m in (2,4):
    for j,k in [(1,0),(-1,0),(0,1),(1,1),(-1,1)]:
     for r in ([0] if k else [0,1,2]):
      p=[m,0];q=[j,k];h=j*j+k*k;dot=m*j;g=1-law
      a=coeff(n,r,p,q,law);b=coeff(n,r,q,p,law)
      mass=K0*cell[r]/(W*k0*k0);standard=[mass+g*(m*m+dot),mass+g*(h+dot)]
      target=standard if r else [g*(m*m+h+dot)]*2
      delta=m*sqrt(h)-dot
      rows.append(dict(n=n,law=law,r=r,p=p,q=q,obs=[a,b],minimal=standard,target=target,change=delta,resonant=not delta,swap_target=g*(m*m-h) if r else 0.))
 return rows
if __name__=='__main__':Path('predictions.json').write_text(json.dumps(calculate(),indent=2)+'\n')
