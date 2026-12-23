// Vector foreground. Cairo's small C ABI keeps the build independent of GUI toolkits.
extern "C" {
void* cairo_image_surface_create_for_data(unsigned char*,int,int,int,int);
void* cairo_create(void*);
void cairo_destroy(void*);
void cairo_surface_destroy(void*);
void cairo_surface_flush(void*);
void cairo_set_source_rgba(void*,double,double,double,double);
void cairo_set_line_cap(void*,int);
void cairo_set_line_width(void*,double);
void cairo_move_to(void*,double,double);
void cairo_line_to(void*,double,double);
void cairo_rectangle(void*,double,double,double,double);
void cairo_arc(void*,double,double,double,double,double);
void cairo_fill(void*);
void cairo_stroke(void*);
void cairo_select_font_face(void*,const char*,int,int);
void cairo_set_font_size(void*,double);
void cairo_show_text(void*,const char*);
void cairo_text_extents(void*,const char*,double*);
}
void *ctx;
constexpr double PI=3.14159265359;
constexpr unsigned mint=0x92f2d8,paper=0xfffcf5,warm=0xffcc87,night=0x052633;
void ink(unsigned rgb,double alpha=1){
 cairo_set_source_rgba(ctx,(rgb>>16)/255.,((rgb>>8)&255)/255.,(rgb&255)/255.,alpha);
}
void line(double x,double y,double a,double b,double w){
 cairo_move_to(ctx,x,y);cairo_line_to(ctx,a,b);cairo_set_line_width(ctx,w);cairo_stroke(ctx);
}
void dot(double x,double y,double r){cairo_arc(ctx,x,y,r,0,2*PI);cairo_fill(ctx);}
void ring(double x,double y,double r,double start,double end,double width){
 cairo_arc(ctx,x,y,r,start,end);cairo_set_line_width(ctx,width);cairo_stroke(ctx);
}
void text(const char*str,double x,double y,double size,unsigned c=paper,double opacity=1){
 ink(c,opacity);double b[6];cairo_set_font_size(ctx,size);
 cairo_text_extents(ctx,str,b);cairo_move_to(ctx,x-b[0]-b[2]*.5,y);cairo_show_text(ctx,str);
}
void glow(float x,float y,float strength,unsigned c){
 for(int j=1;j<=18;j++){ink(c,.038*strength);dot(x,y,2+j*1.65);}
 ink(paper,.92*strength);dot(x,y,3.2);
}
struct CueCard{int scene;const char* first,*second,*third;};
const CueCard cards[]={
 {0,"Check-in","Project lead","Return visit"},
 {5,"Reception","Nursing","Waiting"},
 {6,"First form","Second form","Delay"},
 {8,"Team","Scope","Goal"},
 {9,"One clinic","Time","Errors"},
 {10,"Map","Set up","Train"},
 {12,"Reception","Re-entry","Nursing"},
 {13,"Reception","One record","Nursing"},
 {15,"Wrong calls","Pause","Investigate"},
 {16,"Reception","Nursing","IT"},
 {21,"Reception","Nursing","Patient"},
 {22,"Show","Ask","Update"},
 {24,"One desk","Small test","Review"},
 {27,"Plan","Do","Check"},
 {28,"Confirm","Measure","Review"},
 {29,"On file","24 Willow Street",""},
 {30,"Updated","8 Maple Lane",""}
};
void pathGraphic(const vector<const char*>&names,double u,int id){
 int count=names.size();float width=count==3?370:424;
 float x=300-width/2,dx=width/(count-1),y=418;
 double position=u*(count-1); double step=floor(position);
 double progress=step+ramp(position-step,.14,.84); u=progress/(count-1);
 ink(paper,.3);line(x,y,x+width,y,3);
 ink(mint);line(x,y,x+width*u,y,4);
 for(int j=0;j<count;j++){
  float active=ramp(progress,j-.3,j+.03),here=bell((progress-j)*3);
  float X=x+j*dx;
  unsigned tint=((id==6&&j>0)||(id==12&&j==1)||(id==15&&j==0))?warm:mint;
  ink(night);dot(X,y,20);ink(tint,.45+.55*active);ring(X,y,18,-PI,PI,2.8);
  ink(tint,active);dot(X,y,6+3*here);
  if(id==23){
   char num[]={char('1'+j),0};
   text(num,X,y+53,25,active>.5?mint:paper);
  }else text(names[j],X,y+55,id==15?19:21,active>.5?tint:paper,.81+.19*active);
 }
 glow(x+width*u,y,.95,mint);
}
void graphics(int id,float t,float duration){
 if(id==1||id==17||id==19||id==20||id==26)return;
 auto surface=cairo_image_surface_create_for_data((unsigned char*)frame,0,W,W,W*4);
 ctx=cairo_create(surface);
 cairo_set_line_cap(ctx,1);cairo_select_font_face(ctx,"DejaVu Sans",0,1);
 float u=clamp((t/duration-.05f)/.86f,0.f,1.f);
 if(id==33){
  // A glint traces the glass award. Keep the team's faces and window frames clear.
  float q=fmodf(t,8.53f)/8.53f,v=ramp(q,.06,.61);
  double a=PI*(.84+1.8*v);
  float strength=ramp(q,.05,.19)*ramp(q,.71,.53);
  ink(warm,.72*strength);ring(428,322,45,a-.45,a,2.4);
  glow(428+45*cos(a),322+45*sin(a),strength,warm);
  ink(mint,.16+.09*cos(t*1.55)*ramp(duration-t,.6,1.5));line(409,326,418,336,6);line(418,336,442,305,6);
 }else{
  // Stationary, transparent scrim beneath the motion graphics.
  for(int j=308;j<600;j++){
   ink(night,.95*ramp(j,308,465));cairo_rectangle(ctx,0,j,600,1);cairo_fill(ctx);
  }
  if(id==11){
   int speaker=t<3?0:t<6.93?1:t<11.45?2:3;
   const char* who[]={"Reception","Nursing","IT","Your decision"};
   float pos=135+155*ramp(t,2.79,3.16)+150*ramp(t,6.7,7.1)-140*ramp(t,11,11.65);
   ink(mint,.44);line(105,410,495,410,3);
   ink(mint);dot(pos,410,8);glow(pos,410,.88,mint);
   text(who[speaker],300,472,31);
  }else if(id==7||id==14||id==32){
   const char* values[][3]={{"12 min","3%","65%"},{"5 min","14%","88%"},{"6 min","1%","95%"}};
   const char* labels[]={"Check-in","Errors","Satisfaction"};
   float sizes[][3]={{1,.03,.65},{5.f/12,.14,.88},{.5,.01,.95}};
   int k=id==7?0:id==14?1:2;
   for(int j=0;j<3;j++){
    float x=114+186*j,q=ramp(t/duration,.08+.25*j,.30+.25*j);
    unsigned c=k==1&&j==1?warm:mint;
    text(values[k][j],x,431,36,c,.84+.16*q);
    ink(paper,.23);line(x-67,452,x+67,452,6);
    ink(c);line(x-67,452,x-67+134*q*sizes[k][j],452,6);
    text(labels[j],x,491,21);
   }
  }else if(id==23){
   pathGraphic({"","","","",""},u,id);
   text(t<duration*.65?"Follow each answer":"Who owns the check?",300,361,25);
  }else if(id==29||id==30){
   const char* label=id==29?"On file":"Updated";
   text(label,300,406,22,id==29?warm:mint);
   text(id==29?"24 Willow Street":"8 Maple Lane",300,454,35);
   ink(id==29?warm:mint);line(147,478,147+306*ramp(t/duration,.19,.74),478,4);
  }else{
   for(auto card:cards)if(card.scene==id){
    vector<const char*> words{card.first,card.second,card.third};
    if(id==10)words.push_back("Launch");
    if(id==27)words.push_back("Act");
    pathGraphic(words,u,id);
   }
  }
 }
 cairo_surface_flush(surface);cairo_destroy(ctx);cairo_surface_destroy(surface);
}
