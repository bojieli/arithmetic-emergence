import numpy as np,json
for line in open('data.jsonl'):
 name,a,d=json.loads(line)
 print(name)
 for i in range(0,len(d)-500,500):
    n1,n2=np.array([[r['N1'],r['N2']] for r in d[i:i+501]]).T
    q=n1+n2
    z=n2-4*n1
    def amp(w):
        return np.fft.rfft((w-w.mean())*np.hanning(len(w)),65536)
    k=abs(amp(q))[132:].argmax()+132
    print(i*10,'I mean %.3f sd %.3f Q sd %.3f, I/Q at Q peak %.4f rel N1'% (z.mean(),z.std(),q.std(),abs(amp(z)[k]/amp(q)[k])),np.round(amp(n1)[k]/amp(q)[k],4))
