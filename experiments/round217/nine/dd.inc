struct D {
 double h,l;
 D(double x=0):h(x),l(0){}
 D(double x,double y):h(x),l(y){}
 D operator-()const{return {-h,-l};}
 D&operator+=(D);
};
D norm2(double x,double y){double h=x+y;return {h,y-(h-x)};}
D operator+(D a,D b){
 double s=a.h+b.h,x=s-a.h;
 return norm2(s,((a.h-(s-x))+(b.h-x))+(a.l+b.l));
}
D& D::operator+=(D x){return *this=*this+x;}
D operator-(D a,D b){return a+-b;}
D operator*(D a,D b){
 double v=a.h*b.h;
 return norm2(v,fma(a.h,b.h,-v)+(a.h*b.l+a.l*b.h));
}
D operator/(D a,D b){D v=a.h/b.h;return v+D((a-v*b).h/b.h);}
D sqrt(D x){D y=sqrt(x.h);return y+(x-y*y)/(y*2);}
D pow(D x,int n){D r=1;for(int i=0;i<n;i++)r=r*x;return r;}
double abs(D x){return abs(x.h);}
