// The Patient Journey, scene 02. C++17 CPU rasterizer. All units in source pixels.
// Usage: perform <4x RGB24 texture> <first frame> <count> > nurse.rgba
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>

using namespace std;
#ifdef DIALOGUE
constexpr int W=600;
#else
constexpr int W=900;
#endif
constexpr int S=4, TW=762*S, TH=506*S;
constexpr float pi=3.14159265f;
using U=unsigned char;
vector<U> tex(TW*TH*3);
struct Color {
 float r,g,b;
 Color operator*(float t)const{return {r*t,g*t,b*t};}
 Color operator+(Color v)const{return {r+v.r,g+v.g,b+v.b};}
};
float sq(float a){return a*a;}
float clamp1(float a){return clamp(a,0.f,1.f);}
float ease(float a){a=clamp1(a);return a*a*(3-2*a);}
float ramp(float x,float a,float b){return ease((x-a)/(b-a));}
float bell(float x){return expf(-x*x);}
float g(float x,float y,float w,float h){return expf(-sq(x/w)-sq(y/h));}
Color mix(Color a,Color b,float f){return a*(1-f)+b*f;}
Color pixel(int x,int y){auto p=&tex[3*(y*TW+x)];return {float(*p),float(p[1]),float(p[2])};}
Color sample(float u,float v){
 float x=clamp(u*S-.5f,0.f,float(TW-2)),y=clamp(v*S-.5f,0.f,float(TH-2));
 int i=int(x),j=int(y);
 return mix(mix(pixel(i,j),pixel(i+1,j),x-i),mix(pixel(i,j+1),pixel(i+1,j+1),x-i),y-j);
}
// Speech cues in milliseconds, gape, rounding, visible upper teeth.
struct Key{float t,a,o,d;};
const Key keys[]={
 {-500,0,0,0},{46,0,0,0},{124,.29f,.75f,.1f},{201,.87f,-.12f,.8f},
 {279,.38f,0,.58f},{318,.22f,.1f,.2f},{364,.59f,.28f,.44f},{430,.0f,.08f,0},
 {550,0,0,0},{820,0,0,0},{938,.96f,.04f,.8f},{1008,.49f,-.28f,.95f},
 {1057,.22f,-.29f,.9f},{1116,.48f,-.44f,1},{1166,.2f,-.23f,.8f},
 {1235,.54f,.68f,.32f},{1323,.94f,.08f,.72f},{1397,.39f,.26f,.72f},
 {1438,.25f,.5f,.56f},{1492,.5f,.32f,.68f},{1569,.86f,-.37f,1},
 {1648,.22f,-.42f,1},{1708,.18f,-.23f,1},{1763,.53f,.07f,.65f},
 {1835,.12f,.04f,.76f},{1957,.14f,.02f,.95f},{2041,.69f,.82f,.3f},
 {2100,.45f,1,.13f},{2159,.24f,.32f,.8f},{2218,.64f,.05f,.77f},
 {2266,.0f,.05f,0},{2306,0,.06f,0},{2353,.43f,.45f,.48f},
 {2410,.1f,.06f,.86f},{2464,.12f,.14f,.77f},{2535,.56f,.73f,.32f},
 {2604,.73f,.4f,.45f},{2668,.26f,.18f,.72f},{2752,.61f,.31f,.66f},
 {2840,.17f,-.24f,1},{2924,.38f,-.42f,1},{2993,.23f,.02f,.6f},
 {3040,.42f,.56f,.38f},{3084,.73f,-.12f,.76f},{3151,.24f,.14f,.28f},
 {3227,.54f,.55f,.35f},{3310,.18f,.12f,.6f},{3390,0,0,0},{5000,0,0,0}
};
#include "speech.h"
struct Pose{
 float t,a,o,d,blink,brow,nod,yaw,roll,inspire,glance;
 Pose(int frame){
#ifdef DIALOGUE
  t=frame/24.f;
  const Cue &cue=cues.at(frame);
  a=cue.a; o=cue.o; d=cue.d;
  blink=blinkAt(t,1.25)+blinkAt(t,4.6)+blinkAt(t,7.03)+blinkAt(t,9.85);
  brow=1.5*bell((t-.54)/.33)+1.8*bell((t-2.42)/.39)+1.15*bell((t-5.12)/.41)+1.56*bell((t-8.2)/.35)-.6*sin(2.4*t);
  nod=.037*bell((t-1.26)/.28)+.026*bell((t-3.1)/.21)+.04*bell((t-4.7)/.34)+.031*bell((t-7.1)/.27)+.025*bell((t-9.84)/.27);
  yaw=.024*sin(1.41*t)+.016*sin(2.05*t);
  roll=.023*sin(1.28*t)-.007*sin(2.55*t);
  inspire=sin(1.64*t);
  glance=ramp(t,1.24,1.36)*ramp(t,1.98,1.85)+ramp(t,7.02,7.17)*ramp(t,7.55,7.44);
  float settle=ramp(cues.size()/24.f-t,.38f,1.03f);
  blink*=ramp(cues.size()/24.f-t,.62f,1.f); glance*=settle; brow*=settle; nod*=settle; yaw*=settle;roll*=settle;inspire*=settle;a*=.85f*ramp(cues.size()/24.f-t,.25f,.43f);
#else
  t=frame/30.f-.3f;
  float m=t*1000;
  int i=0;while(keys[i+1].t<m)i++;
  auto l=keys[i],r=keys[i+1];
  float q=ramp(m,l.t,r.t);
  a=l.a+(r.a-l.a)*q; o=l.o+(r.o-l.o)*q; d=l.d+(r.d-l.d)*q;
  blink=ramp(t,.477,.543)*ramp(t,.67,.565)+ramp(t,2.411,2.479)*ramp(t,2.606,2.495);
  brow=2.4*bell((t-.11)/.23)+1.45*bell((t-1.37)/.34)+.9*bell((t-2.07)/.17)-.67*bell((t-2.93)/.36)+1.1*ramp(t,3.23,3.68);
  nod=.062*bell((t-.52)/.235)-.018*bell((t-1.1)/.34)+.032*bell((t-1.63)/.21)+.033*bell((t-2.49)/.3)+.038*bell((t-3.32)/.24);
  yaw=.055*ramp(t,-.26,.31)-.078*ramp(t,.35,1.1)+.046*ramp(t,1.78,2.6)-.018*ramp(t,2.7,3.37);
  roll=.018*bell((t-.48)/.44)-.036*ramp(t,.7,1.5)+.045*ramp(t,2.34,3.43);
  inspire=sinf(1.64*t+.06);
  glance=ramp(t,2.41,2.56)*ramp(t,2.92,2.77);
#endif
 }
};
struct Pt{float x,y,z,u,v,light;};
Pt project(float u,float v,const Pose &p){
 // Textured relief mesh. The head pivots at the neck, the jaw at the ear.
 float X=u-598,Y=v-129,mask=ramp(v,257,175)*ramp(u,482,526)*ramp(u,711,667);
 float depth=70*sqrtf(max(.02f,1-sq(X/95)-sq((Y+7)/131)));
 depth+=19*g(u-588,v-149,14,16)+7*g(u-595,v-172,37,15);
 float coat=ramp(v,196+.46f*max(0.f,575-u),284+.47f*max(0.f,575-u))*ramp(u,350,457);
 float Z=depth*mask+12*coat;
 float x=X,y=Y;
 // Hinge rotation displaces chin and lower cheek. Lips are drawn on this surface.
 float jaw=ramp(v+.16f*X,176,201)*ramp(v+.13f*X,236,211)*ramp(abs(X),68,30);
 float jawAngle=jaw*.064f*p.a;
 y=Y*cosf(jawAngle)+Z*sinf(jawAngle);
 Z=Z*cosf(jawAngle)-Y*sinf(jawAngle);
 float left=g(u-554,v-106,25,10),right=g(u-611,v-98,28,10);
 y-=p.brow*(left*.84f+right*1.15f);
 y-=p.inspire*(coat*1.85f+mask*.55f);
 float rot=mask*p.yaw,tilt=mask*p.nod;
 float xx=x*cosf(rot)+Z*sinf(rot),zz=Z*cosf(rot)-x*sinf(rot);
 float yy=y*cosf(tilt)+zz*sinf(tilt);zz=zz*cosf(tilt)-y*sinf(tilt);
 float r=p.roll*mask;
 x=xx*cosf(r)-yy*sinf(r);
 y=xx*sinf(r)+yy*cosf(r);
 float factor=1.f+(zz-depth*mask-12*coat)/780.f;
 float scale=W/336.f*factor;
 float light=1+mask*(.28f*rot-.14f*tilt)+.016f*sinf(.8f*p.t+u*.01f);
 return {W*.5f+(x+4.4f)*scale,W*.5f+(y-37)*scale,zz,u,v,light};
}
// Local lash curves follow the illustrated eye edges. Move the eyelid over the iris.
Color lid(float u,float v,Color c,const Pose&p,bool right){
 float a=right?600:543,b=right?634:574;
 float f=(u-a)/(b-a);
 if(f<-.03f||f>1.03f)return c;
 float arch=max(0.f,4*f*(1-f));
 float mid=right?120.45f-7.65f*f:128.2f-3.17f*f;
 float top=mid-(right?9.13f:8.28f)*arch;
 float bot=mid+(right?3.35f:3.71f)*arch;
 float upper=top-.84f,lower=bot+.74f;
 float w=ramp(f,-.03f,.075f)*ramp(f,1.03f,.935f);
 if(v<upper-3||v>lower+2)return c;
 float aperture=ramp(v,upper,top+1.75f)*ramp(v,lower,bot-1.38f)*w;
 if(aperture>0){
  float dx=.48f*sinf(3*p.t)*.3f-1.75f*p.glance;
  c=mix(c,sample(u-dx,v-1.07f*p.glance),aperture);
 }
 if(p.blink<.001f)return c;
 float crease=top+(bot-top)*.88f*p.blink;
 float fall=ramp(v,upper-1.3f,top+.4f)*ramp(v,lower+1,bot-.2f)*w;
 Color skin=sample(u,top-2.25f)*(right?1.05f:1.12f);
 skin=mix(skin,right?Color{166,86,44}:Color{119,59,31},.59f);
 skin=skin*(.91f+.13f*bell((v-crease+4)/4));
 float close=ramp(v,crease+.55f,crease-.7f)*ramp(p.blink,0,.21f);
 float bottom=ramp(v,bot-2.2f*p.blink-.75f,bot-2.2f*p.blink+.67f)*p.blink;
 c=mix(c,skin,fall*max(close,bottom));
 float ink=bell((v-crease)/(1.01f+.21f*arch))*ramp(p.blink,0,.16f)*w;
 return mix(c,Color{36,15,9},ink*.94f);
}
// Surface shader for the oral cavity. Keep the painted lip texture and corners.
Color mouth(float u,float v,const Pose&p){
 const float cx=595.6f;
 float x=u-cx;
 float n=clamp(x/29.6f,-1.f,1.f);
 float zone=ramp(abs(x),43,20)*ramp(abs(v-172+.178f*x),18,7);
 float xx=x*(1+.265f*p.o*zone);
 float h=clamp(xx/29.6f,-1.f,1.f);
 float seam=173.35f-4.98f*h-2.51f*h*h-1.13f*h*h*h-.29f*bell((h-.12f)/.13f);
 float span=max(0.f,1-h*h);
 float round=max(0.f,p.o);
 float gap=10.0f*p.a*powf(max(0.f,1-h*h*(1+round*.84f)),1.2f-round*.49f);
 float off=(1.55f*p.a+.72f*max(0.f,p.o))*span;
 float top=seam-off,bot=top+gap;
 float delta=2.65f*ramp(p.t,.84f,1.07f)*ramp(p.t,3.54f,3.15f)*sq(n)*zone;
 float y=v-delta;
 if(y<=top||y>=bot){
  float dy=(y<=top)?off*ramp(top-y,10,1):(off-gap)*ramp(y-bot,12,1);
  return sample(cx+xx,y+dy);
 }
 float k=(y-top)/gap;
 Color inner=Color{44,14,13}*(.7f+.4f*span);
 inner=mix(inner,Color{132,53,45},.53f*bell((k-.95f)/.28f)*span);
 float ridge=top+min(gap*.91f,(.72f+p.d*2.88f)*span);
 float enamel=ramp(y,top-.1f,top+.73f)*ramp(y,ridge+.52f,ridge-.42f);
 Color teeth=mix(Color{112,60,44},Color{240,198,159},span*span);
 teeth=teeth*(.78f+.2f*ramp(y,top,ridge+.1f));
 inner=mix(inner,teeth,enamel*(.48f+.5f*p.d));
 float edge=ramp(gap,0,1.25f)*ramp(y,top,top+.49f)*ramp(y,bot,bot-.64f);
 return mix(sample(cx+xx,seam),inner,edge);
}
Color shade(float u,float v,const Pose &p){
 Color c=(u>548&&u<644&&v>147&&v<198)?mouth(u,v,p):sample(u,v);
 if(v>102&&v<137&&u>540&&u<637)c=lid(u,v,c,p,u>590);
 return c;
}
#include "silhouette.h"
struct Screen{
 vector<float> z,opacity;vector<Color> colors;
 Screen():z(W*W,-1000),opacity(W*W,0),colors(W*W){}
 void triangle(Pt A,Pt B,Pt C,const Pose&p){
  float ex=B.x-A.x,ey=B.y-A.y,fx=C.x-A.x,fy=C.y-A.y;
  float det=ex*fy-fx*ey;
  if(det<.0001f)return;
  float inv=1/det;
  int x0=max(0,int(ceilf(min({A.x,B.x,C.x})))),x1=min(W-1,int(max({A.x,B.x,C.x})));
  int y0=max(0,int(ceilf(min({A.y,B.y,C.y})))),y1=min(W-1,int(max({A.y,B.y,C.y})));
  for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){
   float l=((i-A.x)*fy-(j-A.y)*fx)*inv,m=(ex*(j-A.y)-ey*(i-A.x))*inv,k=1-l-m;
   if(min({k,l,m})<-.0001f)continue;
   int idx=j*W+i;float depth=A.z*k+B.z*l+C.z*m;
   if(depth<z[idx])continue;
   float u=k*A.u+l*B.u+m*C.u,v=k*A.v+l*B.v+m*C.v;
   float a=alphaAt(u,v);
   if(a<=0)continue;
   opacity[idx]=a;
   colors[idx]=shade(u,v,p)*(k*A.light+l*B.light+m*C.light);z[idx]=depth;
  }
 }
 void render(int fr,U* out){
  Pose p(fr);
  Pt prev[400],curr[400];
  for(int j=-12;j<=354;j++){
   for(int i=0;i<364;i++){
    curr[i]=project(i+408,j,p);
    if(j>-12&&i){
     triangle(prev[i-1],prev[i],curr[i],p);
     triangle(prev[i-1],curr[i],curr[i-1],p);
    }
   }
   copy(curr,curr+364,prev);
  }

  for(int n=0;n<W*W;n++){
   Color c=colors[n];*out++=clamp(c.r+.5f,0.f,255.f);*out++=clamp(c.g+.5f,0.f,255.f);*out++=clamp(c.b+.5f,0.f,255.f);
   *out++=clamp(opacity[n]*255+.5f,0.f,255.f);
  }
 }
};
int main(int argc,char**argv){
#ifdef DIALOGUE
 if(argc!=5)return 1;
 readCues(argv[4]);
#else
 if(argc!=4)return 1;
#endif
 FILE*in=fopen(argv[1],"rb");if(!in||fread(tex.data(),1,tex.size(),in)!=tex.size())return 2;
 fclose(in);
 prepareMatte();
 int start=atoi(argv[2]),count=atoi(argv[3]),size=W*W*4;
 for(int j=0;j<count;j+=8){
  int m=min(8,count-j);vector<U> frames(size*m);
  #pragma omp parallel for num_threads(3)
  for(int i=0;i<m;i++){Screen s;s.render(start+j+i,frames.data()+i*size);}
  if(fwrite(frames.data(),1,size*m,stdout)!=size*m)return 3;
 }
}
