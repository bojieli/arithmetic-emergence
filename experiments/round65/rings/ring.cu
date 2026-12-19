__device__ inline int route(int n,int t,int y,int z,int M){
    return routeDigit[((n+2)*10+t)*25+5*((M+y)%5)+(M+z)%5];
}
__device__ inline int ring(int x[3],Model m,int a,int n,int t,int*stats){
    int b=(a+1)%3,c=(a+2)%3,M=m.M,R=m.core;
    int u=delta(x[a]-m.ctr[a],M),v=delta(x[b]-m.ctr[b],M),w=delta(x[c]-m.ctr[c],M);
    if(abs(w)>R)return 0;
    int q=abs(v),d=min(q,2*R+1-max(abs(u),q)),side=v<0?-1:1;
    if(d<0||(d==0&&v<0))return 0;
    int g=route(n,t,m.ctr[b]+side*d,x[c],M);
    if(!g)return 0;
    if(g>2){
        if(abs(u)>R||q>R)return 0;
        int y=v,z=w;
        for(int i=0;i<25;i++){
            int h=route(n,t,m.ctr[b]+y,m.ctr[c]+z,M);
            if(h<3){atomicExch(stats+4,1);return 0;}
            if(h<=4)y+=h==3?-1:1;else z+=h==5?-1:1;
            if(abs(y)>R||abs(z)>R)return 0;
            if(y==v&&z==w)return g;
        }
        atomicExch(stats+4,1);return 0;
    }
    int A=2*R+1-d,s=(g==2?u:-u);
    if(q==d&&s<A)return g;
    if(s==A&&q<A)return side==1?4:3;
    if(q==A&&s>-A)return 3-g;
    if(s==-A&&q>d)return side==1?3:4;
    atomicExch(stats+4,1);return 0;
}
__global__ void makemap(int*map,Model m,int axis,int power,int stage,int*stats){
    int l=blockIdx.x*blockDim.x+threadIdx.x;if(l>=m.N/P)return;
    int M=m.M,x[3]={l%M,l/M%M,l/M/M},z[3]={};
    int digit=ring(x,m,axis,power,stage,stats);
    if(digit){
        int j=(axis+(digit-1)/2)%3,amount=digit%2?-1:1;
        int i=(j+1)%3,k=(j+2)%3;
        z[i]=(3*amount*x[k]+10*M)%5;z[k]=(-3*amount*x[i]+10*M)%5;
        int d=0;
        for(int j=0;j<3;j++)d=max(d,abs(delta(x[j]-m.ctr[j],M)));
        if(d>m.core)atomicAdd(stats,1);
        atomicMax(stats+1,d);atomicMax(stats+2,radius2(x,m));atomicAdd(stats+3,1);
        x[j]=(x[j]+M+amount)%M;
    }
    map[l]=((x[2]*M+x[1])*M+x[0])*P+25*z[2]+5*z[1]+z[0];
}
