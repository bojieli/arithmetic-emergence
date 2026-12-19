import sys
from pathlib import Path
s=Path('scale.py').read_text()
# Apply the same linearization to energy, dynamics and all first and second variations.
transform="""
s=s.replace('int(sys.argv[4]))','int(sys.argv[4]),seed=int(sys.argv[6]))')
s=s.replace(' dt=float',''' if int(sys.argv[7]):
    q-=q.mean(2,keepdims=True)
    p-=p.mean(2,keepdims=True)
 dt=float''')
s=s.replace('float(sys.argv[5])]','float(sys.argv[5]),abs(q.mean(2)).max(),q.min(),(q < -1).mean()]')
if int(sys.argv[8]):
 s=s.replace('q+.5*q*q','q').replace('(1+q)','1').replace('dq*sym(act,q,t)+','')
 s=s.replace("Path('test.py').read_text()","Path('test.py').read_text().replace('q+.5*q*q','q').replace('(1+q)','1').replace('dq*sym(act,q,t)+','')")
 assert 'def force(q):return 1*act(q)' in s
"""
exec(s.replace('exec(s)',transform+'\nexec(s)'))
