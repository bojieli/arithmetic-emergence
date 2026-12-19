from timing import *
def forecast(res):
 beta=2.1724051896365433
 J=.025032102347222043
 factor=.032*4*K/(25+K)/c
 out={z:{} for z in zs}
 tot=[0. for b in bs if b>=0]
 for k in range(-20*res,32*res):
  w=(k+.5)/res
  t=40+(w+20)/c
  ret=[]
  for j in range(30*res):
   tau=t*(j+.5)/(30*res)
   s=sqrt(144+(beta*tau/12)**2)
   ret.append((c*(t-tau),1/s))
  for j in range(len(tot)):
   r=hypot(w,2*j)
   phi=fsum(h*(exp(-((r-d)*h)**2)-exp(-((r+d)*h)**2)) for d,h in ret)
   tot[j]+=factor*phi*J*t/(4*pi**1.5*c*r*30*res*res)
   if k+1 in (z*res for z in zs):out[(k+1)//res][2*j]=tot[j]
 return out
if __name__=='__main__':
 a=forecast(5);b=forecast(10)
 print(max(abs(a[z][x]/b[z][x]-1) for z in zs for x in b[z]))
 for x in range(0,32,2):
  print(x,b[20][x]*1e6,(b[22][x]-b[18][x])*.25*1e6,c*(b[20][x+2]-b[20][abs(x-2)])*.25*1e6)
 Path('prediction.json').write_text(json.dumps(b,indent=1))
