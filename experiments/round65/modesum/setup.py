from pathlib import Path
import json,math
px,py=json.loads(Path('profiles.json').read_text())
for kind in ['spatial','truth']:
 s=Path('source_'+kind+'.cu').read_text()
 defs=''
 for k,profile in [('X',px),('Y',py)]:
  defs+='__device__ __constant__ double stationary'+k+'[] = {'+','.join(str(math.exp(x)) for x in profile['log'])+'};\n'
 s=s.replace('__global__ void init',defs+'__global__ void init')
 assert s.count('exp(-.05*(U*U+h*h*Y*Y+V*V)/c2)')==1
 s=s.replace('exp(-.05*(U*U+h*h*Y*Y+V*V)/c2)','stationaryX[x]*stationaryY[y]*exp(-.05*V*V/c2)')
 Path(kind+'.cu').write_text(s)
