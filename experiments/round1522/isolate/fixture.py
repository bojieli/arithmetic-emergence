from pathlib import Path
s=Path('score.py').read_text()
s=s[:s.index('prior={}')]+"""
def dummy(k):
 p,h,e,m=k
 a=old[p,0 if m==3 else .15*np.sign(e),h]
 return np.column_stack([a,(a[:,13:21]+2*a[:,21:29])/3])
prior={(p,h,e,m):dummy((p,h,e,m)) for p in [50,60] for h in [1,.5] for e in [.15,-.15,.075,-.075] for m in ([0,2] if abs(e)==.15 else [0])}
"""+s[s.index('data={};hashes='):]
s=s.replace("sorted(Path('results').glob('*/*.out'))","map(Path,expected)").replace('a=read(f)','a=dummy(key(f))').replace("hashes.append(hashlib.sha256(f.read_bytes())","hashes.append(hashlib.sha256(a.tobytes())")
s=s.replace('allruns={','flags.update({k:True for k in prior})\nallruns={')
exec(s[:s.index("write('summary'")])
assert max(r['residual'] for r in rows)<1e-8 and all((r['mixed'] or 0)==0 for r in rows)
print('Synthetic additive controls only. No physical results.')
