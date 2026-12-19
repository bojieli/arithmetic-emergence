import json,sys
for k,v in json.load(open(sys.argv[1])).items():
 assert len(v)==12 and max(r['peak'] for r in v)<1.e-9
 assert max(r['rel'] for r in v if abs(r['actual'])>1.e-7)<.01
 print(k,'all checks passed')
