from run import *
from run import jobs as all_jobs, path as all_path
source=Path('../../round1255/nativeecho/score.py').read_text()
source=source[source.index('srcscore='):source.index("if __name__")]
source=source.replace("exec(srcscore[:srcscore.index('def analyze():')])","""exec(srcscore[srcscore.index('from scipy'):srcscore.index('def analyze():')].replace("open(name+'.csv'","open(Path(profile,name+'.csv')"))""")
source=source[:source.index('    old=0.')] + source[source.index('    checks.append'):]
source=source.replace(',old=old','').replace(",max(r['old'] for r in checks)","")
source=source.replace("for h in (1,.5):","for h in (1,.5):\n    if not all(path(*k).exists() for k in jobs() if k[0]==h):continue")
source=source.replace("save('scores',rows)","if rows:save('scores',rows)")
for profile in ['21','12']:
 def jobs():return (q[1:] for q in all_jobs() if q[0]==profile)
 def path(*key):return all_path(profile,*key)
 exec(source)
 if any(path(*k).exists() for k in jobs()):
    print(profile)
    ph=check()
    analyze(ph)
