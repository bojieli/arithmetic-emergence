from pathlib import Path
import sys
sys.path.insert(0,'../../round1249/exact')
import exact
s=Path('../../round1250/susceptibility/gyrojobs.py').read_text().replace('./gyro','./cut')
exec(s[:s.index('R,U,F')]+s[s.index('def S'):s.index('def run')])
def job(p):
 scale,X,h=p;T=3072;div=4
 sol=exact.equilibrium(X=X,scale=scale)
 w,v=exact.freq(sol)
 n=int(np.ceil((c*T+100)/h))
 r=np.arange(1,n+1)*h
 a,b,u=exact.evaluate(sol,r)
 buf=io.BytesIO()
 np.savetxt(buf,[[w,v]])
 np.savetxt(buf,np.c_[1-u,a,b,.5*c*shift(r/c),.5*c*(S(r/c-112)-S(r/c-368))])
 src=subprocess.check_output(['./cut',*map(str,[h,div,T])],input=buf.getvalue())
 y=np.loadtxt(src.splitlines())
 assert len(y)==2*T+1 and np.isfinite(y).all()
 np.savez_compressed(f'resp_{scale}_{X}_{h}.npz',y=y,freq=[w,v])
 print(p,w,v,flush=True)
if __name__=='__main__':
 exact.initial()
 with ThreadPoolExecutor(2) as pool:list(pool.map(job,[(k,X,h) for X,h in [(44,.25),(60,.25),(44,.5)] for k in [.8,1.2]]))
