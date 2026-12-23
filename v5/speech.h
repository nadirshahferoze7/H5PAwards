// Continuous speech envelope. One row per output frame at 24 fps.
struct Cue{float a,o,d;};
vector<Cue> cues;
void readCues(const char*path){
 FILE *fp=fopen(path,"rb"); if(!fp)exit(3); Cue row;
 while(fread(&row,sizeof(row),1,fp))cues.push_back(row);
 fclose(fp);
}
float blinkAt(float t,float start){
 return ramp(t,start-.09f,start)*ramp(t,start+.135f,start+.021f);
}
