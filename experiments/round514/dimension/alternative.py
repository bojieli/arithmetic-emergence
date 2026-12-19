from pathlib import Path
s=Path('clock.cpp').read_text()
g='''
Pair grad(const Pair& f){
    Pair out;
    for(int i=0;i<B;i++){
        for(int j : {(i+5)%B,(i+20)%B,leftn[i],rightn[i]}){
            double a=f.x[i], b=f.x[j], da=f.y[i], db=f.y[j];
#if TYPE==1
            double l=a*a-b*b, dl=2*(a*da-b*db),h=3*a*a+b*b, dh=6*a*da+2*b*db;
            out.x[i]+=a*l*h/(64*m*m);
            out.y[i]+=(da*l*h+a*dl*h+a*l*dh)/(64*m*m);
#else
            double l=a*a*a-b*b*b, dl=3*(a*a*da-b*b*db);
            out.x[i]+=a*a*l/(24*m*m);
            out.y[i]+=(2*a*da*l+a*a*dl)/(24*m*m);
#endif
        }
    }
    return out;
}
'''
s=s[:s.index('Pair grad')]+g+s[s.index('int main'):]
Path('edge.cpp').write_text(s)
