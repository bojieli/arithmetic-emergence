import json
def rows(file,n):
 r=[list(map(float,s.split())) for s in open(file+'.txt')]
 assert len(r)==n
 return r
rows('screen',39)
rows('verify',18)
strict=rows('strict',24)
assert min(min(r[6],r[8]) for r in strict)>.5
held=rows('held',5)
assert held[-1][7]<.43 and held[-1][9]<.43
centroid=rows('centroid-ball',15)
audit=json.load(open('centroid.json'))
for h,y in zip(held,audit):
 assert abs(h[13]-y['x0'])<1e-9 and abs(h[14]-y['x30'])<1e-9
 assert y['min_phase_step']>0 and y['max_error']<.01
for z in rows('predict',15):
 assert z[18]>0
 if z[2]<=.2:assert z[6]>.63 and z[8]>.62 and z[17]<.01
 else:assert z[17]>.01
print('R146 checks passed')
