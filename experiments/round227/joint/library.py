import sys,json,subprocess as sp
def bank(cases):
 rows=sp.check_output([sys.argv[1]],input=''.join(' '.join(map(str,c))+'\n'for c in cases),text=True)
 return [(c,list(map(float,line.split())))for c,line in zip(cases,rows.splitlines(),strict=True)]
if __name__=='__main__':
 data=bank([(r,W,b) for W in (14,16,20,24,28,30)for r in (1,2,3,4,6,12)for b in (0,1)])
 json.dump(data,open('bank.json','w'))
