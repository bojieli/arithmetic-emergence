from pathlib import Path
for filename in ('rank','certificate'):
 q=Path(filename+'.py').read_text()
 q=q[:q.index("if __name__") if filename=='rank' else q.index('def prove')]
 q=q.replace('for m in range(T-2):','for drift in (0,1):\n  for m in range(n//2+1):')
 i=q.index('  l=red(K*');j=q.index(' return [list(row)')
 q=q[:i]+'\n'.join(' '+x for x in q[i:j].splitlines())+'\n'+q[j:]
 q=q.replace('x=y=1;v=[]','x=1-drift;y=x-drift*inv(T);v=[]')
 Path('full_'+filename+'.py').write_text(q)
s=Path('spatial.py').read_text().split('def test(')[0]
s=s.replace('def history(d,initial):','def history(d,initial,drift):').replace('x=old=initial','x=initial;old=initial-drift/T')
Path('nonlinear.py').write_text(s)
