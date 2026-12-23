// High-resolution closed-mouth source. Only the region below the nose is
// registered into the meeting frame. Glasses, gaze and room use the original.
extern "C" {
void *cairo_image_surface_create_from_png(const char*);
int cairo_image_surface_get_width(void*);
int cairo_image_surface_get_height(void*);
int cairo_image_surface_get_stride(void*);
unsigned char *cairo_image_surface_get_data(void*);
}
struct SmileArt {
 void* surface=cairo_image_surface_create_from_png("v5/it-closed.png");
 int stride=cairo_image_surface_get_stride(surface)/4;
 Pixel* data=(Pixel*)cairo_image_surface_get_data(surface);
 SmileArt(){
  if(!data||cairo_image_surface_get_width(surface)!=1279||cairo_image_surface_get_height(surface)!=1230)exit(6);
 }
 ~SmileArt(){cairo_surface_destroy(surface);}
 Color at(float x,float y)const{
  int i=int(x),j=int(y);Pixel* p=data+stride*j+i;
  return mix(mix(color(*p),color(p[1]),x-i),mix(color(p[stride]),color(p[stride+1]),x-i),y-j);
 }
};
void meetingLips(float voice,float rounding){
 static SmileArt art;
 // Trace of the seam on the new artwork, from left to right.
 static const float seam[]={860,869,869,865,852,839,824,804,771};
 for(int j=226;j<=257;j++)for(int i=421;i<=462;i++){
  float u=(i-441.5f)/12.4f;
  float dy=j-242.7f+4.6f*u;
  float mask=ramp(abs(u),1.55,1.08)*ramp(dy,-9.5,-5.6)*ramp(dy,12,8.7);
  mask*=ramp(j,249.f+(i-430)*.86f,245.f+(i-430)*.86f);
  if(mask<=0)continue;
  Color sum={};
  for(float ox:{-.33f,0.f,.33f})for(float oy:{-.375f,-.125f,.125f,.375f}){
   float x=(i+ox-441.5f)/12.4f;
   float h=x*(1+.092f*rounding*voice*ramp(abs(x),1.27,.73)*ramp(abs(dy),9,3));
   float X=642+152*h,Y=851+(j+oy-242.7f)*12.3f;
   float line=curve(seam,.5f+.5f*h);
   float span=max(0.f,1-h*h);
   float gap=62*voice*span*(1-(.37f+.45f*rounding)*h*h);
   float upper=line-gap*.19f,lower=upper+gap;
   float delta=Y<upper?Y-upper:Y-lower;
   float sourceY=Y+(Y<upper?line-upper:line-lower)*ramp(abs(delta),Y<upper?61:88,5);
   Color c=art.at(X,sourceY);
   if(Y>=upper&&Y<lower){
    float z=Y-upper;
    Color inside=mix({54,18,16},{121,43,37},.63f*bell((Y-lower+5)/9));
    float visible=ramp(z,20*span+3,20*span-4)*ramp(gap,14,41)*span;
    inside=mix(inside,{226,179,139},.88f*visible);
    c=mix(art.at(X,line),inside,ramp(z,0,6)*ramp(Y,lower,lower-5));
   }
   sum=sum+c*(1.f/12.f);
  }
  Pixel& p=frame[j*W+i];
  Color c=mix(color(p),sum,mask);
  p={bytef(c.b),bytef(c.g),bytef(c.r),255};
 }
}

// Award recap: apply the approved smile at fixed coordinates.
// Only the lip area is covered. Keep the original nose, jaw, glasses and eyes.
void awardSmile(){
 static SmileArt art;
 for(int y=207;y<252;y++)for(int x=443;x<496;x++){
  float u=(x-469.5f)/17.8f;
  float v=y-229.35f+6.3f*u;
  float coverage=ramp(abs(u),1.4f,1.04f)*ramp(v,-12.8f,-8.8f)*ramp(v,18,13);
  coverage*=ramp(y,237.8f+.86f*(x-451),233.1f+.86f*(x-451));
  if(coverage<=0)continue;
  Color c={};
  for(float i:{-.33f,0.f,.33f})for(float j:{-.33f,0.f,.33f})
   c=c+art.at(642+152*(u+i/17.8f),851+8.54f*(y+j-229.35f)+2*u)*(1.f/9);
  auto &p=frame[y*W+x];
  c=mix(color(p),c*1.05f,coverage);
  p={bytef(c.b),bytef(c.g),bytef(c.r),255};
 }
}
