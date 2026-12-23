// Measured upper and lower lip boundaries in the rendered camera frame.
// Nine control points, left to right. The same contours are used at rest.
struct Contour {float x,w,up[9],down[9];};
const Contour reception={292,93,{333,338,339,339,337,333,327,321,311},{333,338,339,339,337,333,327,321,311}};
const Contour director={376,58,{206,205,202,199,197,194,191,189,185},{206,207,207,206,204,201,197,192,185}};
const Contour tech={307,68,{271,270,269,266,263,259,256,251,242},{271,273,275,274,271,266,260,253,242}};
const Contour patient={306,81,{276,275,274,271,269,265,261,256,250},{276,279,279,278,275,271,265,258,250}};
const Contour groupA={132,30,{241,242,243,243,242,241,238,235,230},{241,242,243,243,242,241,238,235,230}};
const Contour groupB={278,32,{210,211,211,210,209,208,206,204,201},{210,211,211,210,209,208,206,204,201}};
const Contour groupC={429,24,{243,243,243.1,242,240.6,239,237.8,236,233},{243,245,247.3,246,244.5,242.5,240.8,238,233}};
float curve(const float *v,float u){
 float a=clamp(8*u,0.f,8.f);
 int i=min((int)a,7);float f=a-i;
 float m=.5f*(v[i+1]-v[max(0,i-1)]),n=.5f*(v[min(8,i+2)]-v[i]);
 return v[i]+f*(m+f*(3*(v[i+1]-v[i])-2*m-n+f*(2*(v[i]-v[i+1])+m+n)));
}
// Join the painted smile on either side of the IT speaker's turn.
float mixSpeaker(float t,float a){
 float blend=ramp(t,6.96f,7.18f)*ramp(t,11.32f,10.98f);
 return .72f*(1-blend)+blend*a;
}
void lips(const Face&f,Cue cue){
 const Contour &m=&f==&emma?reception:&f==&aria?tech:&f==&sonia?patient:&f==&brian?director:&f==team?groupA:&f==team+1?groupB:groupC;
 float size=m.w,amount=cue.a,round=clamp(cue.o,0.f,1.f);
 bool meeting=&m==&groupC;
 float center=m.x+.5f*size;
 bool closed=m.down[4]==m.up[4];
 // A fixed jaw outline and corners. Work strictly inside the cheek area.
 for(int i=m.x-.13f*size;i<m.x+size*1.13f;++i){
  float x=(i-center)*2/size;
  float y0=curve(m.up,.5f+.5f*x);
  for(int j=y0-size*.19f;j<=y0+size*.32f;++j){
   float weight=ramp(abs(x),1.24f,.74f)*ramp(abs(j-y0),size*.23f,size*.08f);
   float X=i+(i-center)*(.105f*round-.025f*amount)*weight;
   float u=(X-m.x)/size;
   float span=max(0.f,4*u*(1-u));
   float top=curve(m.up,u),bottom=curve(m.down,u);
   float rest=bottom-top;
   float lift=(meeting?.032f:.016f)*size*amount*span;
   float contact=rest*.49f;
   float opening=amount*size*(meeting?.273f-.035f*round:.132f-.014f*round)*span*(1-(1-span)*(.34f+.54f*round));
   float a=top+contact*(1-amount)-lift;
   float b=a+opening;
   if(meeting){a-=.30f*span;b-=.30f*span;}
   Color sum={};
   for(float off:{-.375f,-.125f,.125f,.375f}){
    float y=j+off;
    float d=y<a?a-y:y-b;
    float Y=y+(y<a?top-a:bottom-b)*ramp(d,size*(y<a?.18f:.26f),size*.03f);
    if(meeting&&y<a)Y-=1.16f*span*ramp(d,3.3f,.25f);
    Color c=tex(X,Y);
    if(y>=a&&y<b){
     float k=(y-a)/opening;
     Color inner=mix({48,16,15},{111,43,36},.58f*bell((k-.94f)/.24f));
     if(!closed){
      // Retain original painted enamel, hiding it progressively behind the lips.
      float v=(y-a)/max(.01f,rest);
      float show=ramp(v,meeting?.71f:1.f,meeting?.43f:.72f)*ramp(amount,.18f,.68f);
      inner=mix(inner,tex(X,top+min(rest,y-a)),show);
     }else{
      float edge=min(opening*.54f,size*span*(.018f+.022f*cue.d));
      float light=ramp(y-a,edge+.54f,edge-.48f)*ramp(amount,.33f,.84f)*ramp(y-a,0,.82f);
      inner=mix(inner,{198,145,110},light*.74f*span*span*(1-.45f*round));
     }
     c=mix({72,27,19},inner,ramp(opening,0,size*.024f));
    }else if(!closed){
     c=mix(c,{65,22,16},.76f*ramp(d,1.12f,0)*ramp(span,0,.31f));
    }
    sum=sum+c*.25f;
   }
   paint(i,j,sum,live*ramp(abs(x),1.225f,.99f)*ramp(abs(j-y0),size*.31f,size*.15f));
  }
 }
}
