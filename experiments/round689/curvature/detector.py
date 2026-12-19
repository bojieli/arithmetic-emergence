from pathlib import Path
# Derive receiver peak from position-vs-phase without uniform sampling assumption.
s=Path('run.py').read_text()
s=s.replace('e.append((k,k+.5*(u[k-1]-u[k+1])/(u[k-1]-2*u[k]+u[k+1])))','''x=p[:,int(j==-4)]
        left=(u[k]-u[k-1])/(x[k]-x[k-1])
        right=(u[k+1]-u[k])/(x[k+1]-x[k])
        peak=.5*(x[k-1]+x[k])-left*(x[k+1]-x[k-1])/(2*(right-left))
        e.append((k,np.interp(peak,x,np.arange(len(x)))))''')
s=s.replace("('full',1,0),('stress',30,0),('quiet',12,1e-12),('noise',12,1e-10),('large',12,1e-8)","")
s=s.replace("'scores.csv'","'detector.csv'")
exec(s)
