#define main othermain
#include "audit.cpp"
#undef main
int main(){
 FILE*f=fopen("bank.bin","rb");assert(fread(grid,sizeof(grid),1,f)==1);fclose(f);
 f=fopen("obs.bin","rb");assert(fread(raw,sizeof(raw),1,f)==1);fclose(f);
 auto in=fopen("output.bin","rb");auto out=fopen("clock.bin","wb");
 double row[14];
 while(fread(row,8,14,in)==14){
  int mask=row[0],id=row[1],t=row[3];
  if(row[2]!=0 || (mask!=4&&mask!=31))continue;
  Interp p(16+100*row[4],33);
  n=0;vec data{},dt{},d{};
  for(int j=0;j<265;j++)if(mask>>(j%5)&1){
   data[n]=raw[id][j]/scale;
   Interp v(j/5,53);
   for(int i=0;i<4;i++)dt[n]+=v.d[i]*raw[id][5*(v.off+i)+j%5]*5/scale;
   index1[n++]=j;
  }
  local.create(t,p,true);
  auto x=local.solve(data);coeff grad{};
  magnitude(x,grad);
  for(int j=0;j<n;j++)for(int i=0;i<16;i++)d[j]+=x[i]*p.apply(i,index1[j]+5*t,true);
  vec normal=d;local.solve(normal);double norm=dot(normal,normal);
  vec w=local.map(grad);axpy(w,-dot(w,d)/norm,normal);
  double ds=dot(normal,dt)/norm,dr=dot(w,dt);
  double align=dot(normal,dt)/sqrt(norm*dot(dt,dt));
  double ns1=0,nr1=0;
  for(int i=0;i<n;){
   double s=0,r=0;int time=index1[i]/5;
   while(i<n&&index1[i]/5==time){s+=normal[i]*dt[i]/norm;r+=w[i]*dt[i];i++;}
   ns1+=s*s;nr1+=r*r;
  }
  double val[]={double(mask),double(id),ds,dr,align,sqrt(ns1/3),sqrt(nr1/3)};
  fwrite(val,8,7,out);
 }
 fclose(in);fclose(out);
}
