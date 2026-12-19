template<bool full> __global__ void advance(Config c,double f,double pre,double cur,double post,History a,Angular*tmp){
 int i=blockIdx.x*256+threadIdx.x;
 Angular out={};
 if(i<c.M*c.W){
  const Z*u=a.u,*s=a.s;
  int x=i%c.M,w=i/c.M;
  Z v=u[i],q=s[i],p=a.p[i];
  double r1=c.K*(2-2*cos(2*pi*(x%5)/5)),r2=c.K*(2-2*cos(4*pi*(x%5)/5));
  Z yl={r1*v.x,r1*v.y,r2*v.z,r2*v.w};
  Z L=yl,B=mul(2*q.y,yl);
  double M=.5*real4(v,yl),ord=0.;
  #pragma unroll
  for(int h=0;h<3;h++){
    int d=h==0?1:h==1?5:4;
    if(full && h==2)continue;
    double l=h==0?c.K:h==1?c.H:0.,z=full?l:(h==0?.8*c.K:h==2?.2*c.K:0.);
    #pragma unroll
    for(int j=0;j<4;j++){
      int t=neighbor(i,x,w,d,j,c.M,c.W);
      Z dif=sub(v,u[t]);
      if(h<2)L=add(L,mul(l,dif));
      if(full||h!=1){
       Z b=s[t];double delta=q.x-b.x;
       B=add(B,mul(z*(q.y+b.y),dif));
       ord+=z*(q.y+b.y)*delta;
       M+=.5*z*(delta*delta+.5*norm(dif));
      }
    }
  }
  double n2=double(c.n*c.n),dt=c.h;
  a.force[i]=c.gamma*(deriv(q.x)*M+ord)-fifth(q.x)/(n2*n2);
  Z force=mul(c.gamma,B);
  Z next=add(sub(mul(2.,v),p),mul(.04,add(sub(mul(f,v),L),force)));
  a.p[i]=next;
  Z pt=mul(1./dt,sub(mul(pre,v),mul(cur,p)));
  Z pt1=mul(1./dt,sub(mul(cur,next),mul(post,v)));
  Z ps=add(pt,pt1),dv=sub(mul(1./post,next),mul(1./pre,p));
  out.v[0]=.25*c.kin*norm(pt);
  out.v[1]=.25*c.pot*n2*real4(p,L)/(pre*cur);
  out.v[2]=.25*c.kin*dt*n2*cur*real4(ps,force);
  out.v[3]=.25*n2*real4(sub(mul(c.pot,dv),mul(c.kin*dt*cur*cur,ps)),L)/cur;
  out.v[4]=(v.x*p.y-v.y*p.x)/dt;
  out.v[5]=(v.z*p.w-v.w*p.z)/dt;
  out.v[6]=n2*(-c.gamma*q.y*M+q.x*fifth(q.x)/(6.*n2*n2));
 }
 collect(out,tmp);
}
__global__ void neutral(Config c,double f,double pre,double cur,double post,History a,const unsigned char*zone,Mean*tmp){
 int i=blockIdx.x*256+threadIdx.x;
 Mean out={};
 if(i<c.M*c.W){
  int x=i%c.M,w=i/c.M;double dt=c.h,n2=c.n*c.n;
  double u=a.m[i],p=a.prev[i],L=0.,grad=0.,edge=0.,mask=zone[i];
  #pragma unroll
  for(int h=1;h<=5;h+=4){
   double weight=h==1?c.K:c.H;
   #pragma unroll
   for(int j=0;j<4;j++){
    int t=neighbor(i,x,w,h,j,c.M,c.W);
    double d=weight*(u-a.m[t]);L+=d;
    grad+=d*(p-a.prev[t]);
    edge+=(zone[t]-mask)*d;
   }
  }
  double F=a.force[i]-lap(c,a.force,i,x,w)/C;
  double next=2*u-p+.04*(f*u-L+F);
  a.future[i]=next;
  double pt=(pre*u-cur*p)/dt,pt1=(cur*next-post*u)/dt,ps=pt+pt1;
  double dv=next/post-p/pre;
  double diff=c.pot*dv-c.kin*dt*cur*cur*ps;
  grad*=.25*c.pot*n2/(pre*cur);
  out.v[0]=pt;out.v[1]=ps;out.v[2]=dv;out.v[3]=F;
  out.v[4]=pt*pt;out.v[5]=grad;
  out.v[6]=ps*F;out.v[7]=diff*L/cur;
  out.v[8]=edge/cur;out.v[9]=u;
  out.v[10]=mask*pt*pt;out.v[11]=mask*pt;out.v[12]=mask*grad;
  out.v[13]=mask*F;out.v[14]=mask*ps;out.v[15]=mask*ps*F;
  out.v[16]=mask*diff*L/cur;out.v[17]=mask*L/cur;
  out.v[18]=edge*dv/cur;out.v[19]=mask;
  // Sum edge/cur vanishes only for a spatially constant state.
 }
 collect(out,tmp);
}
__global__ void center(Config c,History a,Z*z,double*filter,double e0){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 int x=i%c.M,w=i/c.M;
 z[i]=mul(.5/e0,add(a.u[i],a.p[i]));
 filter[i]=.5/e0*(a.s[i].x+a.prev[i]-lap(c,a.prev,i,x,w)/C);
}
template<bool full>__global__ void stored(Config c,History a,const Z*z,const double*filter,double e0,Interaction*tmp){
 Interaction out={};int i=blockIdx.x*256+threadIdx.x;
 if(i<c.M*c.W){
  int x=i%c.M,w=i/c.M;
  Z v=z[i];
  double r1=c.K*(2-2*cos(2*pi*(x%5)/5)),r2=c.K*(2-2*cos(4*pi*(x%5)/5));
  double M=.5*(r1*(v.x*v.x+v.y*v.y)+r2*(v.z*v.z+v.w*v.w)),S=M;
  double mean=0,s=filter[i];
  #pragma unroll
  for(int h=0;h<3;h++){
   if(full&&h==2)continue;
   int d=h==0?1:h==1?5:4;
   double l=h==0?c.K:h==1?c.H:0.,b=full?l:(h==0?.8*c.K:h==2?.2*c.K:0.);
   #pragma unroll
   for(int j=0;j<4;j++){
    int t=neighbor(i,x,w,d,j,c.M,c.W);
    double angular=.5*norm(sub(v,z[t]));
    M+=.5*b*(sq(s-filter[t])+angular);
    S+=.5*l*angular;
    mean+=.5*l*sq((a.m[i]-a.m[t]+a.prev[i]-a.prev[t])*.5/e0);
   }
  }
  double n2=double(c.n*c.n);
  double e1=2.-e0;
  out.v[0]=-.5*c.gamma*n2*M*(e0*e0*nonlinear(e0*s)+e1*e1*nonlinear(e1*s));
  out.v[1]=(fifth(e0*s)*e0*s+fifth(e1*s)*e1*s)/(12*n2);
  out.v[2]=.5*n2*c.pot*(S+mean);
 }
 collect(out,tmp);
}
