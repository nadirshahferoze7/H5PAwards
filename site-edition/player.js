(function(H5P){
'use strict'
H5P.WillowJourney=function(params,id){
 const self=this
 let frame,finished=false
 function done(){
  if(finished)return
  finished=true
  self.triggerXAPIScored(1,1,'completed',true,true)
 }
 function resetAttempt(){finished=false}
 self.getScore=()=>finished?1:0
 self.getMaxScore=()=>1
 self.getAnswerGiven=()=>finished
 self.attach=function(container){
  if(frame)frame.remove()
  frame=document.createElement('iframe')
  frame.title='The Patient Journey'
  frame.allow='autoplay'
  frame.style.cssText='display:block;border:0;width:100%;height:clamp(670px,56.25vw,1080px);background:#061f2d'
  frame.onload=()=>{
   if(!frame.contentDocument.querySelector('#nurse'))return
   start(frame.contentWindow,frame.contentDocument)
   self.trigger('resize')
  }
  frame.srcdoc=/*TEMPLATE*/
  container[0].appendChild(frame)
  self.on('resize',()=>{
   const full=H5P.isFullscreen===true || document.querySelector('.h5p-fullscreen,.h5p-semi-fullscreen')
   frame.style.height=full?'100vh':'clamp(670px,56.25vw,1080px)'
  })
 }
 function start(window,document){
 const url=file=>H5P.getPath(file.path,id)
 const plain=v=>String(v).replace(/&(?:amp|quot|lt|gt|#039|#39|apos);/g,s=>({'&amp;':'&','&quot;':'"','&lt;':'<','&gt;':'>','&#039;':"'",'&#39;':"'",'&apos;':"'"}[s]))
 const esc=v=>plain(v).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))
 const seq=(n,fn)=>Array.from({length:n},(_,j)=>fn(j))
 const items=seq(34,i=>params['scene'+i])
 const counts=/*COUNTS*/
 const starts=[0,7,14,24], heads=seq(4,i=>esc(params.acts['act'+i]))
 const facts={},speakers=[]
 const scenes=counts.map(([lines,choices,rows],i)=>{
  if(!i)return null
  const item=items[i]
  if(rows)facts[i]=seq(rows,j=>esc(item['row'+j]))
  speakers[i]=esc(item.speaker)
  return [0,esc(item.title),seq(lines,j=>esc(item['line'+j])).join('\n'),seq(choices,j=>[plain(item['button'+j]),Number(item['next'+j])])]
 })
 const first=items[0],last=items[33]
 const opening={title:esc(first.title),challenge:esc(first.challenge),purpose:esc(first.purpose),note:esc(first.note),steps:seq(3,j=>[esc(first['role'+j]),esc(first['step'+j])])}
 const completion=esc(last.completion),recap=seq(6,j=>[esc(last['concept'+j]),esc(last['lesson'+j])])
 const closing={transcript:seq(4,j=>esc(last['paragraph'+j]))}
 const answers=seq(3,j=>esc(items[5]['option'+j])),correct=seq(3,j=>!!items[5]['correct'+j])
 const instruction=['Select no answers.','Select one answer.','Select two answers.','Select three answers.'][correct.filter(Boolean).length]
 /*SITE*/
 window.addEventListener('pagehide',()=>{film.pause();track.pause()})
 document.addEventListener('visibilitychange',()=>{if(document.hidden){film.pause();track.pause()}})
 showBrief(true)
 }
}
})(window.H5P)
