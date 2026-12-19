from transfer import *
from assess import imp
bank839=imp('b839','../../round839/local/bank.py')
def main():
    rows=list(csv.DictReader(open('confirm.csv')))
    scores=[]
    for k in ['W','mixed','pure']:
        if k=='W':
            _,bank=orig('0','0')
        else:
            bank=bank839.open_bank('../../round839/local/'+k+'/balanced_0_.02_0_240.npy')
        i=np.arange(241)
        axis=L.track(bank,i,24)
        obs,trunc=c.local(bank,i)
        assert not trunc
        rates={
           'learned_R24':L.ticks(axis[:,1:])[:,1],
           'hilbert_R24':S.series(axis[:,0],axis[:,1:])[1],
           'oriented_R16':obs[1],
           'oriented_R24':c.oriented(axis)[1],
        }
        for name,angle in rates.items():
            w=np.polyfit(i[40:201],angle[40:201],1)[0]
            ref=(S.U/w)**2
            for cap in ['5','7']:
                for how in ['paired','passage','independent']:
                    sub=[z for z in rows if (z['k'],z['cap'],z['how'])==(k,cap,how)]
                    a,s,h=np.array([[float(z[t]) for t in ['A','s','H']] for z in sub]).T
                    e=-a/(ref+2*s*s)-1
                    scores.append(dict(profile=k,gap=cap,how=how,calibration=name,w=w,Href=ref,med=np.nanmedian(e)*100,passA=sum(abs(e)<.02),passH=sum(abs(h/ref-1)<.02)))
    c.write('calibration.csv',scores)
if __name__=='__main__':main()
