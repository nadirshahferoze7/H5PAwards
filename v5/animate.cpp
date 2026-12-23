// Scene renderer. The immutable 600px room is copied, never projected.
// Only the pixels covered by a face, an illustration or the award light move.
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <cstdio>
#include <cstring>
#include <vector>
using namespace std;
constexpr int W=600;
float sq(float x){return x*x;}
float ramp(float x,float a,float b){float k=clamp((x-a)/(b-a),0.f,1.f);return k*k*(3-2*k);}
float bell(float x){return expf(-x*x);}
#include "speech.h"
struct Color{
 float r,g,b;
 Color operator*(float k)const{return {r*k,g*k,b*k};}
 Color operator+(Color v)const{return {r+v.r,g+v.g,b+v.b};}
};
Color mix(Color a,Color b,float k){return a*(1-k)+b*k;}
struct Pixel{unsigned char b,g,r,a;};
Pixel room[W*W],frame[W*W],features[W*W];
unsigned char bytef(float x){return clamp(x+.5f,0.f,255.f);}
Color color(Pixel p){return {float(p.r),float(p.g),float(p.b)};}
Color tex(float x,float y){
 int i=int(x),j=int(y);auto p=room+i+W*j;
 return mix(mix(color(*p),color(p[1]),x-i),mix(color(p[W]),color(p[W+1]),x-i),y-j);
}
void paint(int x,int y,Color c,float coverage=1){
 auto &p=features[x+W*y];
 p={bytef(c.b),bytef(c.g),bytef(c.r),bytef(255*coverage)};
}
// Local eye and mouth geometry in the coordinate system of each painting.
struct Eye{float x,y,w,tilt,up,down;};
struct Mouth{float x,y,w,tilt,curve,rest;};
struct Face{Eye l,r;Mouth m;float crop=0,scale=1;};
const Face emma={{541,170,20,-2.8,10,5},{610,155,19,-6.6,9.8,5.2},{588,226,30,-7,5,0},362,1.5};
const Face brian={{552,106,10,-2.5,4,2},{585,96,11,-2.1,4,2},{578,132,18,-4,2.1,3.8},306,1.5};
const Face aria={{525,141,13,-4.1,7,4},{574,119,14,-6.4,7,4},{570,175.5,22,-10,3,5.5},342,1.5};
const Face sonia={{529,136,16,-3.2,7,3.2},{585,118,16,-4.3,7.3,3.5},{572,178.7,27,-9.3,4,5.6},342,1.5};
const Face team[]={
 {{125,220,8,-1.4,3.8,2},{156,208,7,-3,4,2},{146,243.7,14,-3.4,2.8,0}},
 {{273,188,9,-2,3,2},{302,177,8,-3,3,2},{296,207,14,-4.6,1.6,0}},
 {{414,218,6,-2,3.4,2},{442,207,8,-3,4.4,2},{442,242,11,-5.5,2,5}}};
const Face winners[]={
 {{102,213,14,-3,6.4,3},{144,197,8,-3,5,2},{}},
 {{251,154,12,-3,5,2.5},{290,140,11,-4,4.5,2.8},{}},
 {{434,198,9,-2,5.4,3},{469,184,12,-5,6.3,4},{}}};
void eyes(const Face&f,Eye e,float shut,float brow,float glance){
 auto [x,y,w,k,u,d]=e;
 float s=f.scale;
 for(int j=int((y-2.05*w)*s);j<(y+w)*s;j++)
 for(int i=int((x-1.4*w-f.crop)*s);i<(x+1.4*w-f.crop)*s;i++){
  float a=i/s+f.crop-x,b=j/s-y,h=a/w;
  float arch=max(0.f,1-h*h),axis=y+k*h;
  float bottom=axis+d*arch,top=axis-u*arch;
  float Y=j/s;
  // Brow elevation fades before the edge of the forehead.
  float by=brow*w*.078f*bell(h*.94)*bell((b-k*h+1.24*w)/(.45*w));
  Color c=tex(i,j+by*s);
  if(arch>0 && Y>top-2 && Y<bottom+1.6){
   float envelope=ramp(abs(h),1,.79)*ramp(Y,top-1.45,top+.1)*ramp(Y,bottom+1.35,bottom);
   float line=top+shut*(bottom-top)*.86;
   if(glance>0)c=mix(c,tex(i+.07*w*s*glance,j-.04*w*s*glance),envelope*ramp(Y,top,top+1.4));
   if(shut>.001){
    Color skin=tex(i,(top-2.2)*s)*1.15f;
    skin=mix(skin,tex(i,(bottom+2.5)*s),.6f);
    float lid=max(ramp(Y,line+.32,line-.25)*ramp(shut,0,.2),shut*ramp(Y,bottom-1.1,bottom));
    c=mix(c,skin,envelope*lid);
    c=mix(c,{41,17,9},bell((Y-line)/(.53+w*.028))*ramp(shut,0,.25)*ramp(abs(h),1,.84));
   }
  }
  paint(i,j,c,ramp(abs(h),1.4,1.07)*ramp(abs(b/w+.55),1.46,1.1));
 }
}
float live;
void lips(const Face&f,Cue cue){
 auto [x,y,w,k,c,rest]=f.m;
 float s=f.scale;
 // A shallow hinged jaw, two lip rims and a shaded tooth ridge. The original
 // smile is retained at rest on the portrait and compressed during pauses.
 float scale=w/30;
 float open=cue.a*.82f;
 for(int j=(y-1.2*w)*s;j<(y+1.18*w)*s;++j)
 for(int i=(x-1.44*w-f.crop)*s;i<(x+1.44*w-f.crop)*s;++i){
  float h=(i/s+f.crop-x)/w;
  float band=ramp(abs(h),1.41,.73)*ramp(abs(j/s-y-k*h),w*.96,w*.39);
  if(band<=0)continue;
  float H=h*(1+.113*cue.o*band),span=max(0.f,1-H*H);
  float seam=y+k*H-c*H*H;
  float X=(x+w*H-f.crop)*s,Y=j/s;
  float rise=1.52*open*scale*span;
  float gape=(scale*10.3*open+.26*rest)*powf(max(0.f,1-H*H*(1+.37f*max(0.f,cue.o))),1.12);
  float a=seam-rise,b=a+gape;
  float delta=Y<a?Y-a:Y-b;
  float hinge=.051*open,depth=scale*37*sqrtf(span);
  float angle=hinge*ramp(delta,0,9*scale)*ramp(delta,17*scale,4*scale);
  float drop=Y<a?0:sin(angle)*depth;
  float dy=Y<a?rise:rise-gape+rest*span;
  float v=Y+dy*ramp(abs(delta),w*.52,w*.08)-drop;
  Color col=tex(X,s*v);
  if(Y>=a&&Y<=b&&gape>0){
   float t=(Y-a)/gape;
   float enamel=ramp(t,.26+.21*cue.d,.12+.19*cue.d)*ramp(gape,.72,3.4*scale);
   Color inner=mix({54,14,14},{130,48,42},.6*bell((t-.96)/.24));
   inner=mix(inner,{228,187,147},enamel*(.21+.48*span)*ramp(gape,1.7,4.8));
   col=mix(tex(X,seam*s),inner,ramp(gape,0,scale*1.3)*ramp(Y,a-.24,a+.48)*ramp(Y,b+.25,b-.43));
  }
  paint(i,j,col,band*live);
 }
}
void face(const Face&f,float t,int phase,Cue cue,bool talking){
 float local=fmod(t+.69*phase,6.96);
 float blink=blinkAt(local,1.47)+blinkAt(local,4.94);
 float brow=.52*sin(2.42*local)+.64*bell((local-1.98)/.28)+cue.a*.23;
 float look=ramp(local,1.42,1.59)*ramp(local,2.46,2.29);
 blink*=live;look*=live;brow*=live;
 eyes(f,f.l,blink,brow,look);
 eyes(f,f.r,blink,brow*1.11,look);
 if(talking&&live>0)lips(f,cue);
}
#include "graphics.h"
#include "acting.h"
int main(int argc,char**argv){
 if(argc!=4)return 1;
 int id=atoi(argv[1]);readCues(argv[2]);
 FILE*fp=fopen(argv[3],"rb");if(!fp||fread(room,sizeof(room),1,fp)!=1)return 2;
 fclose(fp);setup(id);
 for(int n=0;n<int(cues.size());n++){
  float t=n/24.f;Cue cue=cues[n];
  float left=(cues.size()-1-n)/24.f;
  live=ramp(t,0,.12)*ramp(left,.43,.78);

  memset(features,0,sizeof(features));
  if(id==1||id==17||id==26||id==29||id==30)face(emma,t,id%4,cue,id==1||id==17||id==26);
  if(id==14)face(brian,t,1,cue,true);
  if(id==19)face(aria,t,0,cue,true);
  if(id==20||id==22)face(sonia,t,1,cue,id==20);
  if(id==11||id==12||id==24||id==32){
   int speaker=t<3?0:t<6.93?1:t<11.45?2:3;
   for(int k=0;k<3;k++)face(team[k],t,k+1,cue,id==11&&speaker==k);
  }
  if(id==33)for(int k=0;k<3;k++)face(winners[k],t,k,cue,false);
  for(int k=0;k<W*W;k++){
   auto q=features[k];
   if(!q.a){frame[k]=room[k];continue;}
   Color c=mix(color(room[k]),color(q),q.a/255.f);
   frame[k]={bytef(c.b),bytef(c.g),bytef(c.r),255};
  }
  if(!parts.empty()){
   memcpy(sourceFrame,frame,sizeof(frame));
   float power=ramp(t,.02,.55)*ramp(left,.43,1.16);
   for(auto &part:parts)part.draw(t,power,id);
  }
  graphics(id,t,cues.size()/24.f);
#ifdef TRANSPARENT
  // Export only pixels which differ from the underlying stationary plate.
  for(int i=0;i<W*W;i++){
   auto &p=frame[i];
   if(!memcmp(&p,&room[i],sizeof(Pixel)))p={0,0,0,0};
   else swap(p.b,p.r);
  }
#endif
  if(fwrite(frame,sizeof(frame),1,stdout)!=1)return 4;
 }
}
