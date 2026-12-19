struct Sample{double x,w,energy,z,re,im; double2 tag;};
__global__ void project(Graph g,const double*u,const double*p,const Center*c, Sample*record){
 double X=c->x,W=c->w; int ix=floor(X),iw=floor(W);
 double v=0,s=0;
 for(int j=-1;j<=2;j++)for(int k=-1;k<=2;k++){
  int base=g.id((ix+j+g.m)%g.m,0,(iw+k+g.n)%g.n);
  double coef=cubic(j,X-ix)*cubic(k,W-iw)/5;
  for(int r=0;r<5;r++){
   int i=base+r; double e,f=g.rhs(i,u,e);
   s+=coef*u[i];v+=coef*((u[i]-p[i])/g.dt+.5*g.dt*f);
  }
 }
 record->x=X;record->w=W;record->re=s;record->im=-v/sqrt(1.3);
}
__global__ void energy(Graph g,const Moment*part,int nb,Sample*record){
 double e=0,z=0;
 for(int i=threadIdx.x;i<nb;i+=256){e+=part[i].e;z+=part[i].z;}
 double E=sum256(e),Z=sum256(z);
 if(!threadIdx.x){record->energy=E*.004;record->z=Z*.008;}
}
