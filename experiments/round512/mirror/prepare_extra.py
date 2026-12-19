from pathlib import Path
out=Path('held')
out.mkdir(exist_ok=True)
for p in ['evaluate.py','summarize.py','launch.sh','launch_angular.sh','fetchangles.sh','fetch.sh','analyze.py','angles.py']:
 s=Path(p).read_text().replace('/r512/corrected','/r512/held').replace('../../round','../../../round')
 if p=='analyze.py':s=s.replace("profiles['a'][1]","profiles['a' if D==300 else 'c'][1]")
 if p=='angles.py':s=s.replace("path=Path(f'../../../round511/tide/pred_{D}_2_0.05_2.npz')","path=Path(f'../../../round511/tide/pred_{D}_2_0.05_2.npz') if D=='300' else Path('../../../round511/tide/pred_C_220_2_0.05_2.npz')")
 (out/p).write_text(s)
for p in ('run.py','angular.py'):
 s=Path(p).read_text().replace('../../round','../../../round')
 jobs='''def jobs():
 for dt in [.05,.1]:
    yield ('b',0,0,'rest',2,dt,1100)
    for D in [300,220]:
        for kind in ['uniform','reverse','source']:
            yield ('b',D,0,kind,2,dt,1100)
        if dt==.05:
            for j in (1,-1):yield ('b',D,j,'reverse',2,dt,1100)
'''
 if p=='angular.py':jobs='''def jobs():
 for D in [300,220]:
    yield ('w',D,0,'reverse',2,.05,1100)
'''
 s=s[:s.index('def jobs')]+jobs+s[s.index('def run('):]
 s=s.replace('(T+300)','(T+350)').replace(" A,B=profiles['a'][1]", " outer='a' if D==300 else 'c'\n A,B=profiles[outer][1]").replace("(z0,j,'a',1-","(z0,j,outer,1-")
 (out/p).write_text(s)
