#include "ovelha2.c"
/* escreve grades de distancia + material para marching cubes */
static void g(const char*nm,float(*f)(V),V a,V b,float h){int nx=(b.x-a.x)/h+1,ny=(b.y-a.y)/h+1,nz=(b.z-a.z)/h+1;char fn[99];sprintf(fn,"g_%s.bin",nm);FILE*o=fopen(fn,"wb");
 float H[7]={nx,ny,nz,a.x,a.y,a.z,h};fwrite(H,4,7,o);long N=(long)nx*ny*nz;float*d=malloc(N*4);unsigned char*m=malloc(N);long c=0;
 for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)for(int k=0;k<nz;k++){M=0;d[c]=f(v3(a.x+i*h,a.y+j*h,a.z+k*h));m[c++]=M;}
 fwrite(d,4,N,o);fwrite(m,1,N,o);fclose(o);printf("%s %d %d %d\n",nm,nx,ny,nz);}
int main(){eixo();
 g("corpo",corpo,v3(-.60f,.22f,-.30f),v3(.66f,1.08f,.30f),.006f);
 float(*lf[4])(V)={l1,l2,l3,l4},(*cf[4])(V)={c1,c2,c3,c4};char n[9];
 for(int i=0;i<4;i++){float z=i&1?-1:1;V a=i<2?v3(.17f,-.006f,.04f):v3(-.44f,-.006f,.04f),b=i<2?v3(.36f,.46f,.18f):v3(-.22f,.46f,.19f);if(z<0){float t=a.z;a.z=-b.z;b.z=-t;}sprintf(n,"perna%d",i);g(n,lf[i],a,b,.0025f);b.y=.07f;sprintf(n,"casco%d",i);g(n,cf[i],a,b,.0015f);}
 g("cabeca",cabe,v3(.44f,.68f,-.11f),v3(.80f,1.08f,.11f),.0018f);
 g("orelha0",o1,v3(.36f,.78f,.02f),v3(.62f,1.08f,.25f),.0016f);g("orelha1",o2,v3(.36f,.78f,-.25f),v3(.62f,1.08f,-.02f),.0016f);
 V ec=hw(v3(EU,EVV,EW));for(int s=-1;s<2;s+=2)g(s>0?"olho0":"olho1",olho,v3(ec.x-.035f,ec.y-.035f,s*EW-.034f),v3(ec.x+.035f,ec.y+.035f,s*EW+.034f),.0006f);
 for(int q=11;q<NPT;q++){Pt*t=PT+q;V a=t->a,b=t->b;a.x-=.01f;a.y-=.01f;a.z-=.01f;b.x+=.01f;b.y+=.01f;b.z+=.01f;g(t->nm,t->f,a,b,t->id==3?.0015f:.0032f);}
}
