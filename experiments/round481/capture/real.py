from pathlib import Path
s=Path('controls.py').read_text().split('with ThreadPoolExecutor(3) as pool:')[0]
s=s.replace("'f100':2","'a100':2,'f100':2").replace("in 'fls'","in 'afls'").replace('name[0]=="s"','name[0] in "sa"')
exec(s)
with ThreadPoolExecutor(3) as pool:
    list(pool.map(run,[('s100',1,.025,600,600,.08,12000),('s100',.5,.05,600,600,.08,12000),('s100',1,.05,1200,1400,.01,12000),('a100',1,.05,600,600,.08,12000)]))
