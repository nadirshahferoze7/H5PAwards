// Local performance cues for the IT colleague only.
void deskSetup(){
 // Split the hands at the wrists. Keep the watch, laptop and sleeves fixed.
 parts.emplace_back(7,207,558,68,162,vector<V2>{
  {180,560},{181,531},{180,527},{172,522},{170,511},{157,506},{155,500},{158,485},
  {146,483},{141,477},{141,466},{147,458},{158,457},{170,452},{174,448},{174,434},
  {167,426},{162,403},{164,396},{173,393},{180,397},{190,409},{193,426},
  {206,441},{215,454},{220,467},{220,482},{230,495},{235,508},{242,510},{245,517},
  {243,523},{235,527},{243,552},{242,575},{177,575}});
 parts.emplace_back(8,439,552,193,115,vector<V2>{
  {434,523},{420,518},{400,507},{387,475},{361,452},{355,442},{349,439},{343,442},{340,452},
  {342,465},{349,475},{357,481},{351,500},{335,510},{326,512},{294,512},{283,516},
  {280,525},{284,531},{259,525},{251,528},{244,535},{244,544},{255,550},{284,568},
  {300,573},{334,576},{378,566},{410,576},{428,578},{440,565}});
 // Make the stationary underlay once. Extend only nearby desk and fabric
 // colours into the narrow strips that the hands can uncover.
 for(auto &p:parts)if(p.kind>=7){
  // Cover the antialiased outer rim, then feather into the fixed plate.
  auto core=p.matte;
  p.a-=4;p.b+=4;p.l-=4;p.r+=4;
  for(int y=p.a;y<=p.b;y++)for(int x=p.l;x<=p.r;x++){
   int m=y*W+x;
   if(!core[m]){
    float d=20;
    for(int dy=-4;dy<=4;dy++)for(int dx=-4;dx<=4;dx++)
     if(core[m+dy*W+dx])d=min(d,float(dx*dx+dy*dy));
    p.matte[m]=bytef(255*ramp(sqrtf(d),4.1f,1.45f));
   }
  }
  for(int y=p.a;y<=p.b;y++)for(int x=p.l;x<=p.r;x++){
   int m=y*W+x;if(!p.matte[m])continue;
   // Sample clean wall and fabric behind each wrist. Edge colours from
   // the original hands must never enter the fixed layer.
   Color wall=color(room[382*W+min(206,x)]);
   Color jacket=color(room[455*W+clamp(x,247,329)]);
   Color base=mix(wall,jacket,ramp(x,193,227));
   if(p.kind==7 && y>510)base=mix(base,color(room[W*548+174]),ramp(y,505,534));
   if(p.kind==8){
    Color cloth=color(room[424*W+x]);
    base=mix(jacket,cloth,ramp(x,330,391));
    base=mix(base,color(room[581*W+x]),ramp(y,537,575));
   }
   p.plate[m]={bytef(base.b),bytef(base.g),bytef(base.r),255};
  }
 }
}
float beat(float t,float a,float b,float c,float d){return ramp(t,a,b)*ramp(t,d,c);}
void explain(float t){
 // The open palm leads the first sentence. The other hand answers on
 // "duplicate typing". Both lower after the final question of responsibility.
 float one=beat(t,.31,1.04,1.18,2.81),two=beat(t,4.23,5.13,5.49,6.81);
 float three=beat(t,7.31,8.17,8.52,9.87);
 float rest=ramp(t,9.07,10.31);
 float follow=beat(t,.72,1.43,1.53,2.97)+.65f*beat(t,7.76,8.66,8.78,9.73);
 for(auto &p:parts)if(p.kind>=7){
  bool near=p.kind==7;
  float turn=near?-.077f*one+.021f*two-.09f*three+.019f*rest:
    .063f*follow+.096f*two-.037f*rest;
  float lift=near?8*one-4*two+6*three-8*rest:2*two+follow-4*rest;
  if(!turn&&!lift)continue;
  auto joint=[&](float x,float y){
   float w=near?ramp(y,547,478):ramp(x,423,349);
   float X=x-p.cx,Y=y-p.cy,A=turn*w;
   float Z=14*w*sqrtf(max(0.f,1-sq(X/p.rx)-sq(Y/p.ry)));
   // Thumb and fingertips flex with a small delay behind the wrist.
   float thumb=near?ramp(y,453,410):ramp(y,488,450);
   float fingers=near?ramp(x,216,159)*ramp(y,443,466)*ramp(y,524,483):ramp(x,354,267);
   float flex=near?(follow-one*.67f+.75f*two-.68f*three+rest):(.73f*one-two+.59f*three+rest);
   float bend=flex*(thumb*3.3f-fingers*2.6f);
   return Vertex{p.cx+X*cosf(A)-Y*sinf(A)+Z*sinf(A)+bend*w,
                 p.cy+X*sinf(A)+Y*cosf(A)-w*lift+w*flex*fingers*2.4f,x,y};
  };
  for(int y=p.a;y<=p.b;y++)for(int x=p.l;x<=p.r;x++){
   int q=y*W+x;if(!p.matte[q])continue;
   Color c=mix(color(frame[q]),color(p.plate[q]),p.matte[q]/255.f);
   frame[q]={bytef(c.b),bytef(c.g),bytef(c.r),255};
  }
  for(int y=p.a-4;y<=p.b+1;y+=4)for(int x=p.l-4;x<=p.r+1;x+=4){
   auto a=joint(x,y),b=joint(x+4,y),c=joint(x+4,y+4),d=joint(x,y+4);
   triangle(a,b,c,p);triangle(a,c,d,p);
  }
 }
}
void meetingExpression(float t){
 // Acknowledgement on "both desks", then a small dip on "one record".
 float lift=beat(t,7.05,7.44,7.88,8.42);
 float nod=beat(t,8.19,8.56,8.64,9.19)+.61f*beat(t,10.07,10.46,10.52,11.08);
 if(lift+nod==0)return;
 memcpy(sourceFrame,frame,sizeof(frame));
 auto joint=[&](float x,float y){
  float u=(x-447)/55,v=(y-213)/57;
  float w=ramp(u*u+v*v,1,.32);
  float depth=sqrtf(max(0.f,1-u*u-v*v))*42;
  float angle=.073f*nod-.037f*lift;
  return Vertex{x+w*(.77f*lift-.73f*nod),y+w*(depth*sinf(angle)+(y-254)*(cosf(angle)-1)),x,y};
 };
 for(int y=153;y<=273;y+=3)for(int x=390;x<=504;x+=3){
  auto a=joint(x,y),b=joint(x+3,y),c=joint(x+3,y+3),d=joint(x,y+3);
  triangle(a,b,c,parts[0]);triangle(a,c,d,parts[0]);
 }
}

// A single closed lip seam fitted to the angle of the jaw, without enamel.
// Sample the painted lip surfaces above and below the original smile.
void relaxSmile(){
 for(int y=224;y<260;y++)for(int x=423;x<461;x++){
  float u=(x-441.f)/12.f;
  float seam=243.15f-4.5f*u-.93f*u*u-.26f*bell((u+.12f)/.19f);
  float dy=y-seam;
  float mask=ramp(abs(u),1.34f,1.0f)*ramp(dy,-7.9f,-4.9f)*ramp(dy,11,7.5f);
  mask*=ramp(dy,4.2f+12.f*max(0.f,u+.94f),1.7f+9.f*max(0.f,u+.94f));
  if(mask<=0)continue;
  float span=max(0.f,1-u*u);
  Color skin=mix(Color{151,73,45},Color{217,127,76},ramp(u,-1.25f,.84f))*(1-.08f*bell((dy-5.f)/2.1f));
  float high=(2.03f+.56f*bell((u-.04f)/.3f))*span;
  float low=3.24f*span;
  Color c=mix(skin,dy<0?Color{138,54,34}:Color{166,68,46},
    ramp(dy,-high-.87f,-high+.52f)*ramp(dy,low+1.08f,low-.26f)*ramp(abs(u),1.1f,.82f));
  c=mix(c,{76,32,23},.92f*bell(dy/.59f)*ramp(abs(u),1.04f,.77f));
  c=mix(c,{228,151,103},.28f*span*bell((dy-1.47f)/.86f));
  int q=y*W+x;
  c=mix(color(frame[q]),c,mask);
  frame[q]={bytef(c.b),bytef(c.g),bytef(c.r),255};
 }
}
