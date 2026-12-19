from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd()))
out=Path('../../../round307/clock').resolve()
gpu=int(sys.argv[1])
assert gpu in [2,3]
s=Path('acquire.py').read_text().split('def wait_for_local')[0].replace(",'cloudml',",",'cloudml2',").replace('DEVICES=3',f'DEVICES={gpu}').replace('smi -i 3',f'smi -i {gpu}').replace('tmp/blind209','tmp/arith306/clock/blind209')
exec(s)
for mode,velocity in ([('rest',0.),('boost',.2)] if gpu==2 else [('boost',.35),('shift',.35)]):
 name=f"d4L50{mode}p{round(velocity*1000)}g32"
 run(str(out/name),setup(4,50,mode,velocity,.032))
