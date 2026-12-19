from pathlib import Path
s=Path('run.py').read_text().replace('from observer import infer','from regular import infer').replace('from cases import cases','''from cases import cases
cases+=[(54,10,-2.3,1,.001,.25,.1),(58,8,.68,0,.001,.25,.1),(64,13,-.76,0,.0008,.25,.1),(77,15,-1.25,1,.001,.25,.1)]''').replace("('full',1,0),('stress',30,0),('quiet',12,1e-12)","('xlarge',12,3e-8)").replace("'scores.csv'","'extra.csv'")
exec(s)
