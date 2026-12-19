#include "tilt.h"
#include <vector>
#include <cstdio>
#include <cstdlib>
int main(int argc,char**argv){
    if(argc!=2)return 1;
    std::vector<double> x(729*605*5);
    FILE* f=fopen(argv[1],"rb");
    if(!f||fread(x.data(),8,x.size(),f)!=x.size()||fgetc(f)!=EOF)return 2;
    fclose(f);
    double row[3],dst[10];
    while(fread(row,8,3,stdin)==3){
        tilted(x.data(),row[0],row[1],row[2],dst,dst+5);
        if(fwrite(dst,8,10,stdout)!=10)return 3;
    }
}
