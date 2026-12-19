from hold import *
import tempfile
def main():
 c=dict(**design(2,.2),amp=.2,m=20,n=40,steps=24,width=1.1)
 if '--generate' in sys.argv:
  launch.remote=launch.remote.replace(Path('clock.cu').read_text(),Path('mode.cu').read_text())
  launch.run(25,c)
 payload=' '.join(map(str,[c['m'],c['n'],c['r'],c['steps'],c['q'],c['amp'],c['width'],c['speed'],*c['previous'],*c['cell']]))+'\n'
 with tempfile.TemporaryDirectory() as d:
  exe=Path(d)/'check'
  subprocess.run(['c++','-std=c++17','-O3','check.cpp','-o',str(exe)],check=True)
  cpu=subprocess.check_output([str(exe)],input=payload,text=True)
 rows=[]
 for a,b in zip(cpu.splitlines(),Path('packet25.txt').read_text().splitlines()):
  u=list(map(float,a.split()));v=list(map(float,b.split()))
  assert u[0]==v[1]
  rows.append([abs(x-v[j]) for x,j in zip(u[1:],[6,7,8,16,17])])
 assert len(rows)==4
 print('CPU GPU absolute errors',list(map(max,zip(*rows))))
 assert max(max(v) for v in rows)<1.e-6
 Path('check.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main()
