import json,sys
a,b=[json.load(open(f)) for f in ['finite.json',sys.argv[1]]]
for k,v in a.items():
 for label,z in v.items():
  x=b[k][label]
  assert abs(x['P']-z['P'])<1.e-9
  assert abs(x['detector_noise']-z['detector_noise'])<.001
print('finite profiles match')
