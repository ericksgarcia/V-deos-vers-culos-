#define main main_antigo
#include "partes.c"
#undef main
static V ad3(V a,V b){return v3(a.x+b.x,a.y+b.y,a.z+b.z);} static V mu(V a,float k){return v3(a.x*k,a.y*k,a.z*k);} static V nr(V a){return mu(a,1/(ln(a)+1e-9f));} static V cr(V a,V b){return v3(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);} static float g1(){return (rn()+rn()+rn()-1.5f)*1.6f;}
// ---- referencial da cabeca: u ao longo do rosto, v para o dorso, w lateral
#define HA .80f
#define HX .520f
#define HY .985f
static V hl(V p){float c=cosf(HA),s=sinf(HA),x=p.x-HX,y=p.y-HY;return v3(x*c-y*s,x*s+y*c,p.z);} static V hw(V q){float c=cosf(HA),s=sinf(HA);return v3(HX+q.x*c+q.y*s,HY-q.x*s+q.y*c,q.z);} static V hd(V q){float c=cosf(HA),s=sinf(HA);return v3(q.x*c+q.y*s,-q.x*s+q.y*c,q.z);}
static float lin(const float*X,const float*Y,int n,float x){if(x<=X[0])return Y[0];for(int i=0;i<n-1;i++)if(x<X[i+1]){float t=(x-X[i])/(X[i+1]-X[i]);float d0=i?(Y[i+1]-Y[i-1])/(X[i+1]-X[i-1]):(Y[1]-Y[0])/(X[1]-X[0]),d1=i<n-2?(Y[i+2]-Y[i])/(X[i+2]-X[i]):(Y[i+1]-Y[i])/(X[i+1]-X[i]),h=X[i+1]-X[i],t2=t*t,t3=t2*t;return (2*t3-3*t2+1)*Y[i]+(t3-2*t2+t)*h*d0+(3*t2-2*t3)*Y[i+1]+(t3-t2)*h*d1;}return Y[n-1];}
static float corpo(V p){V a=v3(p.x,p.y,fabsf(p.z));float d=el(p,v3(.19f,.600f,0),v3(.235f,.205f,.160f));d=smin(d,el(p,v3(-.05f,.606f,0),v3(.30f,.212f,.182f)),.10f);d=smin(d,el(p,v3(-.27f,.625f,0),v3(.195f,.185f,.158f)),.10f);
 d=smin(d,el(a,v3(.215f,.505f,.098f),v3(.105f,.165f,.066f)),.07f);d=smin(d,el(a,v3(-.285f,.495f,.100f),v3(.120f,.170f,.074f)),.07f);d=smin(d,cap(p,v3(.27f,.665f,0),v3(.475f,.900f,0),.150f,.092f),.09f);
 d=smin(d,cap(a,v3(.250f,.44f,.105f),v3(.262f,.31f,.108f),.056f,.033f),.05f);d=smin(d,cap(a,v3(-.290f,.44f,.110f),v3(-.330f,.325f,.112f),.070f,.036f),.05f);return d;}
static float pern(V p,int fr,float z){V b,c,e,a;if(fr){a=v3(.255f,.40f,z);b=v3(.270f,.235f,z);c=v3(.262f,.090f,z);e=v3(.288f,.038f,z);}else{a=v3(-.300f,.40f,z);b=v3(-.352f,.265f,z);c=v3(-.330f,.090f,z);e=v3(-.304f,.038f,z);}
 float d=cap(p,a,b,.044f,.0225f);d=smin(d,el(p,v3(b.x+(fr?.004f:-.010f),b.y,z),v3(.0240f,.032f,.0235f)),.02f);d=smin(d,cap(p,b,c,.0190f,.0160f),.02f);d=smin(d,cap(p,v3(b.x-.012f,b.y-.03f,z),v3(c.x-.012f,c.y+.03f,z),.011f,.010f),.012f);d=smin(d,el(p,v3(c.x-.003f,c.y,z),v3(.0215f,.022f,.0210f)),.014f);d=smin(d,cap(p,c,e,.0175f,.0215f),.014f);return d;}
static float casco(V p,int fr,float z){float x0=fr?.292f:-.300f,d=9;for(int i=-1;i<2;i+=2){V q=v3(p.x-x0,p.y,p.z-z-i*.0135f);float t=cl(q.y/.048f);float R=mix(.0185f,.0140f,t);V r=v3(q.x+(.014f*t)-.006f,0,q.z);r.x=r.x>0?r.x/(1.75f-.45f*t):r.x/1.25f;float h=ln(r)-R;h=smax(h,q.y-.046f,.008f);h=smax(h,.001f-q.y,.003f);h=smax(h,-(q.z*i)-.0115f,.003f);h+=.00025f*sinf(q.y*900);d=mn(d,h);}M=2;return d*.8f;}
static float l1(V p){M=1;return pern(p,1,.108f);}static float l2(V p){M=1;return pern(p,1,-.108f);}static float l3(V p){M=1;return pern(p,0,.112f);}static float l4(V p){M=1;return pern(p,0,-.112f);}
static float c1(V p){return casco(p,1,.108f);}static float c2(V p){return casco(p,1,-.108f);}static float c3(V p){return casco(p,0,.112f);}static float c4(V p){return casco(p,0,-.112f);}
#define EU .088f
#define EVV -.0265f
#define EW .0530f
static float cabe(V p){static const float U[]={-.03f,.02f,.075f,.125f,.175f,.222f,.255f},C[]={-.060f,-.056f,-.054f,-.055f,-.054f,-.052f,-.052f},HH_[]={.055f,.070f,.074f,.064f,.053f,.047f,.041f},HW_[]={.052f,.066f,.069f,.057f,.045f,.0425f,.038f};
 V q=hl(p);float a=fabsf(q.z);float c=lin(U,C,7,q.x),hh=lin(U,HH_,7,q.x),hx=lin(U,HW_,7,q.x);float y=(q.y-c)/hh,z=a/hx;float e=2.25f;float l=powf(powf(fabsf(y)+1e-4f,e)+powf(z+1e-4f,e),1/e);float d=(l-1)*mn(hh,hx)*.93f;d=smax(d,q.x-.262f,.052f);d=smax(d,-.035f-q.x,.05f);V s=v3(q.x,q.y,a);
 d=smin(d,el(s,v3(EU-.010f,EVV+.013f,.044f),v3(.034f,.015f,.021f)),.022f);d=smin(d,el(s,v3(.075f,-.090f,.040f),v3(.050f,.036f,.024f)),.03f);d=smin(d,cap(s,v3(.09f,-.108f,.018f),v3(.215f,-.092f,.010f),.024f,.0195f),.026f);
 d=smax(d,-el(s,v3(EU+.030f,EVV-.014f,EW+.016f),v3(.024f,.010f,.012f)),.016f);
 d=smin(d,el(s,v3(.248f,-.044f,.0165f),v3(.017f,.0165f,.0165f)),.012f);
 {float U0=s.x-.2615f,V0=s.y+.0410f,Wz=s.z-.0195f;float ca=.80f,sa=.60f;float X=Wz*ca+V0*sa,Y=-Wz*sa+V0*ca;float n=el(v3(U0,X,Y),v3(0,0,0),v3(.012f,.0092f,.0036f));d=smax(d,-n,.004f);}
 d=smax(d,-el(s,v3(.272f,-.064f,0),v3(.012f,.018f,.0014f)),.003f);{float ml=-.0790f+.085f*(.262f-q.x)*0+.012f*ss(.215f,.165f,q.x);float m=mxx(fabsf(q.y-ml)-.0011f,mxx(.172f-q.x,-d-.0045f));d=smax(d,-m,.0035f);}
 M=(q.x>.243f-.10f*a&&q.y>-.074f&&q.y<-.030f)?12:1;return d*.9f;}
static float orlh(V p,int s){V q=hl(p);q.z*=s;V o=v3(.006f,-.030f,.054f);V ax=nr(v3(-.30f,-.16f,.94f)),nf=nr(cr(v3(0,1,0),ax));if(nf.x<0)nf=mu(nf,-1);nf=nr(ad3(nf,v3(0,-.25f,0)));V up=cr(ax,nf);V r=sb(q,o);float t=dt(r,ax),b=dt(r,up),n=dt(r,nf);float L=.128f,k=cl(t/L);float w=.0335f*powf(sinf(3.1416f*powf(mix(.10f,1,k),.80f)),.8f)+.0025f;if(t>L)w=.0025f;b+=.020f*k*k;n-=.020f*(b*b)/(.033f*.033f)*(1-.4f*k)-.010f*k;float d=smax(fabsf(n)-.0030f,(fabsf(b)-w)*.7f,.004f);d=smax(d,mxx(-t-.012f,t-L),.006f);d=smin(d,cap(r,mu(ax,-.012f),mu(ax,.030f),.019f,.010f),.014f);d=smax(d,-(cap(r,ad3(mu(ax,.012f),mu(nf,.016f)),ad3(mu(ax,.045f),mu(nf,.012f)),.012f,.008f)),.006f);M=(n>.0008f&&t>.006f&&fabsf(b)<w*.80f)?12:1;return d*.62f;}
static float o1(V p){return orlh(p,1);}static float o2(V p){return orlh(p,-1);}
static V EX,EY,EZ;static void eixo(){EZ=nr(v3(.34f,.34f,1));V h=nr(v3(cosf(.42f),-sinf(-.42f),0));EX=nr(sb(h,mu(EZ,dt(h,EZ))));EY=cr(EZ,EX);if(EY.y<0)EY=mu(EY,-1);}
static float abre(float X,float yy){float op=fabsf(X)/.0196f,k=cl(1-op*op);float hi=yy>0?.0150f*powf(k,.55f):.0098f*powf(k,.6f);return mxx((fabsf(yy)-hi)*.85f,(op-1)*.0196f);}
static float olho(V p){V q=hl(p);q.z=fabsf(q.z);V c=v3(EU,EVV,EW),n=sb(q,c);float e=ln(n)-.0222f;float al=dt(n,EZ),X=dt(n,EX),Y=dt(n,EY);int m=3;float rr=sqrtf(X*X+Y*Y);if(rr>.0092f&&rr<.0150f&&al>0)m=10;
 float l=ln(n)-.0252f;float o=al<0?.01f:abre(X,Y);l=smax(l,-o,.0026f);float d=e;if(l<d){d=l;m=(o<.0040f)?13:1;}M=m;return d*.85f;}
typedef struct{V p,n;}Sp;
static float (*SD)(V);
static V gnr(V p){float s=.0012f;return nr(v3(SD(v3(p.x+s,p.y,p.z))-SD(v3(p.x-s,p.y,p.z)),SD(v3(p.x,p.y+s,p.z))-SD(v3(p.x,p.y-s,p.z)),SD(v3(p.x,p.y,p.z+s))-SD(v3(p.x,p.y,p.z-s))));}
static int samp(float(*f)(V),V a,V b,float ap,Sp*o,int*mt){SD=f;float e=.005f,Vl=(b.x-a.x)*(b.y-a.y)*(b.z-a.z);long N=Vl/(2*e*ap);int c=0;for(long i=0;i<N;i++){V p=v3(mix(a.x,b.x,rn()),mix(a.y,b.y,rn()),mix(a.z,b.z,rn()));float d=f(p);if(fabsf(d)>e)continue;V n=gnr(p);for(int k=0;k<4;k++){d=f(p);p=sb(p,mu(n,d));}if(fabsf(f(p))>.001f)continue;f(p);if(mt)mt[c]=M;o[c].p=p;o[c++].n=gnr(p);}return c;}
static float*OUT;static long OC=0;static char PN[40][40];static long PS[41];static int PC=0;
static void beg(const char*s){strcpy(PN[PC],s);PS[PC++]=OC;}
static void em(V p,V n,float ao,int m,int id){float*r=OUT+9*OC++;r[0]=p.x;r[1]=p.y;r[2]=p.z;r[3]=n.x;r[4]=n.y;r[5]=n.z;r[6]=ao;r[7]=m;r[8]=id;}
static float skin(V p){float d=corpo(p);if(p.x>.38f)d=mn(d,cabe(p));return d;}
static float aoS(V p,V n,float(*f)(V)){float ao=0,s=0;for(int k=1;k<=5;k++){float g=.004f+.006f*k*k,w=1.f/k;ao+=w*cl(f(ad3(p,mu(n,g)))/g*1.1f);s+=w;}return ao/s;}
// ---- mecha de la: eixo em cacho + fios agrupados
static void mecha(V b,V n,float L,float R,float cr_,int nf,int np,float droop,int fid){V dn=v3(0,-1,0);V rd=v3(g1(),g1(),g1());V dir=nr(ad3(ad3(n,mu(dn,droop)),mu(rd,.30f)));V t1=nr(cr(fabsf(dir.y)<.9f?v3(0,1,0):v3(1,0,0),dir)),t2=cr(dir,t1);float ph=rn()*6.283f,tu=(rn()<.5f?-1:1)*(1.0f+.7f*rn())*6.283f,cR=cr_*(.7f+.6f*rn()),br=.90f+.16f*rn();
 for(int i=0;i<nf;i++){float a=rn()*6.283f,q=sqrtf(rn());float stray=rn()<.05f?1.9f:1;float ox=q*cosf(a),oy=q*sinf(a);float l=L*(.80f+.30f*rn())*(stray>1?1.12f:1),pc=rn()*6.283f,fb=br*(.93f+.12f*rn());float cf=9+4*rn();
  for(int j=0;j<np;j++){float t=(j+rn())/np;float w=R*(1.05f-.50f*t*t)*(stray>1?(.8f+t):1);float hel=cR*ss(.10f,.75f,t),an=ph+tu*t;float zz=l*(t-.22f*t*t);
   V c=ad3(ad3(b,mu(dir,zz)),ad3(mu(t1,hel*cosf(an)-cR*0),mu(t2,hel*sinf(an))));c.y-=droop*.35f*l*t*t;float kx=.00085f*sinf(cf*6.283f*t+pc),ky=.00085f*cosf(cf*6.283f*t+pc);
   V rad=ad3(mu(t1,ox),mu(t2,oy));V p=ad3(c,ad3(mu(rad,w),ad3(mu(t1,kx),mu(t2,ky))));
   V cu=ad3(mu(t1,cosf(an)),mu(t2,sinf(an)));V N=nr(ad3(ad3(mu(n,.62f),mu(rad,.62f)),ad3(mu(cu,.42f*t),mu(dir,.35f*t))));float ao=(.20f+.80f*powf(t,.85f))*(.62f+.38f*q)*fb;if(ao>1)ao=1;em(p,N,ao,0,fid?1:(p.x>.36f&&p.y>.66f)?1:0);}}}
static int poisson(Sp*s,int n,float d,int*o){int m=0;static int H[400000];static int*nx=0;nx=realloc(nx,n*4);memset(H,-1,sizeof H);
 #define HI(i,j,k) (((unsigned)((i)*73856093)^(unsigned)((j)*19349663)^(unsigned)((k)*83492791))%400000)
 for(int q=0;q<n;q++){int i=floorf(s[q].p.x/d),j=floorf(s[q].p.y/d),k=floorf(s[q].p.z/d),ok=1;for(int a=-1;a<2&&ok;a++)for(int b=-1;b<2&&ok;b++)for(int c=-1;c<2&&ok;c++)for(int e=H[HI(i+a,j+b,k+c)];e>=0;e=nx[e])if(ln(sb(s[e].p,s[q].p))<d){ok=0;break;}if(ok){int h=HI(i,j,k);nx[q]=H[h];H[h]=q;o[m++]=q;}}return m;}
static void pelo(Sp*s,int*mt,int n,int id,float L,float dens,float(*ao)(V),int head){for(int i=0;i<n;i++){V p=s[i].p,N=s[i].n;int m=mt[i];float A=aoS(p,N,ao);float sk=m==12?1:.62f;if(m==12||m==13){em(p,N,A,m,id);if(m==13)continue;}else if(rn()<.55f)em(p,N,A*sk,1,id);if(rn()>dens)continue;V fl;float l=L;if(head){V q=hl(p);fl=hd(v3(-1,.15f,0));float k=ss(.255f,.20f,q.x);l=L*(.30f+.70f*k);if(m==12)l*=.30f;}else fl=v3(-.15f,-1,0);V T=nr(sb(fl,mu(N,dt(fl,N))));V r=v3(g1(),g1(),g1());V D=nr(ad3(ad3(T,mu(N,.42f)),mu(r,.22f)));float b=.86f+.14f*rn();int np=5;for(int j=0;j<np;j++){float t=(j+rn())/np;V c=ad3(p,mu(D,l*t));c=sb(c,mu(N,l*.22f*t*t));em(c,nr(ad3(N,mu(D,.22f))),A*b*(.70f+.30f*t),m==12?12:1,id);}}}
int main(){eixo();OUT=malloc(36L*9000000);static Sp s[3000000];static int mt[3000000],pk[400000];
 // 1. corpo: la
 beg("corpo_la");int n=samp(corpo,v3(-.60f,.22f,-.30f),v3(.66f,1.08f,.30f),1.1e-5f,s,0);int k=poisson(s,n,.0168f,pk);int used=0;for(int i=0;i<n;i++){V p=s[i].p;if(p.y<.31f||(p.x>.40f&&cabe(p)<.002f))continue;for(int r=0;r<3;r++){float h=.030f*rn()*ss(.31f,.44f,p.y);em(ad3(p,mu(s[i].n,h)),s[i].n,.20f+9*h,0,(p.x>.36f&&p.y>.66f)?1:0);}}for(int i=0;i<k;i++){V p=s[pk[i]].p,N=s[pk[i]].n;V q=hl(p);if(p.x>.40f&&cabe(p)<.004f)continue;if(p.y<.315f)continue;float lg=ss(.31f,.46f,p.y),nk=ss(.44f,.52f,p.x)*ss(.75f,.85f,p.y);float L=mix(.026f,.056f,lg)*(1-.30f*nk),R=mix(.0095f,.0135f,lg);float dr=.42f+.25f*cl(1-fabsf(N.y));(void)q;mecha(p,N,L,R,.0085f*mix(.6f,1,lg),54,20,dr,0);used++;}printf("mechas %d fios %d\n",used,used*46);
 // 2. rabo
 beg("rabo");for(int i=0;i<150;i++){float t=rn(),a=rn()*6.283f;V c=v3(-.455f-.055f*sinf(t*2.0f),.735f-.24f*t,0),N=nr(v3(-.35f+.9f*cosf(a)*.7f,.05f,sinf(a)));mecha(ad3(c,mu(N,.022f*(1-.4f*t))),N,.036f,.0115f,.007f,46,13,.65f,0);}
 // 3. pernas e cascos
 float(*lf[4])(V)={l1,l2,l3,l4},(*cf[4])(V)={c1,c2,c3,c4};const char*ln_[4]={"perna_frente_esq","perna_frente_dir","perna_tras_esq","perna_tras_dir"};for(int i=0;i<4;i++){beg(ln_[i]);float z=i&1?-1:1;V a=i<2?v3(.19f,.03f,.04f):v3(-.42f,.03f,.04f),b=i<2?v3(.36f,.42f,.18f):v3(-.24f,.42f,.19f);if(z<0){float t=a.z;a.z=-b.z;b.z=-t;}n=samp(lf[i],a,b,2.6e-6f,s,mt);int m=0;for(int q=0;q<n;q++)if(cf[i](s[q].p)>-.0005f&&s[q].p.y<.39f){s[m]=s[q];mt[m++]=1;}pelo(s,mt,m,0,.0085f,.75f,lf[i],0);
  a.y=-.002f;b.y=.06f;n=samp(cf[i],a,b,1.6e-6f,s,mt);for(int q=0;q<n;q++)if(lf[i](s[q].p)>-.001f||s[q].p.y<.044f)em(s[q].p,s[q].n,aoS(s[q].p,s[q].n,cf[i]),2,0);}
 // 4. cabeca
 beg("cabeca");n=samp(cabe,v3(.44f,.68f,-.11f),v3(.80f,1.08f,.11f),1.15e-6f,s,mt);{int m=0;for(int q=0;q<n;q++){float e=olho(s[q].p);V h=hl(s[q].p);if(e<-.0002f||h.x<-.030f)continue;s[m]=s[q];mt[m++]=mt[q];}SD=cabe;pelo(s,mt,m,1,.0078f,.80f,cabe,1);printf("cabeca %d\n",m);}
 float(*of[2])(V)={o1,o2};for(int i=0;i<2;i++){beg(i?"orelha_dir":"orelha_esq");V a=v3(.36f,.80f,.03f),b=v3(.62f,1.08f,.24f);if(i){a.z=-.24f;b.z=-.03f;}n=samp(of[i],a,b,1.15e-6f,s,mt);pelo(s,mt,n,1,.0085f,.70f,of[i],1);printf("orelha %d\n",n);}
 // 5. olhos e cilios
 beg("olhos_cilios");V ec=hw(v3(EU,EVV,EW));for(int sd2=-1;sd2<2;sd2+=2){V a=v3(ec.x-.035f,ec.y-.035f,sd2*EW-.032f),b=v3(ec.x+.035f,ec.y+.035f,sd2*EW+.032f);n=samp(olho,a,b,.45e-6f,s,mt);for(int q=0;q<n;q++){if(cabe(s[q].p)<-.0035f)continue;em(s[q].p,s[q].n,(mt[q]==1?.80f:1),mt[q],1);}
  for(int i=0;i<46;i++){float x=-.92f+1.84f*i/45+.02f*g1();float X=x*.0196f,Y=.0150f*powf(1-x*x,.55f)+.0006f;float z=sqrtf(mxx(.0252f*.0252f-X*X-Y*Y,1e-6f));V q=ad3(v3(EU,EVV,EW),ad3(mu(EX,X),ad3(mu(EY,Y),mu(EZ,z))));V d=nr(ad3(ad3(mu(EX,x*.55f),mu(EY,.42f)),ad3(mu(EZ,.85f),mu(EX,.10f*g1()))));float L=.0085f*(.75f+.35f*rn())*(1-.35f*x*x);for(int j=0;j<26;j++){float t=(j+.5f)/26;V r=ad3(ad3(q,mu(d,L*t)),mu(EY,.0032f*t*t));V w=hw(r);w.z*=sd2;V nn=hd(ad3(mu(EZ,.8f),mu(EY,.4f)));nn.z*=sd2;em(w,nr(nn),1,13,1);}}}
 // 6. topete: cachos menores no alto da cabeca
 beg("topete");n=samp(cabe,v3(.44f,.84f,-.11f),v3(.64f,1.08f,.11f),1.1e-5f,s,mt);k=poisson(s,n,.0125f,pk);for(int i=0;i<k;i++){V p=s[pk[i]].p,q=hl(p);float lim=.030f+.022f*(1-powf(fabsf(q.z)/.06f,2))*ss(-.03f,.01f,q.y);if(q.y<-.055f)lim=-.005f;if(q.x>lim||(o1(p)<.004f)||(o2(p)<.004f))continue;V N=nr(ad3(s[pk[i]].n,hd(v3(.25f,.1f,0))));float e=ss(lim,lim-.03f,q.x);mecha(p,N,mix(.020f,.038f,e),.0090f,.0065f,40,12,.30f,1);}
 PS[PC]=OC;printf("carneiro: %ld pontos\n",OC);
 // junta com o pastor
 FILE*f=fopen("pastor.bin","rb");FILE*o=fopen("m.bin","wb");fwrite(OUT,36,OC,o);fseek(f,0,2);long z=ftell(f);rewind(f);char*bf=malloc(z);if(!fread(bf,1,z,f))return 1;fwrite(bf,1,z,o);fclose(o);
 f=fopen("m.txt","w");fprintf(f,"0 2.6e-6\n0 1.15e-6\n0 3.0e-6\n0 1.7e-6\n");fclose(f);f=fopen("ovelha_partes.txt","w");for(int i=0;i<PC;i++)fprintf(f,"%s %ld %ld\n",PN[i],PS[i],PS[i+1]);fclose(f);}
