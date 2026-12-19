from run import *
import subprocess,tempfile,sys
def setup():
 s=Path('design.cpp').read_text().split('int main(){')[0]
 s=s.replace('Observation observe(', 'double amplitude;\nObservation observe(')
 s=s.replace('return {.02*B.S*E[0]', '''int j0=floor(center[0]);
 amplitude=0;
 for(int j=-1;j<=2;j++)amplitude+=cubic(j,center[0]-j0)*u[0][wrap(j0+j)];
 return {.02*B.S*E[0]''')
 s+='''
array<double,3> measurements(array<double,3> p){
 auto o=observe(p[1],p[2],transverse_shape(p[0]));
 return {o.E,o.v,amplitude};
}
int main(){
 ifstream in("profiles.txt");in>>cx;for(auto&x:lx)in>>x;in>>cy;for(auto&y:ly)in>>y;assert(in);
 cout<<setprecision(17);
 int id;double e,v,b;
 while(cin>>id>>e>>v>>b){
  array<double,3> obs{e,v,b},u{1.,b,v};
  for(int it=0;it<20;it++){
   auto pred=measurements(u);
   double J[3][4],err=0;
   for(int i=0;i<3;i++)err=max(err,abs(pred[i]/obs[i]-1.));
   if(err<1e-11){cout<<id<<" "<<u[0]<<" "<<u[1]<<" "<<u[2]<<" "<<err<<" "<<it<<endl;break;}
   assert(it<19);
   double h=1.e-5;
   for(int i=0;i<3;i++){
     auto w=u;w[i]+=h;
     auto q=measurements(w);
     for(int j=0;j<3;j++)J[j][i]=(q[j]-pred[j])/h;
     J[i][3]=obs[i]-pred[i];
   }
   for(int i=0;i<3;i++){
     int j=i;
     for(int k=i+1;k<3;k++)if(abs(J[k][i])>abs(J[j][i]))j=k;
     swap(J[j],J[i]);double t=J[i][i];assert(abs(t)>1.e-9);
     for(int k=0;k<4;k++)J[i][k]/=t;
     for(int j=0;j<3;j++)if(j!=i){
      t=J[j][i];for(int k=i;k<4;k++)J[j][k]-=t*J[i][k];
     }
   }
   for(int i=0;i<3;i++)u[i]+=J[i][3];
  }
 }
}
'''
 Path('inverse.cpp').write_text(s)
def main():
 if '--setup' in sys.argv:setup();return
 table=rows(Path('cases.txt'))
 ready=[r for r in table if Path('truth%d.txt'%int(r[0])).exists()]
 data={}
 for case in ready:
  d,x=raw(case)
  data[int(case[0])]=[*x['rounded'],float('%.8g'%d[-1][0][4])]
 if '--generate' in sys.argv:
  with tempfile.TemporaryDirectory() as b:
   f=Path(b)/'inverse'
   subprocess.run(['c++','-std=c++17','-O3','inverse.cpp','-o',str(f)],check=True)
   out=subprocess.check_output([str(f)],input=''.join(f'{i} {v[0]} {v[1]} {v[2]}\n' for i,v in data.items()),text=True)
   Path('inversion.txt').write_text(out)
 records=[]
 for i,w,a,v,err,n in rows(Path('inversion.txt')):
  i=int(i)
  rec=dict(id=i,measurements=data[i],parameters=[w,a,v],errors=[abs(x-y) for x,y in zip([w,a,v],table[i][1:4])],iterations=n,residual=err)
  records.append(rec)
 assert len(records)==len(ready)
 print(len(records),'max parameter errors',*[max(r['errors'][j] for r in records) for j in range(3)])
 Path('inverse.json').write_text(json.dumps(records,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
