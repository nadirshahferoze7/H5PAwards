// Rest-pose outline in 900 x 900 framing coordinates. The projection moves
// both the character texture and its matte, never the hospital layer.
struct Vertex2 {float x,y;};
constexpr Vertex2 outline[]={
 {-32,910},{-5,867},{16,832},{32,803},{45,783},{71,760},
 {96,740},{118,724},{149,712},{182,702},{207,692},{246,673},
 {291,652},{328,639},{350,631},{366,616},{379,606},{370,562},
 {351,551},{338,540},{328,522},{318,488},{308,488},{302,485},
 {297,472},{283,453},{274,437},{266,413},{262,386},{262,368},
 {265,364},{275,359},{267,339},{262,330},{257,317},{251,307},
 {249,296},{240,283},{238,278},{239,249},{226,243},{218,235},
 {214,222},{222,223},{233,209},{243,198},{236,187},{232,178},{232,165},{238,151},
 {248,138},{247,147},{270,146},{276,135},{280,114},{289,103},
 {303,98},{316,97},{319,83},{325,73},{336,64},{339,66},
 {338,70},{336,79},{354,74},{373,72},{377,61},{386,52},
 {398,46},{417,42},{434,36},{423,43},{428,51},{440,54},
 {460,55},{492,52},{511,56},{526,63},{544,70},{559,83},
 {568,97},{574,111},{575,122},{590,119},{608,122},{621,130},
 {629,141},{643,152},{655,171},{661,188},{661,207},{658,222},
 {664,250},{661,265},{660,277},{662,294},{673,297},{684,314},
 {692,340},{692,359},{688,378},{681,396},{668,421},{665,428},
 {659,432},{650,436},{649,455},{656,469},{651,465},{649,482},
 {645,486},{659,542},{674,547},{693,557},{705,566},{718,579},
 {739,580},{759,595},{784,608},{801,611},{833,622},{866,632},
 {890,643},{919,652},{922,924},{-32,924}
};
constexpr int N=sizeof(outline)/sizeof(*outline);
constexpr int MW=960,Pad=30;
static vector<float> coverage(MW*MW);
// Rasterize a signed-distance matte once. The small inward bias discards
// anti-aliased background pixels in the source along the moving silhouette.
void prepareMatte(){
 for(int y=-Pad;y<MW-Pad;++y){
  vector<float> hits;
  for(int i=0;i<N;++i){
   auto a=outline[i],b=outline[(i+1)%N];
   if((a.y>y)!=(b.y>y))hits.push_back(a.x+(y-a.y)*(b.x-a.x)/(b.y-a.y));
  }
  sort(hits.begin(),hits.end());
  for(size_t i=1;i<hits.size();i+=2)
   for(int x=max(-Pad,int(ceilf(hits[i-1])));x<min(float(MW-Pad),hits[i]);++x)
    coverage[(y+Pad)*MW+x+Pad]=1;
 }
 for(int i=0;i<N;++i){
  auto a=outline[i],b=outline[(i+1)%N];
  float dx=b.x-a.x,dy=b.y-a.y;
  for(int y=max(-Pad,int(min(a.y,b.y))-5);y<=min(MW-Pad-1,int(max(a.y,b.y))+5);y++)
   for(int x=max(-Pad,int(min(a.x,b.x))-5);x<=min(MW-Pad-1,int(max(a.x,b.x))+5);x++){
    float q=clamp1(((x-a.x)*dx+(y-a.y)*dy)/(dx*dx+dy*dy));
    float dist=hypotf(x-a.x-dx*q,y-a.y-dy*q);
    float &c=coverage[(y+Pad)*MW+x+Pad];
    c=min(c,ramp(dist,0,2.55f));
   }
 }
}
float alphaAt(float u,float v){
 constexpr float scale=900/336.f;
 float x=Pad+450.f+(u-593.6f)*scale,y=Pad+450.f+(v-166.f)*scale;
 int i=int(x),j=int(y);
 if(i<0||j<0||i>=MW-1||j>=MW-1)return 0;
 float dx=x-i,dy=y-j;
 auto c=&coverage[j*MW+i];
 return ((1-dx)*c[0]+dx*c[1])*(1-dy)+((1-dx)*c[MW]+dx*c[MW+1])*dy;
}
