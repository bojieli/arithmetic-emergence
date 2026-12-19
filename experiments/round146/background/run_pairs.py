from pathlib import Path
here=Path.cwd()
txt=Path('../../round145/disorder/run_noise.py').read_text()
exec(txt[:txt.index('jobs=')])
jobs=[(8,1,a,b,1,1,g,120,.15,1,19.5,1e-11,22817+1009*(5*a+b))for a in range(5)for b in range(5)for g in [0,.001,.032]]
jobs+=[(8,1,a,b,1,1,.032,120,.15,1,19.5,1e-11,71893+1009*(6*a+b))for a in range(-1,5)for b in range(-1,5)if min(a,b)<0]
jobs+=[(8,1,-1,-1,0,1,g,120,.15,1,19.5,0,0)for g in [.001,.032]]
assert len(jobs)==88
m.run(jobs,str(here/'pairs'))
