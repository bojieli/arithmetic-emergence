import sys,os
from catalog import jobs,cases
from pathlib import Path
os.chdir('../../round1166/shared')
sys.path.insert(0,'.')
from transfer import study
def row(name):
 r,tag=name.split('-')
 return (r,jobs[name][0],tag)
for case in sys.argv[1:]:
 v,h,rest,mov=cases[case]
 study(v,h,[[row(a),row(b)] for a,b in zip(rest,mov)])
