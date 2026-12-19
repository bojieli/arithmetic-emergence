from ages import *
from scipy.integrate import quad
def main():
    import csv
    a=list(csv.DictReader(open('results.csv')))
    for case,names,qs,n,starts,w,e in cases():
        for sign,sgn in [('plus',1),('minus',-1)]:
            edges=sorted(set(t+shift for t in starts for shift in [-30,30,90,150]))
            def rate(u):
                b,_=free(u,starts,w,e*sgn)
                return b+.5*b*b
            exact=sum(quad(rate,l,r,epsabs=1e-14)[0] for l,r in zip(edges,edges[1:]))*1e6
            obs=next(float(z['pred'])for z in a if z['case']==case and z['kind']=='absolute' and z['sign']==sign)
            print(case,sign,'analytic point',exact,'error',obs-exact)
            assert abs(obs-exact)<1e-3
    for site in ['1','0']:
        b=[q for q in a if q['kind']=='absolute'and q['site']==site and q['sign']in ['plus','minus']]
        for period in ['preRMS','passRMS','passEnd','postEnd','tail','tailRate']:
            z=np.array([[float(q[s+period])for s in ['raw','fixed']]for q in b])
            print('site',site,period,'max abs',np.max(abs(z),0),'N improved',sum(abs(z[:,1])<abs(z[:,0])))
        for case in ['full','weak','echo','return']:
            z=[q for q in b if q['case']==case]
            print('site',site,case,'late rms age and rate',np.round([[np.mean([float(q[s+p])**2 for q in z])**.5 for p in ['tail','tailRate']]for s in ['raw','fixed']],2))
        for q in b:
            k='fixed'
            if abs(float(q[k+'tailRate']))<2:
                print('small late rates',site,q['case'],q['sign'],q['q'],[round(float(q[p]),2)for p in ['pred','rawtail','fixedtail','rawtailRate','fixedtailRate']])
if __name__=='__main__':main()
