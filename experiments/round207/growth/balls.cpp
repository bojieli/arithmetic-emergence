// Exact rooted distance histograms by factorization of the quotient.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using Count=long long;
using Hist=vector<Count>;
void emit(int L,int m,int d,int wrap,const Hist& h) {
    Count size=2LL*m, total=accumulate(h.begin(),h.end(),0LL);
    for(int j=0;j<d;++j)size*=L;
    assert(total==size && h[0]==1 && h[1]==2*d && *min_element(h.begin(),h.end())>=0);
    assert(h[0]+h[1]+h[2]==1+2*d*(d+1)+4*(m>1));
    int diameter=h.size()-1;
    while(h[diameter]==0)--diameter;
    cout<<L<<" "<<m<<" "<<d<<" "<<wrap<<" "<<diameter<<" "<<total;
    for(int r:{6,12,24,48,96})cout<<" "<<accumulate(h.begin(),h.begin()+min<int>(r+1,h.size()),0LL);
    cout<<"\n";
}
void run(int L,int m){
    const int plane=2*L*L*m;
    auto id=[&](int x,int y,int z){return (x*L+y)*m+z;};
    vector<int> dist(plane,-1), queue(plane);
    int used=1;
    dist[0]=0;
    for(int n=0;n<used;n++){
        int key=queue[n],z=key%m,y=key/m%L,x=key/(L*m);
        auto add=[&](int v){if(dist[v]<0){dist[v]=dist[key]+1;queue[used++]=v;}};
        add(id((x+1)%(2*L),y,z));
        add(id((x+2*L-1)%(2*L),y,z));
        add(id(x,(y+1)%L,(z+x)%m));
        add(id(x,(y+L-1)%L,(z+2*L-x)%m));
    }
    assert(used==plane);
    Hist xy(*max_element(dist.begin(),dist.end())+1);
    for(int a:dist)xy[a]++;
    emit(L,m,2,0,xy);
    for(int wrap:{0,1}){
        Hist h(xy.size()+L+2);
        auto interval=[&](int a,int b){if(a<=b){++h[a];--h[b+1];}};
        for(int i=0;i<plane;i++){
            int a=dist[i],b=dist[(i+wrap*plane/2)%plane];
            assert(abs(a-b)<=L);
            // For w=0,...,L-1 use the cheaper of the two winding parities.
            int last=min(L-1,(b+L-a)/2);
            interval(a,a+last);
            interval(b+1,b+L-last-1);
        }
        partial_sum(h.begin(),h.end(),h.begin());
        emit(L,m,3,wrap,h);
        Hist h4(h.size()+L);
        for(int s=0;s<L;s++)for(size_t j=0;j<h.size();j++)
            h4[j+min(s,L-s)]+=h[j];
        emit(L,m,4,wrap,h4);
    }
}
int main(){
    for(int L:{10,20,40,80,160,320})for(int m:{1,5})run(L,m);
    for(int m:{2,4,8,10,16,20,40,80})run(80,m);
}
