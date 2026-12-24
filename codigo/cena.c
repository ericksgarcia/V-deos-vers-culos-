#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define W 1080
#define H 1920
#define HW 540
#define HH 960
#define QW 270
#define QH 480
#define T 17.f
#define TAU 6.2831853f
#define CY 1090.f
#define FL 1950.f
typedef struct{float x,y,z,nx,ny,nz,ao,m,id;}P; typedef struct{int x,y,w,h;float a,o,g;unsigned char*m,*s;}Tx;
typedef struct{float ex,ey,ez,c,s,yaw;}Cam;
typedef struct{int w,h;float s;float*c,*bg,*bz,*D;}Bf; // c: cor, bg/bz/D: metade
static unsigned sd=12345;static float rn(){sd=sd*1664525u+1013904223u;return (sd>>8)/16777216.f;}
static float cl(float x){return x<0?0:x>1?1:x;} static float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);} static float mx(float a,float b,float t){return a+(b-a)*t;}
static float hs2(int i,int j){unsigned n=i*374761393u+j*668265263u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffffff)/16777216.f;}
static float vn(float x,float y){int i=floorf(x),j=floorf(y);float f=x-i,g=y-j;f=f*f*f*(f*(f*6-15)+10);g=g*g*g*(g*(g*6-15)+10);return mx(mx(hs2(i,j),hs2(i+1,j),f),mx(hs2(i,j+1),hs2(i+1,j+1),f),g);}
static float rid(float x,float y){float a=.5f,s=0,w=1;for(int i=0;i<7;i++){float n=1-fabsf(2*vn(x,y)-1);n*=n;s+=a*n*w;w=cl(n*1.6f);float X=x*1.62f+y*1.18f,Y=y*1.62f-x*1.18f;x=X+7.3f;y=Y+3.1f;a*=.5f;}return s;}
static float ter(float x,float z){float r=sqrtf(x*x+z*z),f=atan2f(z,x);float sh=12.5f+3.5f*vn(cosf(f)*2+5,sinf(f)*2+5);float k=cl((r-sh)/30);float A=8.5f+8.5f*(.5f-.5f*cosf(2*f))+5*vn(cosf(f)*3+9,sinf(f)*3+2);
 float g=1-.55f*expf(-powf(f/.30f,2)); return A*g*(k*.55f+.45f*k*k)*(.42f+1.15f*rid(x*.043f+3,z*.043f+8))*1.02f-(1-k)*.0f-.35f+k*.5f+(r<sh?-.5f:.55f*rid(x*.3f,z*.3f)*cl((r-sh)/3));}
static void splat(Bf*b,float x,float y,float s,float R,float G,float B){
 if(s<.75f){int i=floorf(x),j=floorf(y);if(i<0||j<0||i>=b->w-1||j>=b->h-1)return;float u=x-i,v=y-j,w[4]={(1-u)*(1-v),u*(1-v),(1-u)*v,u*v};for(int k=0;k<4;k++){float*p=b->c+((j+(k>>1))*b->w+i+(k&1))*3;p[0]+=R*w[k];p[1]+=G*w[k];p[2]+=B*w[k];}return;}
 float r2=s*s*3.2f;int rr=ceilf(sqrtf(r2)),i0=ceilf(x-rr),i1=floorf(x+rr),j0=ceilf(y-rr),j1=floorf(y+rr);if(i1<0||j1<0||i0>=b->w||j0>=b->h)return;float n=3.f/(3.14159f*r2);R*=n;G*=n;B*=n;
 if(i0<0)i0=0;if(j0<0)j0=0;if(i1>=b->w)i1=b->w-1;if(j1>=b->h)j1=b->h-1;for(int j=j0;j<=j1;j++){float dy=(j-y)*(j-y);float*p=b->c+(j*b->w+i0)*3;for(int i=i0;i<=i1;i++,p+=3){float w=1-((i-x)*(i-x)+dy)/r2;if(w>0){w*=w;p[0]+=R*w;p[1]+=G*w;p[2]+=B*w;}}}}
static float FB[H*W*4];
static void sw_(int bw,int bh,float x,float y,float s,float R,float G,float B,float w0){float r2=s*s*2.6f;if(r2<1.3f)r2=1.3f;float rr=sqrtf(r2);int i0=ceilf(x-rr),i1=floorf(x+rr),j0=ceilf(y-rr),j1=floorf(y+rr);if(i0<0)i0=0;if(j0<0)j0=0;if(i1>=bw)i1=bw-1;if(j1>=bh)j1=bh-1;float q=1/r2;for(int j=j0;j<=j1;j++){float dy=(j-y)*(j-y);float*p=FB+((size_t)j*bw+i0)*4;for(int i=i0;i<=i1;i++,p+=4){float w=1-((i-x)*(i-x)+dy)*q;if(w>0){w*=w*w0;p[0]+=R*w;p[1]+=G*w;p[2]+=B*w;p[3]+=w;}}}}
static void junta(float*c,int n){for(int i=0;i<n;i++){float*f=FB+i*4;if(f[3]<=1e-4f)continue;float a=1-expf(-f[3]*1.5f),k=a/f[3];c[i*3]=c[i*3]*(1-a)+f[0]*k;c[i*3+1]=c[i*3+1]*(1-a)+f[1]*k;c[i*3+2]=c[i*3+2]*(1-a)+f[2]*k;}}
static void disc(Bf*b,float x,float y,float s,float R,float G,float B){int i0=ceilf(x-s-1),i1=floorf(x+s+1),j0=ceilf(y-s-1),j1=floorf(y+s+1);float n=1/(3.14159f*s*s);if(i0<0)i0=0;if(j0<0)j0=0;if(i1>=b->w)i1=b->w-1;if(j1>=b->h)j1=b->h-1;for(int j=j0;j<=j1;j++)for(int i=i0;i<=i1;i++){float d=sqrtf((i-x)*(i-x)+(j-y)*(j-y));float w=cl(s+.8f-d)*(.75f+.5f*d/s)*n;float*p=b->c+(j*b->w+i)*3;p[0]+=R*w;p[1]+=G*w;p[2]+=B*w;}}
// chaves da camera
#define K 7
static const float kt[K]={0,2.5f,5.6f,8.6f,11.5f,14.3f,17};
static const float kv[5][K]={{52,90,172,228,258,292,412},{3.25f,3.55f,8.6f,6.5f,5.1f,5.0f,3.25f},{.80f,.85f,1.55f,1.40f,1.30f,1.25f,.80f},{-.56f,-.50f,-.25f,.10f,.10f,.05f,-.56f},{0,0,0,0,0,0,0}};
static float key(int c,float t){float per=c==0?360:0,add=0;while(t<0){t+=T;add-=per;}while(t>=T){t-=T;add+=per;}int i=0;while(i<K-2&&t>=kt[i+1])i++;float h=kt[i+1]-kt[i];
 float d[4];/*inclinacoes*/for(int j=0;j<2;j++){int q=i+j;float hl,hr,dl,dr;if(q==0||q==K-1){hl=kt[K-1]-kt[K-2];dl=(kv[c][K-1]-kv[c][K-2])/hl;hr=kt[1];dr=(kv[c][1]-kv[c][0])/hr;}else{hl=kt[q]-kt[q-1];dl=(kv[c][q]-kv[c][q-1])/hl;hr=kt[q+1]-kt[q];dr=(kv[c][q+1]-kv[c][q])/hr;}d[j]=dl*dr<=0?0:3*(hl+hr)/((2*hr+hl)/dl+(hr+2*hl)/dr);}
 float u=(t-kt[i])/h,u2=u*u,u3=u2*u;return add+(2*u3-3*u2+1)*kv[c][i]+(u3-2*u2+u)*h*d[0]+(3*u2-2*u3)*kv[c][i+1]+(u3-u2)*h*d[1];}
static float CO[5];static int CI=0;
static Cam cam(float t){if(CI){Cam c;float a=CO[0]*TAU/360;c.ex=CO[3]+CO[1]*cosf(a);c.ez=CO[4]+CO[1]*sinf(a);c.ey=CO[2];c.yaw=a;c.c=cosf(a);c.s=sinf(a);return c;}float a=key(0,t)*TAU/360,d=key(1,t);Cam c;c.ex=key(3,t)+d*cosf(a);c.ez=d*sinf(a);c.ey=key(2,t);c.yaw=a;c.c=cosf(a);c.s=sinf(a);return c;}
// frente = -(c,s); direita: tela x
static inline float prj(const Cam*c,float s,float x,float y,float z,float*X,float*Y){float dx=x-c->ex,dz=z-c->ez,D=-(dx*c->c+dz*c->s),R=(dx*c->s-dz*c->c);if(D<.12f)return -1;float f=FL*s/D;*X=W*s*.5f+R*f;*Y=CY*s-(y-c->ey)*f;return D;}
static const float MD[3]={.890f,.415f,.189f}; // lua
#define NP 1440
#define NR 300
static float vt[NR][NP][3],vs[NR][NP][4];
#define NT 520000
static float tp[NT][5];
#define NS 9000
static float sr[NS][6];
#define NM 1500
static float mo[NM][8];
static P*p;static float (*q4)[4];static int N;static float ar[4];
#define AW 1.3e-6f
static float tL,thope,tdark;
static void sky(float dx,float dy,float dz,float*o){float e=dy;float h=expf(-fabsf(e)*7);float m=dx*MD[0]+dy*MD[1]+dz*MD[2];float g=powf(cl(m),26),g2=powf(cl(m),500);float az=.5f+.5f*(dx*.94f+dz*.33f);float b=(1-.5f*tdark);
 o[0]=.0015f+h*(.005f+.022f*az*az)*b+g*.05f*b+g2*.35f*b+h*tL*.035f;o[1]=.003f+h*(.012f+.042f*az*az)*b+g*.09f*b+g2*.48f*b+h*tL*.02f;o[2]=.009f+h*(.034f+.085f*az*az)*b+g*.17f*b+g2*.65f*b;}
static int PH=0;static float (*wp)[8];
static float rocha(float x,float y,float z,float far){float k=ter(x,z);float u=x*.85f+y*.62f,w=z*.85f-y*.50f;k+=.95f*rid(u*.42f+11,w*.42f+5);if(far<60)k+=.10f*rid(u*2.3f,w*2.3f+9);return k;}
static void solo(Bf*b,const Cam*c,float sg,int w,int h,float f2){for(int y=0;y<h;y++)for(int x=0;x<w;x++){int i=y*w+x;float z=b->bz[i];if(z>1e8)continue;float a=(x+.5f-w*.5f)/f2,e=(CY*w/(float)W-y-.5f)/f2*sg;float X=c->ex+(-c->c+a*c->s)*z,Z=c->ez+(-c->s-a*c->c)*z,Y=c->ey*sg*0+c->ey+e*z;if(sg<0)Y=-(c->ey-(CY*w/(float)W-y-.5f)/f2*-1*z)*0+fabsf(-c->ey-((-1)*(CY*w/(float)W-y-.5f)/f2)*z*-1)*0+((y+.5f-CY*w/(float)W)/f2*z-c->ey);if(Y<0)Y=0;
  float ep=fmaxf(.030f,z*1.1f/f2),h0=rocha(X,Y,Z,z),hx=rocha(X+ep,Y,Z,z)-h0,hz=rocha(X,Y,Z+ep,z)-h0,l=1/sqrtf(hx*hx+hz*hz+ep*ep),nx=-hx*l,ny=ep*l,nz=-hz*l;
  float dl=rid(X*.42f*.85f+Y*.26f+11,Z*.42f*.85f-Y*.21f+5);float cav=ss(.10f,.62f,dl);float m=cl(nx*MD[0]+ny*MD[1]+nz*MD[2]);
  float sn=ss(.50f,.66f,ny+.10f*(dl-.4f)+.010f*(Y-6))*ss(1.2f,4.5f,Y+2.5f*vn(X*.35f,Z*.35f));float st=vn(Y*1.7f+2*vn(X*.2f,Z*.2f),X*.12f+Z*.1f);float ro=(.055f+.075f*st)*(.45f+.75f*cav);float al=mx(ro,.78f,sn);float ao=mx(.40f+.60f*cav,.80f+.2f*cav,sn);
  float rr=sqrtf(X*X+Y*Y+Z*Z)+.1f;float wr=cl(-(nx*X+ny*(Y-1.6f)+nz*Z)/rr*.85f+.15f)*expf(-(rr-12)/17);float bb=(1-.38f*tdark)*(1-.35f*tL);float fog=1-expf(-z*.017f-expf(-Y*.45f)*.55f);float fr=(.0075f+.004f*thope)*bb+tL*.010f,fg=.0175f*bb+tL*.005f,fb=.044f*bb;
  float*o=b->bg+i*3;float M1=m*al*ao*.34f*bb,A1=al*ao*(.4f+.6f*ny)*bb,W1=wr*(al+.03f)*ao*tL;o[0]=mx(M1*.74f+A1*.020f+W1*.58f,fr,fog);o[1]=mx(M1*.88f+A1*.038f+W1*.32f,fg,fog);o[2]=mx(M1*1.14f+A1*.085f+W1*.11f,fb,fog);}}
static void render(Bf*b,float t,int fl){ float sg=fl?-1:1;Cam c=cam(t),cs[8];for(int i=0;i<8;i++)cs[i]=cam(t+(i/7.f-.5f)*.3f/30);int w=b->w/2,h=b->h/2;float s2=b->s*.5f;if(PH==2)goto fig;
 memset(b->c,0,b->w*b->h*12);for(int i=0;i<w*h;i++){b->bz[i]=1e9;b->D[i]=1e9;}
 float f2=FL*s2;for(int y=0;y<h;y++)for(int x=0;x<w;x++){float a=(x+.5f-w*.5f)/f2,e=(CY*s2-y-.5f)/f2*sg;float l=1/sqrtf(1+a*a+e*e);float dx=(-c.c+a*c.s)*l,dz=(-c.s-a*c.c)*l;sky(dx,e*l,dz,b->bg+(y*w+x)*3);}
 // montanhas
 static float X[NR][NP],Y[NR][NP],Z[NR][NP];for(int i=0;i<NR;i++)for(int j=0;j<NP;j++)Z[i][j]=prj(&c,s2,vt[i][j][0],sg*vt[i][j][1]+(fl?0:0),vt[i][j][2],&X[i][j],&Y[i][j]);
 for(int i=0;i<NR-1;i++)for(int j=0;j<NP;j++){int j2=(j+1)%NP;int I[4]={i,i,i+1,i+1},J[4]={j,j2,j,j2};for(int q=0;q<2;q++){int a=q,b1=q?3:1,d=2;/*0,1,2 | 1,3,2*/float x0=X[I[a]][J[a]],x1=X[I[b1]][J[b1]],x2=X[I[d]][J[d]],y0=Y[I[a]][J[a]],y1=Y[I[b1]][J[b1]],y2=Y[I[d]][J[d]],z0=Z[I[a]][J[a]],z1=Z[I[b1]][J[b1]],z2=Z[I[d]][J[d]];if(z0<1||z1<1||z2<1)continue;
   float mnx=fminf(x0,fminf(x1,x2)),mxx=fmaxf(x0,fmaxf(x1,x2)),mny=fminf(y0,fminf(y1,y2)),mxy=fmaxf(y0,fmaxf(y1,y2));if(mxx<0||mnx>=w||mxy<0||mny>=h)continue;float A=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0);if(fabsf(A)<1e-6f)continue;A=1/A;
   int ix0=fmaxf(0,floorf(mnx)),ix1=fminf(w-1,ceilf(mxx)),iy0=fmaxf(0,floorf(mny)),iy1=fminf(h-1,ceilf(mxy));float*s0=vs[I[a]][J[a]],*s1=vs[I[b1]][J[b1]],*sd2=vs[I[d]][J[d]];
   for(int y=iy0;y<=iy1;y++)for(int x=ix0;x<=ix1;x++){float px=x+.5f,py=y+.5f;float w1=((px-x0)*(y2-y0)-(x2-x0)*(py-y0))*A,w2=((x1-x0)*(py-y0)-(px-x0)*(y1-y0))*A,w0=1-w1-w2;if(w0<-1e-3f||w1<-1e-3f||w2<-1e-3f)continue;float z=1/(w0/z0+w1/z1+w2/z2);int k=y*w+x;if(z>=b->bz[k])continue;b->bz[k]=z;
(void)s0;(void)s1;(void)sd2;}}}
 solo(b,&c,sg,w,h,f2);
 // borrao de movimento horizontal do fundo
 {float dy=fabsf(cs[7].yaw-cs[0].yaw)*f2;int R=dy*.5f;if(R>0){static float ln[HW*3];for(int y=0;y<h;y++){float*r=b->bg+y*w*3;memcpy(ln,r,w*12);for(int k=0;k<3;k++){float s=0;int n=0;for(int x=-R;x<w;x++){if(x+R<w){s+=ln[(x+R)*3+k];n++;}if(x-R-1>=0){s-=ln[(x-R-1)*3+k];n--;}if(x>=0)r[x*3+k]=s/n;}}}}}
 // figuras: posicoes
 if(!wp)wp=malloc(N*32);
 float lift=.25f*(1-ss(9.0f,10.6f,t)*(1-ss(15.2f,16.9f,t)))-.25f*ss(9.0f,10.6f,t)*(1-ss(15.2f,16.9f,t));float turn=-.10f*sinf(TAU*t*2/T);float trem=.0022f*(1-tL)*sinf(TAU*t*150/T);
 float ca=cosf(-lift),sa=sinf(-lift),ct=cosf(turn),st=sinf(turn),br=1+.010f*sinf(TAU*t*6/T);
 float area2=FL*b->s;for(int i=0;i<N;i++){float x=p[i].x,y=p[i].y,z=p[i].z,nx=p[i].nx,ny=p[i].ny,nz=p[i].nz,a=1,set=1;int id=p[i].id;
  if(id<2){if(id==1){float k=cl((x-.36f)/.16f)*ss(.62f,.80f,y),dx=x-.38f,dy=y-.78f;float X1=dx*ca-dy*sa,Y1=dx*sa+dy*ca,nX=nx*ca-ny*sa,nY=nx*sa+ny*ca;dx=mx(dx,X1,k);dy=mx(dy,Y1,k);nx=mx(nx,nX,k);ny=mx(ny,nY,k);float X2=dx*ct-z*st,Z2=dx*st+z*ct;x=.38f+mx(dx,X2,k);z=mx(z,Z2,k);y=.78f+dy;float q=nx*ct-nz*st;nz=nx*st+nz*ct;nx=q;}
   else if(y>.38f){y=.38f+(y-.38f)*br;z*=br;} x+=-.62f+trem;}
  else{ x=.68f-x;z=.02f-z;nx=-nx;nz=-nz; float*r=q4[i],hh=y/2.f,d0=8.2f+hh*.75f+r[0]*.5f,k=cl((t-d0)/1.1f);if(k<=0||t>16.95f){wp[i][6]=0;continue;}float e=1-powf(1-k,3),q=1-e;
   if(q>0){float an=r[1]*TAU+q*6+hh*4,rad=q*(.25f+1.1f*r[2]);x=mx(.68f,x,e)+cosf(an)*rad;z=mx(0,z,e)+sinf(an)*rad;y=mx(3.2f+r[3]*3.f,y,e);}
   float o=ss(14.75f+r[2]*.9f,16.1f+r[2]*.8f,t);if(o>0){float an=r[1]*TAU+o*3;x+=o*cosf(an)*(.3f+r[3]*.9f);z+=o*sinf(an)*(.3f+r[3]*.9f);y+=o*o*(1.2f+2.6f*r[0]);}
   a=ss(0,.12f,k)*(1-o)*(o>.0f?1-.90f*ss(0,.25f,o):q>.02f?.8f:1);set=(q<.01f&&o<.01f);}
  float*o=wp[i];o[0]=x;o[1]=y;o[2]=z;o[3]=nx;o[4]=ny;o[5]=nz;o[6]=a;o[7]=set;}
 // profundidade
 for(int i=0;i<N;i++){float*o=wp[i];if(o[6]<=0||!o[7])continue;float X,Y,z=prj(&c,s2,o[0],sg*o[1],o[2],&X,&Y);if(z<0)continue;int u=X,v=Y;if(X>=0&&Y>=0&&u<w&&v<h&&z<b->D[v*w+u])b->D[v*w+u]=z;}
 {static float E[HH*HW],F[HH*HW];int q=1;for(int y=0;y<h;y++)for(int x=0;x<w;x++){float m=1e9;for(int j=-q;j<=q;j++)for(int i=-q;i<=q;i++){int u=x+i,v=y+j;if(u>=0&&v>=0&&u<w&&v<h&&b->D[v*w+u]<m)m=b->D[v*w+u];}E[y*w+x]=m;}for(int y=0;y<h;y++)for(int x=0;x<w;x++){float m=0;for(int j=-q;j<=q;j++)for(int i=-q;i<=q;i++){int u=x+i,v=y+j;if(u>=0&&v>=0&&u<w&&v<h&&E[v*w+u]>m)m=E[v*w+u];}F[y*w+x]=m;}memcpy(b->D,F,w*h*4);}
 // fundo -> cor, apagado atras das figuras
 for(int y=0;y<b->h;y++){float v0=cl((y-.5f)/2/(h-1))*(h-1);int j=v0;if(j>h-2)j=h-2;float fv=v0-j;for(int x=0;x<b->w;x++){float u0=cl((x-.5f)/2/(w-1))*(w-1);int i=u0;if(i>w-2)i=w-2;float fu=u0-i;int k=j*w+i;float w4[4]={(1-fu)*(1-fv),fu*(1-fv),(1-fu)*fv,fu*fv};int id[4]={k,k+1,k+w,k+w+1};float cv=0;for(int n=0;n<4;n++)cv+=b->D[id[n]]<1e8?w4[n]:0;float a=1;(void)cv;float*o=b->c+(y*b->w+x)*3;for(int q=0;q<3;q++)o[q]=a*(b->bg[id[0]*3+q]*w4[0]+b->bg[id[1]*3+q]*w4[1]+b->bg[id[2]*3+q]*w4[2]+b->bg[id[3]*3+q]*w4[3]);}}
 #define DEP(X,Y) ({int u_=(int)((X)*.5f),v_=(int)((Y)*.5f);(u_<0||v_<0||u_>=w||v_>=h)?-1.f:b->D[v_*w+u_];})
 #define DBZ(X,Y) ({int u_=(int)((X)*.5f),v_=(int)((Y)*.5f);(u_<0||v_<0||u_>=w||v_>=h)?-1.f:b->bz[v_*w+u_];})
 // estrelas e lua
 float es=b->s;for(int i=0;i<NS;i++){float X,Y,d=1000;float px=c.ex+sr[i][0]*d,py=sr[i][1]*d,pz=c.ez+sr[i][2]*d;float z=prj(&c,b->s,px,sg*py,pz,&X,&Y);if(z<0||DBZ(X,Y)<1e8||DEP(X,Y)<1e8)continue;float tw=.6f+.4f*sinf(sr[i][4]+TAU*sr[i][5]*t/T);float m=sr[i][3]*tw*(1.0f-.72f*tdark+.5f*thope)*es*es*3.4f;float ext=cl(sr[i][1]*9);m*=ext;
   for(int k=0;k<8;k+=1){float X2,Y2;if(prj(&cs[k],b->s,cs[k].ex+sr[i][0]*d,sg*py,cs[k].ez+sr[i][2]*d,&X2,&Y2)<0)continue;float r=(.55f+sr[i][3]*.25f)*es;splat(b,X2,Y2,r,m*.125f*(.85f+.3f*sinf(i)),m*.125f*.95f,m*.125f*1.15f);}}
 {float X,Y,z=prj(&c,b->s,c.ex+MD[0]*1000,sg*MD[1]*1000,c.ez+MD[2]*1000,&X,&Y);if(z>0){float R=46*es;for(int y=Y-R-2;y<=Y+R+2;y++)for(int x=X-R-2;x<=X+R+2;x++){if(x<0||y<0||x>=b->w||y>=b->h)continue;if(DBZ(x,y)<1e8||DEP(x,y)<1e8)continue;float u=(x-X)/R,v=(y-Y)/R,d=sqrtf(u*u+v*v);float a=cl((1-d)*R);if(a<=0)continue;float n=.55f+.55f*vn(u*2.3f+4,v*2.3f+9)+.25f*vn(u*7,v*7);n*=(1-.35f*d*d)*(1.35f-.75f*tdark);float*o=b->c+(y*b->w+x)*3;o[0]+=a*n*.92f;o[1]+=a*n*.97f;o[2]+=a*n*1.05f;}}}
 // poeira das montanhas
 for(int i=0;i<NT;i++){if(fl&&(i&1))continue;float X,Y,z=prj(&c,b->s,tp[i][0],sg*tp[i][1],tp[i][2],&X,&Y);if(z<0)continue;float D=DBZ(X,Y);if(D<0||z>D*1.012f+.15f||DEP(X,Y)<1e8)continue;float fg=expf(-z*.014f),m=(tp[i][3]*(1-.45f*tdark)*(1-.35f*tL)*.20f+.010f)*fg*es*es*1.9f*(fl?2:1),wr=tp[i][4]*tL*fg*es*es*.7f*(fl?2:1);float X2,Y2;prj(&cs[i&7],b->s,tp[i][0],sg*tp[i][1],tp[i][2],&X2,&Y2);splat(b,X2,Y2,.6f,m*.6f+wr*1.1f,m*.8f+wr*.68f,m*1.15f+wr*.25f);}
 // figuras
 fig:;
static int bri[200000];int nbri=0;if(PH!=2)memset(FB,0,(size_t)b->w*b->h*16);
 float zf=sqrtf(powf(c.ex-key(3,t),2)+c.ez*c.ez);float fz=1+1.1f*expf(-powf((t-9.8f)/.35f,2)),sw=(t-12.35f)*1.55f;
 for(int i=0;i<N;i++){float*o=wp[i];if(o[6]<=0||(PH==1&&!o[7])||(PH==2&&o[7]))continue;float X,Y,z=prj(&c,b->s,o[0],sg*o[1],o[2],&X,&Y);if(z<0)continue;float D=DEP(X,Y);if(D<0||z>D+.009f+.003f*z)continue;int id=p[i].id,m=p[i].m;float*r=q4[i];
  float vx=c.ex-o[0],vy=sg*c.ey-o[1],vz=c.ez-o[2],l=1/sqrtf(vx*vx+vy*vy+vz*vz);vx*=l;vy*=l;vz*=l;float nv=o[3]*vx+o[4]*vy+o[5]*vz;int fio=(id>=2&&m==9)||(id<2&&(m==0||m==1||m==13||m==12));if(o[7]&&nv<=(fio?-.55f:.02f))continue;if(fio){nv=.5f+.5f*nv;}if(!o[7])nv=.55f;float ao=fmaxf(p[i].ao,p[i].id<2?.16f:.42f),fr=powf(1-cl(nv),3);
  float f=FL*b->s/(o[7]?z:fmaxf(z,3.6f)),A=(id<2&&p[i].m==0?AW:ar[id])*f*f;float ml=o[3]*MD[0]+o[4]*MD[1]+o[5]*MD[2];float dm=(fio?cl(ml*.62f+.38f):cl(ml*.92f+.08f))*(1.10f-.38f*tdark);float up=.5f+.5f*o[4];float R,G,B;float g=id<2?.93f+.14f*r[1]:.86f+.28f*r[1];
  if(id<2){float al=m==0?.86f:m==1?.62f:m==12?.55f:m==10?.016f:m==13?.018f:m==2?.16f:.012f;float lx=.55f-o[0],ly=1.35f-o[1],lz=0-o[2],d2=lx*lx+ly*ly+lz*lz,il=1/sqrtf(d2);float dw=cl((o[3]*lx+o[4]*ly+o[5]*lz)*il*.72f+.28f)*tL*1.9f*(1-.75f*ss(13.6f,15.0f,t))*fz/(.35f+d2);
   // luz de preenchimento fria acompanha a camera
   float fi=cl(o[3]*(vx*.7f+c.s*.6f)+o[4]*.5f+o[5]*(vz*.7f-c.c*.6f))*.20f;
   float a2=mx(ao*ao,ao,.55f);float fw=fio?fi*1.05f:fi;R=al*(dm*.92f+fw*.50f+up*.035f+.006f)*a2;G=al*(dm*1.0f+fw*.60f+up*.055f+.010f)*a2;B=al*(dm*1.14f+fw*.80f+up*.110f+.020f)*a2;
   R+=al*dw*1.30f*ao;G+=al*dw*.84f*ao;B+=al*dw*.42f*ao;float rm=(fio?.16f*powf(1-cl(o[3]*vx+o[4]*vy+o[5]*vz),2.5f)*ao:fr*.4f*ao)*(.4f+dm);R+=rm*.55f;G+=rm*.78f;B+=rm*1.2f;
   if(m==10){R*=1.15f;G*=.80f;B*=.35f;}if(m==12){G*=.80f;B*=.80f;}if(m==1){G*=.95f;B*=.90f;}if(m==3||m==10){float hx=vx+MD[0]+0*c.s,hy=vy+.9f,hz=vz+MD[2],hl=1/sqrtf(hx*hx+hy*hy+hz*hz);float sp=powf(cl((o[3]*hx+o[4]*hy+o[5]*hz)*hl),420);{float ax=vx+c.s*.55f,ay=vy+.75f,az=vz-c.c*.55f,a1=1/sqrtf(ax*ax+ay*ay+az*az);sp+=powf(cl((o[3]*ax+o[4]*ay+o[5]*az)*a1),380)*1.0f;}if(m==3)R=G=B=.010f;R+=sp*2.5f;G+=sp*2.5f;B+=sp*2.6f;g=1;}
  }else{static const float mc[9][3]={{.02f,.012f,.008f},{1.30f,.98f,.60f},{.62f,.20f,.055f},{1.55f,.86f,.20f},{1.15f,.66f,.38f},{.62f,.33f,.13f},{.34f,.16f,.065f},{.5f,.3f,.1f},{.45f,.19f,.07f}};const float*q=mc[m-3];
   int cab=(m==9);float ks=o[3]*-.50f+o[4]*.66f+o[5]*-.56f;float k1=cab?cl(ks*.6f+.4f):cl(ks*.85f+.15f);float k2=cl(o[3]*(vx*.5f+c.s*.75f)*.8f+o[4]*.2f+o[5]*(vz*.5f-c.c*.75f)*.8f);float e=(k1*.60f+k2*.26f+.05f+.05f*up)*(.35f*ao+.65f*ao*ao);e*=fz;
   R=q[0]*e;G=q[1]*e*.97f;B=q[2]*e*.92f;float rm=powf(1-cl(o[3]*vx+o[4]*vy+o[5]*vz),3.2f)*ao*.42f*fz;R+=rm*1.0f;G+=rm*.66f;B+=rm*.30f;float cd=cl(ml)*.05f*ao;R+=cd*.6f;G+=cd*.8f;B+=cd*1.1f;
   if(m==8){float d=(o[1]-sw)/.16f,e2=expf(-d*d)*2.6f+.5f*ss(12.f,13.5f,t);R+=e2*1.1f;G+=e2*.85f;B+=e2*.45f;}
   if(!o[7]){R=.48f*fz;G=.29f*fz;B=.11f*fz;}}
  float tw=0;if(r[2]>.990f){tw=powf(.5f+.5f*sinf(TAU*(r[0]+(3+(int)(r[3]*9))*t/T)),6);}
  float coc=fabsf(z-zf)/z*2.2f*b->s,s=(id==2?1.05f:m==9?.55f:id==3?1.25f:.75f)*sqrtf(A)+coc;if(s>5*b->s)s=5*b->s;
  if(o[7]){float dz=z-D;float w0=(.35f+.65f*cl(nv))*expf(-(dz>0?dz:0)/(m==0&&id<2?.0075f:.005f))*o[6];sw_(b->w,b->h,X,Y,s,R*g,G*g,B*g,w0);if(tw>.25f&&nbri<200000&&dz<.004f&&(id>=2||(i&7)==0))bri[nbri++]=i;}
  else{float k=A*nv*g*o[6]*(1+9*tw);splat(b,X,Y,s,R*k,G*k,B*k);}}
 #define BRILHOS for(int q=0;q<nbri;q++){int i=bri[q];float*o=wp[i],X,Y,z=prj(&c,b->s,o[0],sg*o[1],o[2],&X,&Y);if(z<0)continue;float*r=q4[i];float tw=powf(.5f+.5f*sinf(TAU*(r[0]+(3+(int)(r[3]*9))*t/T)),6);float f=1.6f*tw*b->s*b->s;if(p[i].id<2)splat(b,X,Y,.8f*b->s,f*.35f,f*.42f,f*.55f);else splat(b,X,Y,.9f*b->s,f*1.5f,f*.95f,f*.40f);}
 if(PH==0){junta(b->c,b->w*b->h);BRILHOS}

 if(PH==1)return;
 for(int i=0;i<NM;i++){float*m=mo[i];float an=m[1]+TAU*m[4]*t/T*(m[5]>.5f?1:-1)*1.f,r=m[0];float x=cosf(an)*r+.05f,z=sinf(an)*r,y=fmodf(m[2]+m[3]*t/T*3.2f,3.2f);float fa=ss(0,.3f,y)*(1-ss(2.5f,3.2f,y));float X,Y,d=prj(&c,b->s,x,sg*y,z,&X,&Y);if(d<.5f)continue;float D=DEP(X,Y);if(D<0||d>D)continue;float cc=fabsf(d-zf)/d*7.5f*b->s;float near=ss(.5f,1.1f,d);float tw=.6f+.4f*sinf(m[6]+TAU*(int)(m[7]*12+2)*t/T);float I=fa*near*tw*b->s*b->s;float wg=tL*expf(-powf((x-.6f),2)*.35f-z*z*.35f);float R=I*(0.7f*(1-.5f*tdark)+wg*13),G=I*(1.0f*(1-.5f*tdark)+wg*8),B=I*(1.6f*(1-.5f*tdark)+wg*3);if(cc>1.8f){float g=cc>9?9/cc*1.5f:1.5f;disc(b,X,Y,cc,R*g*2.2f,G*g*2.2f,B*g*2.2f);}else splat(b,X,Y,.8f*b->s+cc*.5f,R,G,B);}
}
static float C[H*W*3],BG[HH*HW*3],BZ[HH*HW],DD[HH*HW],C2[HH*HW*3],BG2[QH*QW*3],BZ2[QH*QW],D2[QH*QW],Q[QH*QW*3],Q2[QH*QW*3];static unsigned char O[H*W*3];
int main(int ac,char**v){if(getenv("CAMI"))CI=sscanf(getenv("CAMI"),"%f,%f,%f,%f,%f",CO,CO+1,CO+2,CO+3,CO+4)==5;FILE*f=fopen("m.bin","rb");fseek(f,0,2);N=ftell(f)/36;rewind(f);p=malloc(N*36);if(fread(p,36,N,f)!=N)return 1;fclose(f);f=fopen("m.txt","r");for(int i=0;i<4;i++){int n;if(fscanf(f,"%d %f",&n,&ar[i])!=2)return 1;}fclose(f);q4=malloc(N*16);for(int i=0;i<N;i++)for(int k=0;k<4;k++)q4[i][k]=rn();
 static Tx tx[99];int nt=0;f=fopen("txt.bin","rb");while(fread(&tx[nt],4,7,f)==7){int z=tx[nt].w*tx[nt].h;tx[nt].m=malloc(z);tx[nt].s=malloc(z);if(!fread(tx[nt].m,1,z,f)||!fread(tx[nt].s,1,z,f))return 1;nt++;}
 for(int i=0;i<NR;i++)for(int j=0;j<NP;j++){float r=11.5f+66*powf(i/(NR-1.f),1.35f),a=j*TAU/NP;vt[i][j][0]=r*cosf(a);vt[i][j][2]=r*sinf(a);vt[i][j][1]=ter(vt[i][j][0],vt[i][j][2]);}
 #define SH(x,y,z,o) {float e=.13f,hx=ter(x+e,z)-ter(x-e,z),hz=ter(x,z+e)-ter(x,z-e),l=1/sqrtf(hx*hx+hz*hz+4*e*e),nx=-hx*l,ny=2*e*l,nz=-hz*l;float m=cl(nx*MD[0]+ny*MD[1]+nz*MD[2]);float sn=ss(.42f,.72f,ny+.02f*(y-7))*ss(3.5f,8,y+3*vn(x*.3f,z*.3f));float al=.13f+.62f*sn;float rr=sqrtf(x*x+y*y+z*z);float wm=cl(-(nx*x+ny*(y-1.4f)+nz*z)/rr*.9f+.1f);(o)[0]=m*al;(o)[1]=ny*(.4f+sn);(o)[2]=wm*(al*.8f+.10f)*expf(-(rr-12)/16);(o)[3]=y;}
 for(int i=0;i<NR;i++)for(int j=0;j<NP;j++)SH(vt[i][j][0],vt[i][j][1],vt[i][j][2],vs[i][j]);
 for(int i=0;i<NT;i++){float a=rn()*TAU,r=12+62*powf(rn(),1.2f),x=r*cosf(a),z=r*sinf(a),y=ter(x,z),o[4];if(y<0){i--;continue;}SH(x,y,z,o);float g=.3f+1.6f*powf(rn(),3);tp[i][0]=x;tp[i][1]=y+.02f;tp[i][2]=z;tp[i][3]=(o[0]*1.5f+.03f)*g;tp[i][4]=o[2]*g;}
 for(int i=0;i<NS;i++){float y,a,x,z;int mw=i>3200;do{y=rn();a=rn()*TAU;float s=sqrtf(1-y*y);x=s*cosf(a);z=s*sinf(a);if(!mw)break;float d=x*.35f+y*.62f-z*.70f;float w=expf(-d*d*34)*(.35f+vn(x*5+9,z*5+y*4));if(rn()<w)break;}while(1);sr[i][0]=x;sr[i][1]=y;sr[i][2]=z;sr[i][3]=mw?.10f+.30f*powf(rn(),4):.16f+1.9f*powf(rn(),9);sr[i][4]=rn()*TAU;sr[i][5]=2+(int)(rn()*18);}
 for(int i=0;i<NM;i++){mo[i][0]=.5f+7.5f*powf(rn(),.8f);mo[i][1]=rn()*TAU;mo[i][2]=rn()*3.2f;mo[i][3]=rn()<.6f?1:2;mo[i][4]=0;mo[i][5]=rn();mo[i][6]=rn()*TAU;mo[i][7]=rn();}
 static Bf A={W,H,1,C,BG,BZ,DD},R={HW,HH,.5f,C2,BG2,BZ2,D2};
 for(int ai=1;ai<ac;ai++){int f0,f1;if(sscanf(v[ai],"%d-%d",&f0,&f1)<2)f1=f0+1;for(int fr=f0;fr<f1;fr++){float t=fr/30.f;tdark=ss(2.4f,4.6f,t)*(1-ss(6.7f,8.8f,t));tL=ss(8.6f,10.2f,t)*(1-ss(14.9f,16.6f,t));thope=ss(6.7f,8.2f,t)*(1-ss(15.f,16.8f,t));
  PH=0;render(&R,t,1);PH=1;render(&A,t,0);Cam c=cam(t);
  // agua
  float rt=t-9.6f;for(int y=(int)CY+1;y<H;y++){float D=c.ey*FL/(y+.5f-CY);for(int x=0;x<W;x++){int k=(y>>1)*HW+(x>>1);if(BZ[k]<D-.02f)continue;const float fig=0;
    float a=(x+.5f-W*.5f)*D/FL;float wx=c.ex-c.c*D+a*c.s,wz=c.ez-c.s*D-a*c.c;float ph=TAU*t/T;float fd=1/(1+D*.10f);
    float gx=.0f,gz=.0f;
    #define WV(kx,kz,n,am) {float q=(kx)*wx+(kz)*wz+ph*(n);float co=cosf(q+.7f*sinf(q*.37f+(n)));gx+=(kx)*(am)*co;gz+=(kz)*(am)*co;}
    WV(2.1f,1.3f,9,.0022f)WV(-1.7f,2.9f,-11,.0019f)WV(4.9f,-3.1f,17,.0010f)WV(-6.3f,-5.7f,21,.0007f)WV(11.3f,4.7f,-29,.00036f)WV(-8.1f,13.9f,33,.0003f)WV(19.7f,-17.1f,41,.00016f)
    float ring=0;for(int q=0;q<2;q++){float cx=q?.68f:-.62f,dx=wx-cx,dz=wz,r=sqrtf(dx*dx+dz*dz)+1e-3f,am=0;if(q){if(rt>0&&rt<5){float w=(r-rt*1.7f)/.34f;am=expf(-w*w)*.16f*expf(-rt*.55f)*cosf((r-rt*1.7f)*21);ring+=expf(-w*w)*expf(-rt*.7f);}am+=tL*.012f*sinf(r*26-ph*34)*expf(-r*1.3f);}else am=.012f*sinf(r*28-ph*30)*expf(-r*1.7f);gx+=am*dx/r;gz+=am*dz/r;}
    float gr=gx*c.s-gz*c.c,gf=-(gx*c.c+gz*c.s);float sx=x+gr*FL*.40f,sy=y+gf*FL*.7f*(c.ey/D+.12f)*2.2f;sx=sx*.5f;sy=sy*.5f;if(sx<0)sx=0;if(sx>HW-2)sx=HW-2;if(sy<CY*.5f+1)sy=CY*.5f+1;if(sy>HH-2)sy=HH-2;int i=sx,j=sy;float u=sx-i,w=sy-j;float*q=C2+(j*HW+i)*3;
    float cs=c.ey/sqrtf(c.ey*c.ey+D*D);float F=.10f+.80f*powf(1-cs,2.2f);F=F<.34f?.34f:F;float*o=C+(y*W+x)*3;
    // brilho da lua
    float hx=c.ex-wx,hy=c.ey,hz=c.ez-wz,hl=1/sqrtf(hx*hx+hy*hy+hz*hz);hx=hx*hl+MD[0];hy=hy*hl+MD[1];hz=hz*hl+MD[2];hl=1/sqrtf(hx*hx+hy*hy+hz*hz);float nl=1/sqrtf(1+36*(gx*gx+gz*gz));float sp=powf(cl((-6*gx*hx+hy-6*gz*hz)*hl*nl),420)*(1.1f-.6f*tdark);if(sp>.002f){float n1=vn(wx*17+3*sinf(ph*3+wz*5),wz*11+4*sinf(ph*2+wx*3)),n2=vn(wx*41+5*sinf(ph*4),wz*27);sp*=ss(.56f,.80f,.6f*n1+.4f*n2)*2.4f;}
    float d2=(wx-.65f)*(wx-.65f)+wz*wz;float wl=tL*(.03f+.40f*cl(.5f+gf*9+gr*6))*.42f/(.6f+d2*1.1f)+ring*.10f;
    float sh=1-.45f*expf(-((wx+.62f)*(wx+.62f)*6+wz*wz*22));
    float al=fig?.5f:1;for(int k2=0;k2<3;k2++){float r=(q[k2]*(1-u)+q[k2+3]*u)*(1-w)+(q[k2+HW*3]*(1-u)+q[k2+3+HW*3]*u)*w;static const float wa[3]={1.1f,.64f,.24f},ba[3]={.003f,.007f,.016f},ma[3]={.8f,.95f,1.15f};o[k2]=o[k2]*(1-al)+al*((r*F*(.92f+.06f*k2)+ba[k2])*sh+sp*ma[k2]*.5f+wl*wa[k2]);}}}
  junta(C,W*H);PH=2;render(&A,t,0);
  // brilho
  memset(Q,0,sizeof Q);for(int y=0;y<H;y++)for(int x=0;x<W;x++){float*a=C+(y*W+x)*3,*q=Q+((y/4)*QW+x/4)*3;for(int k=0;k<3;k++)q[k]+=(a[k]>3?3:a[k])*.0625f;}
  static float Qn[QH*QW*3];memset(Qn,0,sizeof Qn);for(int it=0;it<5;it++){int R=it<3?4:16;for(int y=0;y<QH;y++)for(int k=0;k<3;k++){float s=0;for(int x=-R;x<QW;x++){if(x+R<QW)s+=Q[(y*QW+x+R)*3+k];if(x-R-1>=0)s-=Q[(y*QW+x-R-1)*3+k];if(x>=0)Q2[(y*QW+x)*3+k]=s/(2*R+1);}}
   for(int k=0;k<3;k++){static float cs[QW];memset(cs,0,sizeof cs);for(int y=-R;y<QH;y++){for(int x=0;x<QW;x++){if(y+R<QH)cs[x]+=Q2[((y+R)*QW+x)*3+k];if(y-R-1>=0)cs[x]-=Q2[((y-R-1)*QW+x)*3+k];if(y>=0)Q[(y*QW+x)*3+k]=cs[x]/(2*R+1);}}}
   if(it==2)for(int i=0;i<QH*QW*3;i++)Qn[i]=Q[i]*.22f;}
  float SX=0,SY=0,sz=prj(&c,1,.66f,1.35f,0,&SX,&SY);float bm=ss(8.0f,9.0f,t)*(1-ss(10.2f,12.5f,t))*.9f+.16f*tL;for(int y=0;y<QH;y++)for(int x=0;x<QW;x++){int i=(y*QW+x)*3;float X=x*4+2,Y=y*4+2;float g=0,be=0;if(sz>.6f){float s=FL/sz;float dx=(X-SX)/s,dy=(Y-SY)/s;g=tL*.085f*expf(-dx*dx*1.6f-dy*dy*.9f)*(1+1.2f*expf(-powf((t-9.8f)/.4f,2)))*ss(.6f,2.f,sz);float wd=.22f+.10f*cl(-dy*.3f);be=bm*.13f*expf(-dx*dx/(wd*wd))*(dy<0?1:expf(-dy*1.1f))*(.88f+.12f*sinf(dx*24+sinf(dy*.8f)*2));}
    g+=be;Q[i]=Qn[i]+Q[i]*.16f+g*1.05f;Q[i+1]=Qn[i+1]+Q[i+1]*.16f+g*.62f;Q[i+2]=Qn[i+2]+Q[i+2]*.16f+g*.24f;}
  for(int y=0;y<H;y++){float v0=(y-1.5f)/4;int j=v0<0?0:v0;if(j>QH-2)j=QH-2;float fv=cl(v0-j);for(int x=0;x<W;x++){float u=(x-1.5f)/4;int i=u<0?0:u;if(i>QW-2)i=QW-2;float fu=cl(u-i);float*a=Q+(j*QW+i)*3;unsigned h=(x*1973+y*9277+fr*26699)*1664525u;h^=h>>15;float dz=((h&255)/255.f-.5f)*2.2f;float X=(x-540)/540.f,Y=(y-960)/960.f,vg=1-.30f*(X*X*.6f+Y*Y*.6f);
   for(int k=0;k<3;k++){float q=(a[k]*(1-fu)+a[k+3]*fu)*(1-fv)+(a[k+QW*3]*(1-fu)+a[k+3+QW*3]*fu)*fv;float s=(C[(y*W+x)*3+k]*1.12f+q)*vg*1.0f;s=s*(2.51f*s+.03f)/(s*(2.43f*s+.59f)+.14f);s=powf(cl(s),.4545f*1.10f)*255+dz;O[(y*W+x)*3+k]=s<0?0:s>255?255:s;}}}
  for(int pass=0;pass<2;pass++)for(int n=0;n<nt;n++){Tx*q=tx+n;float A=ss(q->a,q->a+.2f,t)*(1-ss(q->o-.22f,q->o,t));if(A<=0)continue;int dy=q->y+(int)roundf(16*powf(1-cl((t-q->a)/.3f),2));float cr=255,cg=q->g?210:252,cb=q->g?120:246;
   for(int y=0;y<q->h;y++)for(int x=0;x<q->w;x++){int X=q->x+x,Y=dy+y;if(X<0||X>=W||Y<0||Y>=H)continue;unsigned char*o=O+(Y*W+X)*3;if(!pass){float s=1-q->s[y*q->w+x]/255.f*A*.62f;o[0]*=s;o[1]*=s;o[2]*=s;}else{float s=q->m[y*q->w+x]/255.f*A;if(s>0){o[0]+=(cr-o[0])*s;o[1]+=(cg-o[1])*s;o[2]+=(cb-o[2])*s;}}}}
  fwrite(O,1,sizeof O,stdout);}}}
