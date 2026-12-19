from pathlib import Path
import os,signal,time,json
parent=Path('/proc/829923')
def cmd(p):return (p/'cmdline').read_bytes().decode().strip('\0').split('\0')
assert cmd(parent)==['bash','driver.sh','5']
while parent.exists() and cmd(parent)==['bash','driver.sh','5']:
 for pid in (parent/'task/829923/children').read_text().split():
  proc=Path('/proc')/pid
  try:
   args=cmd(proc)
   if args[:4]!=['python3','native.py','--out','runs/bigger']:continue
   other=json.loads(Path('runs/wideY0.394591845.args.json').read_text())
   if not Path('runs/bigger.args.json').exists():continue
   duplicate=json.loads(Path('runs/bigger.args.json').read_text())
   assert other.pop('out')=='runs/wideY0.394591845' and duplicate.pop('out')=='runs/bigger' and other==duplicate
   print(other,args,flush=True)
   assert args[4:]==['--N','256','--NY','5','--dx','2','--dt','.2','--ic','native:native_0.394591845_4.npz','--noise','.00001','--ynoise','-1','--rule','orig','--pin','1','--T','30000','--light','10','--full','100']
   assert cmd(proc)==args and (proc/'cwd').resolve()==Path.cwd()
   os.kill(int(pid),signal.SIGTERM)
   print('skipped duplicate',pid,flush=True)
   quit()
  except FileNotFoundError:pass
 time.sleep(8)
