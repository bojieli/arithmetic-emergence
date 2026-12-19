from pathlib import Path
s=Path('weakraw.py').read_text()
s=s[:s.index(' names=')]+"""
 names=[f'odd360_weak_1_{dt}_1_{tag}.npz' for tag in ['0.0116','0.01208']]
"""+s[s.index(' models=[]'):]
exec(s.replace("'_summary.npz'","'_odd.npz'"))
