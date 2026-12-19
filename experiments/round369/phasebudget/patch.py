from pathlib import Path
s=Path('../diagnostic/diag.cu').read_text()
s=s[:s.index('__global__ void readout')]+'''__global__ void readout(const T*q,const T*p,const T*pp,int N,int center,bool first,T* result){
 int i=threadIdx.x+blockDim.x*blockIdx.x;
 if(i>=1120)return;
 int z=i%5,loc=(i/5)%56,dw=i/280-1;
 int x=N/2,y=N/2,w=N/2+center+dw;
 if(loc>=2){
    int axis=(loc-2)/18,j=(loc-2)/2%9;
    const int shift[9]={1,4,5,6,9,10,11,14,16};
    int delta=shift[j]*((loc%2)?-1:1);
    if(axis==0)x+=delta;
    if(axis==1)y+=delta; // At x=N/2 divisible by five, there is no extra z shift.
    if(axis==2)w+=delta;
 }
 int k=idx(wrap(x,N),wrap(y,N),z,wrap(w,N),N);
 result[i]=loc==1?(first?p[k]:T(.5)*(p[k]+pp[k])):q[k];
}
''' +s[s.index('template<class U>U*alloc'):]
s=s.replace('auto pts=alloc<double>(650);','auto pts=alloc<T>(1120);')
s=s.replace('readout<<<1,384>>>(q,p,pp,N,int(round(center)),','readout<<<5,256>>>(q,p,pp,N,int(floor(center)),')
s=s.replace('double trace[650];','T trace[1120];').replace('fwrite(trace,8,650,dump)!=650','fwrite(trace,sizeof(T),1120,dump)!=1120')
Path('budget.cu').write_text(s)
