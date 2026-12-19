from pathlib import Path
import model as m,json,math,cmath
N=2560;n=12
k=round(m.resonance(n,1)*N/(2*math.pi))-1
q=2*math.pi*k/N
v=lambda p:(m.eig(p+1e-6,n,1)[0]-m.eig(p-1e-6,n,1)[0])/4e-6
va,vb=v(q),v(-2*q)
phi=-cmath.phase(m.predict(m.resonance(n,1),n,1,.048,0)[3])+.75+64*m.predict(q,n,1,.048,0)[0]
rows=[]
for sx,sy in [(48,132),(132,48),(84,84)]:
 for sign in (0,1,-1):
    for eps in (8e-5,4e-5):
       J=math.ceil(5*N/(2*math.pi*min(sx,sy)))
       rows.append(dict(i=len(rows),s=sx,n=n,N=N,J=J,k=k,on=1,gamma=.048,blend=0,eps=eps,bg=.20 if sign else 0.,ax=N/2-64*va,ay=N/2-64*va,bx=N/2-64*vb,by=N/2-64*vb,phi=phi,shift=sign,width=sy))
line=lambda r:' '.join(map(str,r.values()))+'\n'
if __name__=='__main__':
 Path('schedule.json').write_text(json.dumps(rows,indent=2)+'\n')
 Path('jetinputs.txt').write_text(''.join(map(line,rows[::2])))
 Path('inputs.txt').write_text(''.join(map(line,rows)))
