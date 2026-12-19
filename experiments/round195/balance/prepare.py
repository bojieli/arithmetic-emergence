from pathlib import Path
r=Path('base.cu').read_text().replace('NC=10','NC=12')
t=r.index('__global__ void tag')
s=r.index(' __shared__ double tmp',t)
e=r.index(' Z*a=zs()',s)
Path('model.cu').write_text(r[:t]+Path('phase.inc').read_text()+r[s:e]+Path('main.inc').read_text())
a=Path('original.py').read_text().split('def predict(')[0]
a=a[:a.index('distances=')]+'''distances=(20,24,28,32)
families=[(i,g,4,1) for g in (.032,.128,.256,.512) for i in (2,3)]
'''+a[a.index('def run('):]
a=a.replace('(14 if forecast else 10)','12')
a+='''if __name__=='__main__':
 subprocess.run(['shasum','-a','256','-c','prospective.sha256'],check=True)
 for i in list(map(int,sys.argv[1:])) or range(len(families)):run(i,False)
'''
Path('launch.py').write_text(a)
