from score import *
import statistics
def diagnose(name,ref,start):
 t,x,p,*_=read(name)
 tau=[0]+list(itertools.accumulate(.5*m.sqrt(1-4*(y-z)**2)for z,y in zip(x,x[1:])))
 b=phase(read(ref)[2]);obs=[interp(b,t,h)for h in phase(p)]
 out={}
 for i in [0,2*start]:
    l=t[i:]
    def slope(k):
        return sum((a-statistics.mean([l[0],l[-1]]))*b for a,b in zip(l,k[i:]))/sum((a-(l[0]+l[-1])/2)**2 for a in l)
    ratios=[]
    for step in (1,2,4):
        vals=x[i::step]
        d=sum(.5*step*(1-m.sqrt(1-(2*(y-z)/step)**2))for z,y in zip(vals,vals[1:]))
        ratios.append(d)
    out[str(i/2)]=dict(slopeDelayRatio=(1-slope(obs))/(1-slope(tau)),delays=ratios)
 return out
result={'d8':diagnose('d8-a90','d8-a0',60),'long6':diagnose('long6-10-16','long6-rest',100)}
print(result)
json.dump(result,open('diagnostics.json','w'),indent=1)
