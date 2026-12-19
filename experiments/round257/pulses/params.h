#include <cstdio>
struct Run{
 int i,s,n,N,J,k,on,blend;
 double gamma,eps,bg,ax,ay,bx,by,phi;
 bool read(){
   return 16==scanf("%d%d%d%d%d%d%d%lf%d%lf%lf%lf%lf%lf%lf%lf",&i,&s,&n,&N,&J,&k,&on,&gamma,&blend,&eps,&bg,&ax,&ay,&bx,&by,&phi);
 }
};
