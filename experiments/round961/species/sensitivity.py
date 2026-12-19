import transfer as t
from transfer import *
original=t.model
def variant(kind,q):
    if kind.startswith('fold'):
        src='lmp'.replace(q,'')
        return 'l',weights(src,src[0],int(kind[-1]))
    if kind.startswith('single'):return 'p',weights('p','p',int(kind[-1]))
    if kind.startswith('all'):return 'l',weights('lmp','l',int(kind[-1]))
    return original(kind,q)
t.model=variant
for q in 'lmp':
    z=windows(q,q)
    print('tangent scale',q,rms(z), 'relative feature variation',rms(z[:,1:])/rms(z[:,0]))
for kind in ('fold5','fold3','single5','single3','single1','all3','all1'):
    print(kind,'raw/corrected individual signed odd wmOdd W M P',rate(kind).T.round(3))
    for site in (1,0):
        rows=archive(site,kind)
        def err(sel,d=0):return rms([r['fixedtail'] for r in rows if r['diff']==d and r['q'] in sel])
        print(site,'tail overall W M P WMdiff',np.round([err(q)for q in ['lmp','l','m','p']]+[err('m',1)],3))
# direct misspecification of the calibration table with reference W in place of M/P
for q in 'mp':
    a=iso(q);b=iso('l')
    p=phase(a,'project');bp=phase(b,'project')
    common=p<=bp[-1]
    print(q,'W curve substituted on isolated, N',sum(common),'inferred isolated time at 712',CubicSpline(bp,np.arange(len(b)))(p[712]),'launch feature differences',V.features(a)[:1,1:]-V.features(b)[:1,1:])
