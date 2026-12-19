from score import *
W=json.load(open('launch.json'))[1]
# Compare to unmodified R186 at tick 797 using shared launch seeds.
jobs=design(); ids=[next(i for i,j in enumerate(jobs)if j[6]==m and j[8]>0) for m in (15,14,13,11,7)]
jobs=[jobs[i][:7]+[799]+jobs[i][8:] for i in ids]
with tempfile.TemporaryDirectory()as t:
 exe=t+'/orig'
 subprocess.run(['c++','-std=c++17','-O3','sim.cpp','-o',exe],check=True)
 raw=subprocess.check_output([exe],input=''.join(' '.join(map(str,j))+'\n'for j in jobs),text=True).splitlines()
 r=list(extract(Path('frames.bin').read_bytes()))
 errs=[]
 for i,v in zip(ids,raw,strict=True):
  u=list(map(float,v.split()))
  errs.append(abs(complex(*u[4:6])-r[i][0][-1][99]))
 print('original full aperture max disagreement',max(errs));assert max(errs)<1e-14
filters=json.load(open('filter.json'))
for n in [150,200]:
 a,b=[filters[p+str(n)]['w'] for p in ['one','three']]
 print(n,'max filter coefficient difference',max(abs(u-v) for u,v in zip(a,b)))
print('ordered minimum separation',min(abs(a-b)for a,b in itertools.combinations(library.values(),2)))
print('radial minimum separation',min(abs(a-b)for a,b in itertools.combinations(levels.values(),2)))
