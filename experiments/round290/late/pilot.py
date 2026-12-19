from acquire import *
base=Path('.')
inp='4096 '+(base/'pilot_input.txt').read_text().splitlines()[0]+'\n'
if '--run' in sys.argv:
    with open('pilot.txt','x') as f:subprocess.run(cmd(),input=inp,text=True,stdout=f,check=True)
def load(lines):
    return {tuple(map(int,v[:5])):list(map(float,v[5:])) for v in map(str.split,lines)}
raw=load(Path('pilot.txt').read_text().splitlines())
prev=load((base/'pilot_reference.txt').read_text().splitlines()[:228])
error=max(abs(x-y)/prev[k][0] for k in raw.keys()&prev.keys() for x,y in zip(raw[k],prev[k]))
print(len(raw.keys()&prev.keys()),error)
assert len(raw.keys()&prev.keys())==14*12 and error<1e-11
