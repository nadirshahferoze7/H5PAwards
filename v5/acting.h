// Shallow articulated mesh in 600px shot coordinates. Each part has its own
// pivot, depth profile and matte. Exposed strips sample the fixed underlayer.
struct V2{float x,y;};
struct Part{
 int kind; float cx,cy,rx,ry;
 vector<V2> outline;
 int l=599,r=0,b=0,a=599;
 vector<unsigned char> matte;
 vector<Pixel> plate; vector<float> influence;
 Part(int k,float x,float y,float w,float h,vector<V2> pts):kind(k),cx(x),cy(y),rx(w),ry(h),outline(pts),matte(W*W),plate(room,room+W*W){
  for(auto p:pts){l=min(l,int(p.x));r=max(r,int(p.x));a=min(a,int(p.y));b=max(b,int(p.y));}
  for(int j=a;j<=b;j++){
   vector<float> hit;auto v=pts.back();
   for(auto u:pts){if((v.y>j)!=(u.y>j))hit.push_back(v.x+(u.x-v.x)*(j-v.y)/(u.y-v.y));v=u;}
   sort(hit.begin(),hit.end());
   for(size_t n=1;n<hit.size();n+=2)for(int i=ceil(hit[n-1]);i<hit[n];i++)matte[j*W+i]=255;
  }
  // Anchor hair and clothing at their silhouettes. Smooth weights on the
  // relief mesh keep loose strands clear of the stationary wall.
  influence.resize(W*W);
  for(int j=a;j<=b;j++)for(int i=l;i<=r;i++)if(matte[j*W+i]){
   int m=j*W+i; int d=1;
   for(;d<28;d++){
    if(i<d||i+d>=W||j<d||j+d>=W||!matte[m-d]||!matte[m+d]||!matte[m-d*W]||!matte[m+d*W])break;
   }
   influence[m]=ramp(d,4,26);
  }
  // Fill only the margin that the moving silhouette can uncover.
  for(int j=a;j<=b;j++)for(int i=l;i<=r;i++)if(matte[j*W+i]){
   int m=j*W+i;for(int d=1;d<29;d++){
    bool found=false;
    for(int s:{-1,1,-W,W}){int q=m+d*s;if(q<0||q>=W*W||abs(q%W-i)>d||matte[q])continue;
     int z=q+4*s;
     if(z<0||z>=W*W||abs(z%W-i)>d+4)z=q;
     plate[m]=room[z];found=true;break;}
    if(found)break;
   }
  }
 }
 void draw(float t,float amp,int id);
};
vector<Part> parts;
void setup(int id){
 if(id==14){
 parts.emplace_back(0,403,269,81,117,vector<V2>{{310,131},{307,110},{318,87},{336,71},{371,54},{401,51},{421,58},{426,69},{445,79},{456,102},{458,130},{469,137},{472,155},{463,184},{465,218},{489,254},{458,307},{365,306},{379,246},{354,226},{337,206},{326,201},{319,175},{325,170}});
 parts.emplace_back(1,239,457,102,76,vector<V2>{{24,339},{29,331},{32,324},{41,321},{67,331},{94,341},{109,340},{93,317},{92,300},{99,295},{108,297},{118,314},{125,327},{140,346},{148,374},{164,381},{271,460},{269,499},{166,443},{131,411},{111,405},{80,392},{45,359},{36,351},{26,346}});
 }
 if(id==20||id==22){
 parts.emplace_back(0,369,372,159,161,vector<V2>{{206,160},{210,114},{230,78},{258,53},{306,32},{355,28},{401,41},{439,66},{477,107},{498,158},{486,195},{512,215},{520,249},{505,276},{475,299},{445,297},{470,320},{462,388},{320,390},{332,326},{297,309},{270,279},{245,254},{201,211},{192,177}});
 parts.emplace_back(2,203,592,78,106,vector<V2>{{151,598},{165,575},{157,563},{161,545},{172,525},{171,501},{164,475},{169,464},{180,464},{195,476},{200,492},{199,504},{221,531},{229,550},{251,538},{266,536},{275,550},{288,549},{294,568},{299,574},{281,599}});
 }
 if(id==19){
 parts.emplace_back(0,363,354,155,153,vector<V2>{{194,180},{210,134},{236,79},{279,57},{317,48},{348,46},{385,22},{421,21},{455,32},{461,52},{487,71},{501,113},{517,148},{504,198},{470,235},{445,237},{477,294},{439,368},{335,371},{338,312},{313,297},{261,264},{218,246},{196,222}});
 parts.emplace_back(3,209,573,49,101,vector<V2>{{179,577},{182,525},{156,505},{155,485},{142,479},{139,467},{146,457},{166,455},{173,445},{169,426},{161,404},{166,392},{179,392},{194,413},{197,435},{215,456},{220,480},{245,515},{232,524},{244,568}});
 }
 if(id==1||id==17||id==26||id==29||id==30)
 parts.emplace_back(0,337,457,166,187,vector<V2>{{162,194},{195,147},{208,115},{254,71},{282,55},{308,30},{344,18},{373,20},{395,37},{419,49},{445,90},{456,130},{478,190},{476,226},{492,262},{496,302},{480,326},{459,331},{434,357},{425,359},{449,445},{312,469},{298,380},{246,348},{229,289},{177,270},{167,247},{181,224}});
 auto head=[](int k,int x,int y,int w,int h){
  vector<V2> pts;for(int i=0;i<36;i++){float angle=6.283185*i/36;pts.push_back({x+w*cosf(angle),y+h*sinf(angle)});}
  parts.emplace_back(k,x,y+h,w,h,pts);
 };
 if(id==11||id==12||id==24||id==32){head(4,129,203,48,51);head(5,286,181,44,51);head(6,455,203,56,59);}
 if(id==33){head(4,97,197,63,67);head(5,261,144,63,74);head(6,478,185,75,76);}
}
Pixel sourceFrame[W*W];
struct Vertex{float x,y,u,v;};
void triangle(Vertex A,Vertex B,Vertex C,const Part &p){
 float ex=B.x-A.x,ey=B.y-A.y,fx=C.x-A.x,fy=C.y-A.y;
 float det=ex*fy-fx*ey;if(det<.01)return;
 for(int j=max(1,int(ceil(min({A.y,B.y,C.y}))));j<=min(598.f,max({A.y,B.y,C.y}));j++)
 for(int i=max(1,int(ceil(min({A.x,B.x,C.x}))));i<=min(598.f,max({A.x,B.x,C.x}));i++){
  float s=((i-A.x)*fy-(j-A.y)*fx)/det,t=(ex*(j-A.y)-ey*(i-A.x))/det;
  if(s<-.0001||t<-.0001||s+t>1.0001)continue;
  float x=A.u+s*(B.u-A.u)+t*(C.u-A.u),y=A.v+s*(B.v-A.v)+t*(C.v-A.v);
  int q=int(x)+W*int(y);float dx=x-int(x),dy=y-int(y);
  auto sample=[&](int m){return mix(color(frame[j*W+i]),color(sourceFrame[m]),p.matte[m]/255.f);};
  Color c=mix(mix(sample(q),sample(q+1),dx),mix(sample(q+W),sample(q+W+1),dx),dy);
  frame[j*W+i]={bytef(c.b),bytef(c.g),bytef(c.r),255};
 }
}
void Part::draw(float t,float amp,int id){
 if(amp<=0)return;
 bool hand=kind>0&&kind<4;
 float beat=bell((t-.96)/.41)+.73*bell((t-3.38)/.46)+.85*bell((t-6.32)/.54)+.5*bell((t-8.12)/.36);
 float nod=bell((t-1.47)/.32)+.87*bell((t-4.1)/.37)+.8*bell((t-7.52)/.45);
 float angle=amp*(hand?(kind==1?.069f:.065f)*beat+.012*sin(t*2):.022*sin(t*1.37+kind)+.009*sin(t*2.35));
 float yaw=amp*.036*sin(t*1.62+kind),pitch=amp*(.055*nod+.012*sin(t*2.1+kind));
 if(kind>=4){angle*=.64;pitch*=.76;}
 auto vertex=[&](float x,float y){
  float X=x-cx,Y=y-cy;
  float h=(Y+ry*.96)/ry;
  float depth=rx*.66*sqrtf(max(.02f,1-sq(X/rx)-h*h));
  float weight=kind>=4?ramp(sq(X/rx)+h*h,1,.4):ramp(-Y,0,ry*.72);
  if(hand)weight=ramp(-Y,0,ry*.65);
  if(!hand)weight*=influence[int(y)*W+int(x)];
  float turn=angle*weight;
  float u=X*cosf(turn)-Y*sinf(turn),v=X*sinf(turn)+Y*cosf(turn);
  if(hand){v-=amp*beat*(kind==1?3:10)*weight;u+=depth*yaw*weight;}
  else{u+=yaw*depth*weight;v+=(pitch*depth+amp*1.12f*sin(1.74*t+kind))*weight;}
  return Vertex{cx+u,cy+v,x,y};
 };
 for(int j=a;j<=b;j++)for(int i=l;i<=r;i++){
  int m=j*W+i;if(j<598&&matte[m]&&hand){
    frame[m]=plate[m];
    if(kind==3&&i<211&&j<456)frame[m]=room[j*W+154];
    if(kind==1&&i<151&&j<411){
     int xx=min(150,i);
     Pixel sky=room[260*W+xx];frame[m]=sky;
     if(j>353&&j<360&&i>89)frame[m]=room[355*W+168];
    }
   }
 }
 for(int y=a-2;y<b+1;y+=5)for(int x=l-2;x<r+1;x+=5){
  int x2=min(598,x+5),y2=min(598,y+5); if(x>=x2||y>=y2)continue;
  auto A=vertex(x,y),B=vertex(x2,y),C=vertex(x2,y2),D=vertex(x,y2);
  triangle(A,B,C,*this);triangle(A,C,D,*this);
 }
}
