from forecast import *
from scipy.optimize import brentq
def run():
 H=trace(3)
 M=[];rows=[]
 for path in ['./../rest/compact/rest','./compact/axial']:
  p,r=read(1,path);M.append(p);rows.append(r)
 write('sensors',rows)
 M=np.stack(M)
 a,b,c=[compare(label,P) for label,P in [('h1',T),('middle',M),('half',H)]]
 records=[]
 def residual(name,y):
  row=stats(y,target)
  print(name,'worst',row['worst'],'whole',row['whole'],'rms',row['rms'])
  records.append(dict(name=name,**row))
 for code,y in [('h1',a),('middle',b),('half',c)]:
  residual(code,y-target)
 residual('middle-h1',b-a);residual('half-middle',c-b)
 for n in (4,2):
  est=mix(T,J,n)
  residual('forecast'+str(n),b-inv(*est))
  residual('phase'+str(n),b-inv(*mix(T,H,n)))
  residual('age'+str(n),b-mix(a,c,n))
 for name,vals in [
  ('whole',[(y[-1]-y[2000])/(s*6000) for y in [a,b,c]]),
  ('matched',[slope(A[1])/slope(np.interp(target,t,A[0])) for A in [T,M,H]])]:
  print(name,'ppm',1e6*(np.array(vals)-1))
  ratio=(vals[1]-vals[0])/(vals[2]-vals[1])
  def fun(n):return (1-h**n)/(h**n-.5**n)-ratio
  if ratio>0 and fun(.01)*fun(12)<0:print(name,'apparent order',brentq(fun,.01,12))
 write('differences',records)
if __name__=='__main__':run()
