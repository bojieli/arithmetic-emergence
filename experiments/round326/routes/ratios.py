from run import *
def comparisons(v):
    d={(r['n'],r['group'],r['level'],r['order'],r['drop']):r for r in v}
    data=[]
    for n,q in [(32,13),(48,17)]:
        for group,lab in [('base',q),('triple',3*q)]:
            for a in (1,2):
                for h in (2,4):
                    if (n,group,a,h,3*lab) not in d:continue
                    clean,drop2,drop3=[d[n,group,a,h,w] for w in (0,2*lab,3*lab)]
                    floor=clean['floor']
                    def pair(which):
                        c,b,y=[complex(*r[which][-1]) for r in [clean,drop2,drop3]]
                        return c-y,y if h==2 else y-b
                    ap,bp=pair('pred');ao,bo=pair('obs')
                    ref=ap/bp;obs=ao/bo;limit=91/27
                    data.append(dict(n=n,group=group,a=a,order=h,pred=pack([ref])[0],obs=pack([obs])[0],
                        relative=abs(obs/ref-1),vs_limit=abs(obs/limit-1),resolved=min(abs(ap),abs(bp))>2*floor,
                        path13=abs(ao),path22=abs(bo),floor=floor))
                    print(n,group,a,h,*[format(x,'.6g') for x in [ref.real,ref.imag,obs.real,obs.imag,abs(obs/ref-1),abs(obs/limit-1)]],data[-1]['resolved'])
    return data
if __name__=='__main__':
    if '--partial' in sys.argv:comparisons(score(True))
    else:
        x=comparisons(json.loads(Path('results.json').read_text()));assert len(x)==16
        Path('ratios.json').write_text(json.dumps(x,indent=2)+'\n')
