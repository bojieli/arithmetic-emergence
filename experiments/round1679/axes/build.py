from pathlib import Path
s=Path('../../round1678/blind/remote.py').read_text()
s=s.replace('def sample(name,trial):',Path('axes.py').read_text()+'\ndef sample(name,trial):')
s=s.replace('  result=observe(Y,h,lam)','  g2,_,_,accepted,_,_=solve(Z,h,lam)\n  result=standing(Y,g2) if accepted else None').replace('  g2,b,m,y,gap=result','''  levels,C,m,y,gap=result
  x.update(axis=bool(np.array_equal(levels,perm//5%5)),groups=bool(np.array_equal(C,perm[:,None]%25==perm[None,:]%25)))''').replace("good=bool(exact and","good=bool(x['axis'] and x['groups'] and exact and")
Path('remote.py').write_text(s)
