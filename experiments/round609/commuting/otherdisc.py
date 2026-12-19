from pathlib import Path
s=Path('nativedisc.py').read_text().replace("u[:,1:3]=X[:,1:3];u[:,2]*=-1","u[:,3]=np.sqrt(np.sum(X[:,1:3]**2*weights,axis=(1,2)))[:,None]").replace("([.78554] if pure else [.787585,.788656])","([.45024] if pure else [.44869])")
s=s.replace("exec(src)","""exec(src.replace("exec(s)","exec(s.replace('p=(a*a-m)','p=(2*np.sin(a*dt/2)/dt)**2-m'))"))""")
exec(s)
