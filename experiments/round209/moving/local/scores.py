from inspect_local import *
from refine import small
from observer import compare
from tempfile import TemporaryDirectory
from math import remainder
def groups(mode):
    if mode=='fine':return [small(d) for d in (2,4,8)]
    if mode=='finedirect':return [small(4)]
    return [jobs(j)for j in ([4]if mode=='finebox'else [0,1,2,3])]
def score(mode):
    free=mode in ('fine','finebox')
    out={};seen={}
    for cases in groups(mode):
        for name,c in cases.items():
            if free and c['gamma']:continue
            if not Path(name+('.probe'if free else '.txt')).exists():continue
            if mode=='finebox'and not Path(name+'.spheres').exists():continue
            test={}
            if not free:
                with TemporaryDirectory()as td:
                    path=td+'/x'
                    lines=Path(name+'.txt').read_text().splitlines()
                    Path(path+'.txt').write_text('\n'.join(line for line in lines if not line.startswith('L '))+'\n')
                    actual,stop=read(c,path)
                if stop!=None:
                    out[name]=dict(config=c,stop=stop);continue
                if mode=='direct':ref,_=read(c,'../'+name)
                else:ref,_=read(c,name.split('g')[0]+'g0' if 'shift' in name or 'rest' in name else name.rsplit('g',1)[0]+'g0',True)
                test=compare(actual,ref)
                if mode=='direct'or not c['gamma']:assert max(test['signal'].values())<1e-7 and test['action']<1e-8
                if mode=='finedirect'and not c['gamma']:
                    q=json.loads(Path(name+'.ball').read_text())
                    test['sphere']=max(abs(row[m]-actual[int(k)]['paths']['drift'if path=='axis'else path][m])for k,v in q.items() for path,row in v.items() for m in ('charge','intensity'))
                    assert test['sphere']<1e-7
            else:actual,_=read(c,('../'if mode=='finebox'else '')+name,True)
            raw=row_data(c,name,free)
            if mode=='finebox':
                spheres=json.loads(Path(name+'.spheres').read_text())
                if len(spheres)<100:continue
                for t,row in spheres.items():
                    for path in ('charge','nominal','axis'):actual[int(t)]['paths'][path].update(row[path])
            test['axis']=max(abs(u[0][0]-actual[t]['paths']['axis']['signal'])for t,u in raw.items())/max(abs(z['paths']['axis']['signal'])for z in actual)
            assert test['axis']<1e-7
            if not free:
                test['origin']=max(abs(u[2][0][i]-actual[t]['paths']['drift'][v])for t,u in raw.items() for i,v in enumerate(('intensity','charge')))
                assert test['origin']<1.e-7
            scores={}
            out[name]=dict(config=c,check=test,report=scores)
            if not c['velocity']:seen[name,'charge']=actual
            refname=f"d{c['d']}L{c['period']}restp0g{round(c['gamma']*1000)}"
            if (refname,'charge')not in seen:continue
            for method in ('complex','peak','fixed'):
                for fun in (linear,cubic):
                    key=method+'_'+fun.__name__
                    est,tr=extract(c,raw,method,fun,not c['velocity'])
                    if mode=='finebox'and tr is not None:
                        for t in range(294,394):tr[t]['paths']['local'].update(spheres[str(t)]['axis'if method=='fixed'else method])
                    q=scores[key]=dict(estimate=est)
                    if not c['velocity']:
                        seen[name,key]=tr;continue
                    rest=seen.get((refname,key))
                    if rest==None or tr==None:continue
                    info=judge(c,rest,tr,'local',mode!='fine');info.pop('resultant')
                    q.update(stats=info,bias=est['v']-c['velocity'],center_bias=est['x']+4.95*c['velocity'])
            if c['velocity']:
                scores['charge']=dict(stats=judge(c,seen[refname,'charge'],actual,'charge',mode!='fine'))
                for k in ('complex_linear','complex_cubic','peak_linear','charge'):
                    q=scores[k];s=q.get('stats',{})
                    print(name,k,*[round(s[t],7) if s.get(t)!=None else None for t in ('mean','ratio','min_ratio','max_ratio','accepted','floor')],s.get('passes'))
    return out
if __name__=='__main__':
    check()
    for arg in sys.argv[1:]:
        data=score(arg)
        Path(arg+'.json').write_text(json.dumps(data,allow_nan=False,indent=1)+'\n')
