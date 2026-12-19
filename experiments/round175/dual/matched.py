from pathlib import Path
s=Path('run.py').read_text().split("if __name__")[0]
s=s.replace('120,.15,1,R','120,(.15*math.sqrt(50.0135410771347/65.86313884270444) if name.startswith("equal") else .15),1,R')
exec(s)
J=[(label+str(i),conf,makejob(*triple,175027+i),40)for i,triple in enumerate([(2,1,2),(1,0,0)])for label,conf in [('original',(.10,19.5,30/1.0995090485081085)),('equal',(0,26.2,34))]]
run(J)
