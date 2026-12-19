from pathlib import Path
import subprocess as sp,sys
def run(d,*cmd):
 sp.run(cmd,cwd=d,check=True,stdout=sp.DEVNULL)
 print(d,*cmd,'passed',flush=True)
py=sys.executable
run('round101',py,'verify.py',*sys.argv[1:])
run('round90/persistence','sh','replay.sh')
run('round97/stream',py,'run.py')
run('round97/stream','shasum','-a','256','-c','replay.sha256')
d='round104/slope'
run(d,py,'test.py')
for f in ['identity','symmetry']:
 output=sp.check_output([py,f+'.py'],cwd=d)
 if output!=(Path(d)/(f+'.txt')).read_bytes():raise RuntimeError(f)
run(d,'shasum','-a','256','-c','protocol.sha256','replay.sha256')
d='round105/overlap'
for step in ['run','contact','certify']:run(d,py,step+'.py')
run(d,'shasum','-a','256','-c','update.sha256')
d='round105/identifiability'
run(d,py,'margins.py')
run(d,'shasum','-a','256','-c','protocol.sha256','replay.sha256')
