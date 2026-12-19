#define main run_main
#include "restore.cu"
#undef main
int main(){
 int N=40,n=N*N*N*5,nb=(n/5+127)/128,grid=N*N*5*((N+127)/128);
 vector<T> h(n);
 auto q=alloc<T>(n),p=alloc<T>(n),v=alloc<T>(n),qq=alloc<T>(n),pp=alloc<T>(n),l=alloc<T>(n),loss=alloc<T>(n),e=alloc<T>(n),D=alloc<T>(n),MD=alloc<T>(n);
 CK(cudaMemset(p,0,n*sizeof(T)));
 while(fread(h.data(),sizeof(T),n,stdin)==n){
  CK(cudaMemcpy(q,h.data(),n*sizeof(T),cudaMemcpyHostToDevice));
  for(int c=0;c<=1;c++){
   project<<<nb,128>>>(q,v,N,c,D);
   applyM<<<grid,128>>>(D,MD,N);
   applyM<<<grid,128>>>(v,l,N);
   advance<true><<<nb,128>>>(q,p,v,qq,pp,l,loss,e,N,100,10,0,2,1,0,c,D,MD,c);
   for(auto a:{pp,e}){
    CK(cudaMemcpy(h.data(),a,n*sizeof(T),cudaMemcpyDeviceToHost));
    fwrite(h.data(),sizeof(T),n,stdout);
   }
  }
 }
 return 0;
}
