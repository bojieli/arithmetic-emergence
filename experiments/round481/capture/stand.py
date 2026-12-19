from pathlib import Path
s=Path('controls.py').read_text().split('with ThreadPoolExecutor(3) as pool:')[0]
s=s.replace("in 'fls'","in 'flsx'").replace('if name[0]=="s":p*=0','if name[0]=="s":p*=0\\n        if name[0]=="x":p*=.001')
exec(s)
with ThreadPoolExecutor(3) as pool:
    list(pool.map(run,[('s100',1,.05,600,600,.08,50000),('s100',1,.05,1200,1400,.01,50000),('x100',1,.05,600,600,.08,50000)]))
