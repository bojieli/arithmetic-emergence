from pathlib import Path
import csv,numpy as np
allrows=list(csv.DictReader(open('pairs.csv')))
base=[r for r in allrows if r['h']=='1.25' and r['dt']=='0.05']
labels={'mixed':'M','pure':'P','weak':'W'}
def key(r):return labels[r['family']]+r['case']
def x(r,k):return float(r[k])
def population(r):
 return '|'+ '|'.join([key(r),f"{100*x(r,'loc_min'):.1f}%",f"{x(r,'ppm'):+.1f}",f"{x(r,'early_ppm'):+.1f}",f"{x(r,'late_ppm'):+.1f}",f"{x(r,'age_ppm'):+.1f}",'yes' if int(r['usable']) else 'no','yes' if int(r['time_pass']) else 'no'])+'|'
assert len(base)==15
print('|Pair|Min E36|Slope ppm|Early|Late|Age endpoint|Usable|Timing pass|')
print('|---|---:|---:|---:|---:|---:|---|---|')
for a in sorted(base,key=lambda r:key(r)[::-1]):print(population(a))
main=[r for r in base if r['case']!='B']
for name,subset in [('primary',main),('boost',[r for r in base if r['case']=='B'])]:
 print(name,len(subset),'localized',sum(int(r['loc_pass']) for r in subset))
 for th in [100,500,1000]:
  print(th,'all',sum(int(r['usable']) and abs(x(r,'ppm'))<=th for r in subset),'localized',sum(int(r['loc_pass']) and int(r['usable']) and abs(x(r,'ppm'))<=th for r in subset))
print('aperture')
for r in base:
 l=[min(x(r,b+str(s)+'_min') for b in ['rest','motion']) for s in [24,36,60]]
 print(key(r),np.round(l,6),round(x(r,'motion_offset'),4))
print('refine')
for r in allrows:
 if r not in base:
  a=next(b for b in base if key(r)==key(b))
  print(key(r),r['h'],r['dt'],'E36',x(r,'loc_min'),'ppm',x(r,'ppm'),'delta',x(r,'ppm')-x(a,'ppm'),'loc delta',x(r,'loc_min')-x(a,'loc_min'))
