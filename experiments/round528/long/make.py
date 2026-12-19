from pathlib import Path
s=Path('../../round503/late/evolve.cu').read_text().replace('int n=nr*nz,c=blockIdx.y*n+p;', 'long n=(long)nr*nz,c=blockIdx.y*n+p;')
Path('evolve.cu').write_text(s)
s=Path('../../round518/breath/speed.py').read_text().replace("v={'low':.3,'high':.65}[mode]","v={'rest':0.,'boost':.5,'high':.65}[mode]").replace("mode in ('low','high')",'v!=0').replace('run(2100,','run(2800,')
s=s.replace('if Path(name).exists():return','if Path(name).exists():return').replace(' np.savez(name+\x27.tmp\x27,z=z,W=W)','\n'+''.join(' '+line+'\n' for line in Path('../../round518/breath/reduce.py').read_text().split('d=np.load(f);W=d[\x27W\x27];z=d[\x27z\x27];')[1].split(' print(out')[0].replace('np.savez(out,',"""np.savez(name+'.tmp',""").splitlines()))
Path('long.py').write_text(s)
s=s.replace(' h=z[1]-z[0]\n  i=', ' if True:\n  h=z[1]-z[0]\n  i=')
Path('long.py').write_text(s)
