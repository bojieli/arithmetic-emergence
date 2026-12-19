from integrate import *
def main():
    cal=tables(np.arange(1081))
    idx=np.arange(1081)
    for names,n,qs,windows in suite():
        odd=[];agg=[]
        print(names)
        for tag in names:
            row=[]
            for q in qs:
                x=record(tag,q,0,n)
                R=emit(x,q,cal,coeff)
                age=R-cal['l'][1][:len(R),0,None]
                row.append(age)
            row=np.array(row)
            odd.append(row[1:]-row[:1])
        z=(odd[0]-odd[1])/2 if len(odd)==2 else odd[0]
        print('signed differential milliradians at 540,712,last',np.round(z[:,[540,712,n]]*1e3,5))
    for sigma in [0,1,10]:
        out=[]
        for names,n,qs,windows in suite():
            A=[]
            for tag in names:
                rr=[]
                for q in qs:
                    x=record(tag,q,0,n)
                    R=emit(x,q,cal,coeff)
                    # only perturb the evaluator reference for M/P in the first sign.
                    c=cal['l'][1][:len(R),0]*(1+1e-6*sigma*(q!='l' and tag==names[0]))
                    rr.append(scored(idx[:len(R)],R,c,windows))
                A.append(np.array(rr)[1:]-np.array(rr)[:1])
            out.extend(((A[0]-A[1])/2 if len(A)>1 else A[0]).reshape(-1,2))
        print('reference drift ppm',sigma,'odd RMS',V.rms(out))
if __name__=='__main__':main()
