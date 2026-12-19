import numpy as np
def width(x,p,name):
    k=p.argmin()
    left=np.where((p>2*p[k])&(x<x[k]))[0][-1]
    right=np.where((p>2*p[k])&(x>x[k]))[0][0]
    a=np.interp(2*p[k],p[[left+1,left]],x[[left+1,left]])
    b=np.interp(2*p[k],p[[right-1,right]],x[[right-1,right]])
    print(name,'min',x[k],p[k],'left',a,'right',b,'halfwidth',(b-a)/2)
for tag in ['s4','s4f','s5f']:
    d=np.array([list(map(float,l.split()[2:])) for l in open(tag+'.log') if l.startswith('power')])
    assert len(d)==21
    width(d[:,0],d[:,1],tag)
for i in [2,3,4,8]:
    a=np.array(sorted((float(l.split('_')[0][1:]),float(l.split()[i])) for l in open('focus.txt') if l.startswith('v') and l.split()[1]=='4000'))
    assert len(a)==9
    width(a[:,0],a[:,1],['X100','X200','work','coherent200'][[2,3,4,8].index(i)])
