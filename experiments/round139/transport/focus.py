import wide as w
from wide import *
base=w.wide
def focused():
 s=base().replace('120*d','170*d').replace('wave=.15','wave=.10').replace('vel*18/c','vel*30/c').replace('+8+2.5>=18','+18+2.5>=30').replace('X+18','X+30').replace('X-18','X-30').replace('abs(Y)<8','abs(Y)<18').replace('tau*Y/32','tau*Y/72').replace('tau/32*sin(tau*Y/16)','tau/72*sin(tau*Y/36)')
 s=s.replace('Z base=ca','double chirp=atoi(argv[10])? -om*om*om/(30*c*omega*omega):0;Z base=ca').replace('wave*Y)','wave*Y+.5*chirp*Y*Y)').replace('om*probe.imag()', '(om+vel*chirp*Y)*probe.imag()').replace('argc>10','argc>11')
 return s
def measure(j):
 r=[list(map(float,t.split()))for t in sp.check_output([m.exe,*map(str,j)],text=True).splitlines()]
 assert len(r)==341 and all(len(t)==19 for t in r)
 return j,r
w.trial=measure;w.wide=focused
if __name__=='__main__':
 jobs=[(8,1,a,b,s,1,g,120,.15,f) for f in [1,0] for a,b,s,g in [(2,i,1,.001)for i in range(-1,5)]+[(-1,2,1,.001),(-1,-1,1,.001),(-1,-1,0,.001),(2,2,1,0)]]
 runjobs(jobs,'focus')
