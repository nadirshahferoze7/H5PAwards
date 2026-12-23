// Shot-specific animation. The silhouettes of the two seated subjects are
// stationary. Each pose is driven by a phrase, with the neck rooted at the collar.
void accent(int id,float t,float left,Cue cue){
 if(id!=14&&id!=19&&id!=20&&id!=11)return;
 if(id==11&&(t<6.93f||t>=11.45f))return;
 memcpy(sourceFrame,frame,sizeof(frame));
 if(id==14){
  for(auto& p:parts)if(p.kind==1)p.draw(t,ramp(t,.02,.55)*ramp(left,.43,1.16),id);
  return;
 }
 bool patient=id==20,group=id==11;
 float straighten=patient?ramp(t,3.26f,4.37f):0;
 float nod=id==19?ramp(t,2.73f,3.14f)*ramp(t,3.82f,3.14f):0;
 float emphasis=id==19?ramp(t,6.98f,7.78f)*ramp(t,9.92f,8.68f):0;
 float jaw=group?cue.a*ramp(t,6.95,7.17)*ramp(t,11.3,10.95):cue.a;
 if(nod+straighten+emphasis+jaw==0)return;
 float px=patient?365:356,py=patient?279:275;
 float roll=.034f*straighten+.013f*emphasis;
 float pitch=.048f*nod-.016f*emphasis;
 auto point=[&](float x,float y){
  if(group){
   float hinge=ramp(x,435,441)*ramp(x,460,450)*ramp(y,243,252)*ramp(y,273,261);
   return Vertex{x+.54f*jaw*hinge,y+1.65f*jaw*hinge,x,y};
  }
  float X=x-px,Y=y-py;
  float w=parts[0].influence[int(y)*W+int(x)];
  float depth=100*sqrtf(max(.01f,1-sq((X+18)/137)-sq((Y+78)/175)));
  float rotation=roll*w;
  float u=X*cosf(rotation)-Y*sinf(rotation);
  float v=Y*cosf(rotation)+X*sinf(rotation);
  float hinge=jaw*bell((X+12)/43)*ramp(Y,-11,21)*ramp(Y,78,41);
  float lift=straighten*ramp(Y,108,20)*3.8f;
  return Vertex{px+u+w*(straighten*1.9f+hinge*.55f),py+v+w*(depth*sinf(pitch)-lift+1.6f*hinge),x,y};
 };
 auto &p=parts[0];
 int inc=group?2:4;
 for(int y=group?240:p.a-4;y<(group?276:p.b+3);y+=inc)
 for(int x=group?432:p.l-4;x<(group?465:p.r+3);x+=inc){
  auto A=point(x,y),B=point(x+inc,y),C=point(x+inc,y+inc),D=point(x,y+inc);
  triangle(A,B,C,p);triangle(A,C,D,p);
 }
}
