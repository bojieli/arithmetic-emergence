"""Post hoc bounds on contributions to untruncated second moments."""
from metrics import *
def normalized(v,c):
    inner=v[12]/v[5];core=v[8]/v[5]
    assert 0<=inner<=core<=1
    upper=c['width']**2*(inner+4*(core-inner))
    def bound(E):
        tail=max(0.,E-upper)
        return dict(second=E,exterior_min=tail,share_min=tail/E,exterior_rms_min=sqrt(tail/(1-core)))
    return dict(signed_ratio=v[14]/v[13],inner=inner,core=core,exterior=1-core,axial=bound(v[10]/v[5]),
               radial=bound(v[7]/v[5]),inside_max=upper)
def summary(size=True):
    data={};gaps={}
    for mode,d in [('bond','e'),('site','../../round113/filtered/s')]:
        for sign in (-1,1):
            key=f'{mode}_{sign}';data[key]={}
            for m in [320,500,540] if size else [320,500]:
                c,rows=read(f'{d}{m}_95_{sign}')
                data[key][m]={int(v[1]):normalized(v,c) for v in rows if v[1] in (0,1600,7232)}
            if size:
                x,y=[data[key][m][1600] for m in (500,540)]
                gap=y['axial']['second']-x['axial']['second']
                gaps[key]=dict(change=gap,core_difference=y['core']-x['core'],
                     TV_lower=abs(gap)/136**2)
    return dict(metrics=data,size=gaps)
if __name__=='__main__':
    x=summary();print(x['size'])
    Path('aperture.json').write_text(json.dumps(x,indent=1,allow_nan=False)+'\n')
