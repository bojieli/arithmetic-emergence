from pathlib import Path
s=Path('run.py').read_text()
s=s.replace("Z=x[t,None,None]/h+",'Z=0*x[t,None,None]/h+').replace("if Path(name(job)).exists():continue","if job[3]!='opp':continue").replace("return '_'.join","return 'fixed_'+'_'.join")
exec(compile(s,'<fixed>', 'exec'))
