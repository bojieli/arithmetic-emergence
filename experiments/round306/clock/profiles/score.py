from launch import *
from analyze import test_channel,reference
from data import poses,offsets,selector,isolate,decode_file,origin_weights,location,raw_pair,bracket
def files(key,name):
    return (base if key=='A'else root/key)/name
def choose_group(d,h,libs):
    e=location(h,d)
    if not e:return []
    pair=raw_pair(d[294],e['x'],h)
    if not pair:return []
    options=[]
    for key,cal in libs.items():
        if cal:
            for err,pos,ph in bracket(pair,cal):
                options.append((err,key,pos*.1))
    return sorted(options)
def choose(options):
    if not options or len(options)>1 and options[1][0]-options[0][0]<=1e-10:return None
    return options[0][1]
def score_set(d,L):
    h=.2/d
    refs={};summaries={};records={}
    catalog={key:cases_for(key,d,L)for key in 'ABC'}
    absent=[]
    for key,items in catalog.items():
        n=next(iter(items));p=files(key,n+'.bin')
        if not p.exists():
            absent.append(key);continue
        tiles=decode_file(p,h)
        s,power=selector(h,tiles[0])
        assert s==0
        ref,checks=reference(isolate(h,tiles[0],s,True),h,tiles[0])
        refs[key]=ref
        summaries[key]=dict(mean=items[n]['mean'],stationary=checks)
        del tiles
    for key,items in catalog.items():
        if key not in refs:continue
        for n,c in items.items():
            if not c['velocity']:continue
            path=files(key,n+'.bin')
            if not path.exists():
                absent.append([key,n]);continue
            tiles=decode_file(path,h)
            w=records[key+n]=dict(profile=key,case=n,controls={})
            for desc,pose,tile in zip(poses,offsets,tiles):
                selected,power=selector(h,tile)
                wave=isolate(h,tile,selected,False)
                options=choose_group(wave,h,refs)
                # Profile selection sees only the first aperture and the reference curves.
                best=choose(options)
                withheld=choose([q for q in options if q[1]!=key])
                outcomes={k:test_channel(h,wave,cal,summaries[key]['stationary'],tile,power[selected])for k,cal in refs.items()}
                w['controls'][desc]=dict(selected=selected,target=pose[1]%5,chosen=best,without_matched=withheld,candidates=options,
                                          scores=outcomes)
            del tiles
            z=w['controls']['origin']
            print(d,L,key,n,z['chosen'],[(k,round(q.get('ratio',-1),6),q.get('accepted',q.get('error')),q.get('joint'))for k,q in z['scores'].items()])
    return dict(profiles=summaries,omitted=absent,records=records)
if __name__=='__main__':
    for d,L in panels:
        name=f'd{d}L{L}'
        if len(sys.argv)>1 and name not in sys.argv:continue
        out=score_set(d,L)
        (root/(name+'.json')).write_text(json.dumps(out,allow_nan=False,indent=1)+'\n')
