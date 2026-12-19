#include <random>
#include <cstdio>
int main(){
 for(int s=1;s<=19;s++){
  if(s>1&&s<9)continue;
  std::mt19937_64 rng(s);std::normal_distribution<double> norm;
  for(int k=2;k<=50;k++){double x=norm(rng),y=norm(rng);printf("%d %d %.17g %.17g\n",s,k,x,y);}
 }
}
