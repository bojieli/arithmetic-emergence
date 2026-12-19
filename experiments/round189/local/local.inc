static int panel(int x,int y,int a){
 switch(a){
 case 0:return x==0&&y==0;
 case 1:return y==0&&(x<=1||x==4);
 case 2:return y==0;
 case 3:return (x<=1||x==4)&&(y<=1||y==4);
 default:return true;
 }
}
static const int countxy[]={1,3,5,9,25};
