import math
from pathlib import Path
exec(Path('run.py').read_text().split("if __name__")[0])
run([('long05','sync',.5,4800,.5,12800,.8,0,0),('long1','sync',1,4800,.5,12800,.8,0,0)])
exec(Path('run.py').read_text().split("if __name__")[0].replace("'shell.cpp'","'peak.cpp'"))
phase=1.605806608039534
jobs=[('long'+m,m,.25,4800,.5,12800,.8,0,phase)for m in ('inner','outer','free','laginner','lagouter')]
jobs.extend([('doublepeak','sync',.25,9600,.5,12800,.8,0,phase),('doubleanti','sync',.25,9600,.5,12800,.8,0,phase+math.pi)])
run(jobs)
