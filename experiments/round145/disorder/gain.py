from pathlib import Path
src=Path('run_noise.py').read_text()
exec(src[:src.index('jobs=')])
jobs=[(8,1,2,b,1,1,g,120,.15,1,19.5,1e-11,seed)for seed in [19937,65537,104729]for b in (range(5)if seed==19937 else [2])for g in [.032,0]]
jobs+=[(8,1,-1,-1,1,1,.032,120,.15,1,19.5,1e-11,seed)for seed in [19937,65537,104729]]
jobs+=[(8,1,-1,-1,0,1,.032,120,.15,1,19.5,0,1)]
m.run(jobs,str(folder/'gain'))
