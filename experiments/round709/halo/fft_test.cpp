#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
using namespace std;
#include "monitor.h"
int main(){
 mass[0]=.81765;mass[1]=.415627;mass[2]=.359436;
 vector<Frame> buf(50000);
 for(int j=0;j<50000;j++){
    auto& a=buf[j];
    for(int k=0;k<3;k++){
      double f=k==0?-.819:k==1?.416:.407;
      a.v[k*5]=polar(.01,-2*j*f);
      a.g[k*5]=-a.v[k*5];
    }
 }
 analyze(buf,100000,400,1);
}
