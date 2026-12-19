#include <cstdio>
struct Run{
 int i,s,n,N,J,k,on,blend;
 double gamma,eps,bg,ax,ay,bx,by,phi;int shift,width;
 bool read(){
   return 18==scanf("%d%d%d%d%d%d%d%lf%d%lf%lf%lf%lf%lf%lf%lf%d%d",&i,&s,&n,&N,&J,&k,&on,&gamma,&blend,&eps,&bg,&ax,&ay,&bx,&by,&phi,&shift,&width);
 }
};
