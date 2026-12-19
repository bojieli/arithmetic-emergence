int main(){
 cout<<setprecision(17);
 int b;double gamma;
 while(cin>>M>>twist>>W>>b>>gamma){
  S=24*12*W*M;
  Graph a(b);int i=no(7,4,6,0);
  for(double amp:{4.,-4.,.04,-.04}){
   State t{};t.u[i]=amp;
   for(int n=0;n<(abs(amp)>1?1:120);n++){
    a.advance(t,n,gamma);cout<<t.u[i]<<" ";
   }
  }
  cout<<endl;
 }
}
