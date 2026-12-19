from run import *
def check():
    d=json.loads(Path('independent.json').read_text())
    trials=[]
    for g in d:
        c=schedule()[g['index']]
        measured=evaluate_case(c)
        for i,t in enumerate(g['rows']):
            assert t['tick']==i*4 and c['law']==g['law']
            a=measured['history'][i]
            vals=[(k,x,a[k]) for k,x in t.items() if k!='tick']
            z=dict(index=g['index'],tick=t['tick'],delta={k:abs(x-y)/measured['E0'] for k,x,y in vals},
              relative={k:abs(y/x-1) for k,x,y in vals if x})
            trials.append(z);print(z['index'],z['tick'],max(z['delta'].values()),max(z['relative'].values()))
    Path('independent-errors.json').write_text(json.dumps(trials,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':check()
