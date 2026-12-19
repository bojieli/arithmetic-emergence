from pathlib import Path
import json
s=Path('base.cu').read_text()
start=s.index('constexpr int n=600')
mid=s.index('constexpr double K')
decl=s[start:mid]
idx=s.index('__device__ int wrap')
init=s.index('__global__ void init')
emit=s.index('__global__ void emit')
recv=s.index('__global__ void receive')
main=s.index('int main()')
out=s[:start]+s[mid:idx].replace('K=.20890894205034952,W5=1.,C=12*(1+K)','K0=.20890894205034952,K=K0/(REF*REF),W5=1.+K0-K,C=12*(1+K0)')
out+='namespace medium {\n'+decl.replace('n=600','n=SIDE')+s[idx:recv]+'}\n'
out+=decl.replace('n=600','n=DETECT')+s[idx:emit]+s[recv:main]
out+=Path('project.inc').read_text()+Path('main.inc').read_text()
Path('predict.cu').write_text(out)
src=Path('base.py').read_text()
src=src.replace('predictions.json','inputs.json').replace('mode(1,0,1)','mode(1,0,ref)').replace('mode(2,0,1)','mode(2,0,ref)')
src=src.replace(' phase=cfg',' ref=cfg["ref"];N=cfg["N"];D=min(N,560*ref)\n phase=cfg')
src=src.replace("cfg.get('d',[-36,-30,-24,24,30,36])","[-30,-24,24,30]").replace('d*5 for','d*5*ref for').replace("cfg.get('T',280)",'280*ref').replace("cfg.get('width',12)",'12*ref').replace('-DBLEND={law}','-DBLEND={law} -DREF={ref} -DSIDE={N} -DDETECT={D}').replace('42*7*8','(40*ref+2)*7*8')
Path('launch.py').write_text(src)
m=Path('forecast.py').read_text().replace('def scan(ref,row):','def scan(ref,row,absolute=False):').replace('if vel(m)<frac*c:', 'if vel(m)<frac*(sqrt(.04*(25+K)) if absolute else c):')
exec(m[:m.index('if __name__')])
base=json.loads(Path('predictions.json').read_text())
old=json.loads(Path('old.json').read_text())[2]
# Recover the packet moments from the original analytic power sums
with tempfile.TemporaryDirectory() as tmp:
 cmd=tmp+'/sums';subprocess.run(['c++','-O3','-std=c++17','sums.cpp','-o',cmd],check=True)
 args=[]
 for ref in (1,2):
  _,_,r,i,c=mode(1,0,ref)
  args.append(' '.join(map(str,[12*ref,ref,r,i,fp(0),*c])))
 rows=[list(map(float,l.split())) for l in subprocess.check_output([cmd],input='\n'.join(args)+'\n',text=True).splitlines()]
new=scan(2,rows[1],True)[1:]
for j,x in enumerate(new):assert abs(x['v']-base[j+1]['v'])<1e-8
inputs=[dict(ref=1,N=600,match='validation',**old)]
for n in (1000,1200,1500):
 inputs.extend(dict(N=n,match='fraction',**x) for x in base[4:])
 if n>1000:inputs.extend(dict(N=n,match='absolute',**x) for x in new)
Path('inputs.json').write_text(json.dumps(inputs,indent=2)+'\n')
