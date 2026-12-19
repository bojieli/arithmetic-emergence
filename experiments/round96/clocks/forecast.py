from settings import *
a85=1.0412216334383894e-6/.009741264685117592
def integrate(x):return list(accumulate((.8*(a+b) for a,b in zip(x,x[1:])),initial=0))
def templates(c,r,x):
 q=c['q'] if r==1 else c['q2']
 beta,dx=metrics(r,q)
 def omega0(p):return design(r,q+h*p)['frequency']
 dw=(omega0(.001)+omega0(-.001)-2*omega0(0))*1e6
 db=(coefficient(r,q+h*.005)-coefficient(r,q-h*.005))/.01
 j=c['strength']
 I=[p*j*j for p in x['P2']]
 integral=integrate(I)
 impulse=integrate([g*j*j for g in x['Gw']])
 path=integrate([db*P-dw*beta*K for P,K in zip(I,impulse)])
 v=c['target'];b=c['bx']*h;w=c['bw']*h
 point=integrate([(j*pot(hypot(b,1.6*n*v-w),c['m']*h))**2 for n in range(41)])
 return dict(beta=beta,Dx=dx,Dw=dw,db=db,k=q/h,path=path,integral=integral,point=point,ray=beta*integral[-1])
def predict(t,v,nu,displacement,raypath,a,b):
 k=t['k'];metric=nu/(1-v*v);p=t['point'][-1];m=t['integral'][-1];ray=t['ray']
 fixed=dict(metric=a85*metric*m,point=a85*metric*p,metric_fit=a*metric*m,dispersion=ray,dispersion_fit=b*ray)
 shifted={key:value-(metric*v if key in ['metric','point','metric_fit'] else k)*displacement for key,value in fixed.items()}
 shifted.update(dispersion_path=ray-k*raypath,dispersion_fit_path=b*(ray-k*raypath))
 return dict(fixed=fixed,shifted=shifted)
