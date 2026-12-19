from pathlib import Path
s=Path('score.py').read_text().replace("('peak','cent')","(['peak','cent','track'] if 'track' in d else ['peak','cent'])")
s=s.replace("if max(abs(u))>=1:print('excess',name,key,max(abs(u)),file=sys.stderr);continue","u0=u.copy();u=np.clip(u,-1,1)").replace("[(0,60),(60,120),(0,120)]","[(0,60),(60,120),(0,120),(120,240),(0,240)]").replace("keep=(t>=", "if float(D)+end>t[-1]:continue\n            keep=(t>=").replace("speed=rate(x)","speed=rate(x)\n            if max(abs(u0[t<=float(D)+end]))>=1:tau[:]=np.nan")
s=s.replace("np.mean(y[keep]-r['Y'][keep,len(z)//2])]","np.mean(y[keep]-r['Y'][keep,len(z)//2]),np.max(abs(u0[keep]))]").replace("maxstep Y'","maxstep Y umax'")
Path('read.py').write_text(s)
