__device__ inline int delta(int a,int M){return a>M/2?a-M:a<-M/2?a+M:a;}
__device__ inline int radius2(const int x[3],Model m){
    int total=0;
    for(int j=0;j<3;j++){int d=delta(x[j]-m.ctr[j],m.M);total+=d*d;}
    return total;
}
