const {s:scenes,starts,heads,facts,speakers,completion,recap,closing,opening}={
  "s": [
    [
      0,
      "The Patient<br>Journey",
      "Welcome to Willow Hospital. Today, you’re Alex, a patient. Tomorrow, you’ll lead a project to improve check-in. During your visit, notice where you lose time.",
      [
        [
          "Begin the visit",
          1
        ]
      ]
    ],
    [
      1,
      "Check in at reception",
      "Good morning. To check you in, I need your address and phone number. Enter both on the form.",
      [
        [
          "Continue to nursing",
          2
        ]
      ]
    ],
    [
      2,
      "At the nursing station",
      "Welcome. I need your address and phone number for our nursing record.",
      [
        [
          "Enter the details again",
          4
        ],
        [
          "Ask why nursing needs them again",
          3
        ]
      ]
    ],
    [
      2,
      "Why ask twice?",
      "Reception and nursing use separate records. I can see your appointment, but I can’t see the contact details you gave reception.",
      [
        [
          "Open the nursing form",
          4
        ]
      ]
    ],
    [
      2,
      "The nursing form",
      "Enter your address and phone number here. When you’re done, take a seat in the waiting area.",
      [
        [
          "Take a seat",
          5
        ]
      ]
    ],
    [
      3,
      "While you wait",
      "You’ve filled in two forms for one visit. Which two steps could the clinic remove without skipping the identity check?",
      [
        [
          "See the explanation",
          6
        ]
      ]
    ],
    [
      3,
      "One visit, two forms",
      "Both teams need your details. Typing them twice adds a delay and another chance to make a mistake. Lean helps teams find unnecessary work. This kind of extra work is called overprocessing.",
      [
        [
          "Act 2 · Plan the pilot",
          7
        ]
      ]
    ],
    [
      4,
      "Wednesday morning",
      "You’re now the hospital administrator. The director wants a shorter check-in without more errors. These figures show how the clinic works today. This is your baseline.",
      [
        [
          "Define the project",
          8
        ]
      ]
    ],
    [
      4,
      "Choose a project charter",
      "A project charter names the team, defines the work and sets a goal. You have four weeks to launch. Which plan will help the director measure both speed and accuracy?",
      [
        [
          "Cut waiting times in every hospital department",
          9
        ],
        [
          "Test one outpatient clinic and track time and errors",
          10
        ]
      ]
    ],
    [
      4,
      "A narrower scope",
      "A hospital-wide project would stretch the team. Measuring speed alone could hide mistakes. The director asks you to focus on one clinic and track both time and errors.",
      [
        [
          "See the revised plan",
          10
        ]
      ]
    ],
    [
      4,
      "Four weeks to launch",
      "A pilot is a small trial. Your team will test one change in the outpatient clinic. Check-in must take less than twelve minutes, with errors in no more than three records per hundred.",
      [
        [
          "Meet the team",
          11
        ]
      ]
    ],
    [
      5,
      "How should the desks share details?",
      "Reception · We record the address and phone number at check-in.\nNurse · I can see the appointment, but not the contact details.\nIT · We can link both desks to one record using the medical record number.\nNarrator · Which option removes duplicate entry?",
      [
        [
          "Add a receptionist at peak times",
          12
        ],
        [
          "Have patients carry a paper copy",
          12
        ],
        [
          "Pilot one shared record after staff training",
          13
        ]
      ]
    ],
    [
      5,
      "The second entry remains",
      "Extra staff or a paper copy might shorten the queue, but nursing would still have to type the details again. The team agrees to train staff and test one shared record.",
      [
        [
          "Launch the shared record pilot",
          13
        ]
      ]
    ],
    [
      0,
      "The pilot begins",
      "After training, reception enters the details once. Nursing opens the same record. You’ll collect four weeks of results before deciding whether to expand.",
      [
        [
          "Act 3 · Review the results",
          14
        ]
      ]
    ],
    [
      6,
      "Four weeks later",
      "Check-in is down to five minutes. Other clinics want to join. Look at all four measures before we decide. What do you recommend?",
      [
        [
          "Expand to every clinic",
          15
        ],
        [
          "Pause expansion and investigate the errors",
          16
        ],
        [
          "Bring back both forms immediately",
          15
        ]
      ]
    ],
    [
      4,
      "A call from the clinic",
      "Staff tried to reach three patients and found three wrong numbers. Expanding could spread the problem. Returning to paper would restore the delay. The director pauses the rollout so you can investigate.",
      [
        [
          "Investigate at the clinic",
          16
        ]
      ]
    ],
    [
      7,
      "Follow one record",
      "The number of errors rose from three to fourteen in every hundred records. Follow one record through the clinic to see what went wrong. In Lean, this is called a Gemba walk. You go to the workplace and watch how the team does the work.",
      [
        [
          "Observe reception",
          17
        ]
      ]
    ],
    [
      1,
      "At reception",
      "For returning patients, the address and phone number are already filled in. I can finish check-in without asking if anything has changed.",
      [
        [
          "Follow the record to nursing",
          18
        ]
      ]
    ],
    [
      2,
      "At the nursing station",
      "I check the patient’s identity. When I see a completed contact section, I assume reception has confirmed those details.",
      [
        [
          "Review the setup with IT",
          19
        ]
      ]
    ],
    [
      8,
      "At the IT desk",
      "The system displays the last saved details. The project brief said to remove duplicate typing. It didn’t say who should check for changes.",
      [
        [
          "Hear from a patient",
          20
        ]
      ]
    ],
    [
      9,
      "In the waiting area",
      "I moved six months ago and changed my phone number. Nobody asked me about it today. I thought the clinic already knew.",
      [
        [
          "Review the evidence",
          21
        ]
      ]
    ],
    [
      4,
      "What did the team miss?",
      "Reception could skip the check. Nursing assumed it was done. The patient thought the record was current. Which gap can the clinic fix?",
      [
        [
          "Rely on patients to volunteer changes",
          22
        ],
        [
          "Assign someone to confirm contact details",
          23
        ]
      ]
    ],
    [
      9,
      "Why waiting for patients fails",
      "Patients can’t correct an old address if they never see it. The clinic needs to decide who will show them the details and ask about changes.",
      [
        [
          "Trace the cause",
          23
        ]
      ]
    ],
    [
      4,
      "The Five Whys",
      "Start with the problem. Ask yourself, “Why did this happen?” Then ask the same question about each answer. This is the Five Whys technique. Here, no one was assigned to confirm the patient’s details.",
      [
        [
          "Act 4 · Test a change",
          24
        ]
      ]
    ],
    [
      5,
      "A small change at one desk",
      "Kaizen means making small improvements with the people doing the work. What could reception try without bringing back the second form?",
      [
        [
          "Have both desks retype the details for comparison",
          25
        ],
        [
          "Ask reception to confirm details and update only changes",
          26
        ]
      ]
    ],
    [
      2,
      "Two forms, two versions",
      "Typing the details twice gives us two versions to compare. Instead, reception will show patients the existing details and update only what has changed.",
      [
        [
          "Test one confirmation step",
          26
        ]
      ]
    ],
    [
      1,
      "Plan and do",
      "We’ll test one change at one reception desk for a week. We’ll ask patients to confirm their details, time each visit and check a hundred records for errors.",
      [
        [
          "Check the results",
          27
        ]
      ]
    ],
    [
      4,
      "Check and act",
      "You planned the trial and ran it. Now check the results and act on them. That’s the Plan, Do, Check, Act cycle. Which approach meets both project goals?",
      [
        [
          "Keep the confirmation step. Review check-in times and error rates weekly.",
          29
        ],
        [
          "Remove confirmation to save one minute",
          28
        ]
      ]
    ],
    [
      4,
      "Why the minute matters",
      "Removing the check saves one minute but risks outdated records. The trial met both targets. The team keeps confirmation at reception and schedules weekly reviews.",
      [
        [
          "Return as Alex",
          29
        ]
      ]
    ],
    [
      1,
      "Back as Alex",
      "A month later, you return as Alex. Your new address is number eight on Maple Lane. Look at the address on file. What do you tell the receptionist?",
      [
        [
          "My address has changed",
          31
        ],
        [
          "Everything is current",
          30
        ]
      ]
    ],
    [
      1,
      "An old address",
      "The record still says Willow Street. When the receptionist reads it back, you catch the mistake and give your new address. Reception updates the record.",
      [
        [
          "Go to nursing",
          31
        ]
      ]
    ],
    [
      2,
      "No second form",
      "I’ve checked your identity. Your new address on Maple Lane is already in the record. You’re ready for your appointment.",
      [
        [
          "See the final results",
          32
        ]
      ]
    ],
    [
      5,
      "One visit, one record",
      "Your project is complete. Patients now spend six minutes checking in, down from twelve. Errors dropped from three per hundred records to one. Staff still check identity, and patients fill in just one form.",
      [
        [
          "See your project recap",
          -1
        ]
      ]
    ]
  ],
  "starts": [
    0,
    7,
    14,
    24
  ],
  "heads": [
    "The patient visit",
    "Plan the pilot",
    "Investigate the results",
    "Improve and return"
  ],
  "facts": {
    "7": [
      "Patients per day|200",
      "Average check-in time|12 min",
      "Patients entering details twice|100%",
      "Records with errors|3%",
      "Patient satisfaction|65%"
    ],
    "14": [
      "Measure|Before|Pilot",
      "Check-in|12 min|5 min",
      "Duplicate entry|100%|10%",
      "Patient satisfaction|65%|88%",
      "Records with errors|3%|14%"
    ],
    "23": [
      "1 · Why the errors?|Old details stayed on file.",
      "2 · Why old details?|The system reused the last record.",
      "3 · Why no correction?|No one asked about changes.",
      "4 · Why no question?|Both desks assumed the check was done.",
      "5 · Why the assumption?|No one had been assigned the check."
    ],
    "27": [
      "Measure|Before|Pilot|Trial",
      "Check-in|12 min|5 min|6 min",
      "Records with errors|3%|14%|1%"
    ],
    "29": [
      "Alex Morgan|MR 104582",
      "Address on file|24 Willow Street",
      "Your new address|8 Maple Lane",
      "Phone number|Unchanged"
    ],
    "32": [
      "Measure|Before|Pilot|Final",
      "Check-in|12 min|5 min|6 min",
      "Duplicate entry|100%|10%|2%",
      "Records with errors|3%|14%|1%",
      "Satisfaction|65%|88%|95%"
    ],
    "10": [
      "Target|Under 12 minutes and no more than 3% errors",
      "Week 1|Map both desks and agree on the scope",
      "Week 2|Configure the shared record",
      "Week 3|Train staff and test the handover",
      "Week 4|Launch in one outpatient clinic"
    ]
  },
  "speakers": [
    "Narrator",
    "Reception",
    "Nurse",
    "Nurse",
    "Nurse",
    "Narrator",
    "Narrator",
    "Narrator",
    "Narrator",
    "Narrator",
    "Narrator",
    "Narrator",
    "Narrator",
    "Narrator",
    "Director",
    "Narrator",
    "Narrator",
    "Reception",
    "Nurse",
    "IT",
    "Patient",
    "Narrator",
    "Narrator",
    "Narrator",
    "Narrator",
    "Nurse",
    "Reception",
    "Narrator",
    "Narrator",
    "Narrator",
    "Narrator",
    "Nurse",
    "Narrator"
  ],
  "completion": "Check-in fell from 12 to 6 minutes. Errors fell from 3% to 1%. Patient satisfaction rose from 65% to 95%.",
  "recap": [
    [
      "Lean",
      "You spotted overprocessing when Alex filled in a second form."
    ],
    [
      "Project charter",
      "You set the scope, team, targets and four-week launch plan."
    ],
    [
      "Baseline and pilot",
      "You caught a rise in errors despite faster check-in."
    ],
    [
      "Gemba walk",
      "You followed a record from reception to nursing."
    ],
    [
      "Five Whys",
      "You found that neither desk was checking for changes."
    ],
    [
      "Kaizen and PDCA",
      "You used Plan, Do, Check, Act to test and keep one quick check."
    ]
  ],
  "closing": {
    "audio": "closing.mp3",
    "art": "celebration.png",
    "alt": "The Willow Hospital team applauds as a colleague holds a glass award with a green check mark.",
    "transcript": [
      "Well done. Your team cut the time it takes to check in from twelve minutes to six. Patient satisfaction rose from sixty-five percent to ninety-five percent.",
      "As Alex, you saw how much time a second form could waste. As the project lead, you set a goal and tested a change in one clinic.",
      "When errors rose, you followed a record from one desk to the next. You kept asking why, until you found the missing step. No one was checking for changes.",
      "Your team tried one quick confirmation, checked the results, and kept what worked. Now Alex only needs to fill in one form."
    ]
  },
  "opening": {
    "title": "The Patient Journey",
    "challenge": "Can you make check-in faster without increasing errors?",
    "purpose": "In this four-act project management simulation, you’ll use Lean to spot unnecessary work and test a change at Willow Hospital.",
    "steps": [
      [
        "As Alex, a patient,",
        "notice what slows you down during check-in."
      ],
      [
        "As the hospital administrator,",
        "lead a pilot, investigate errors and use the results to decide what to change."
      ],
      [
        "Back as Alex,",
        "see how your decisions affect the next visit."
      ]
    ],
    "note": "Use fictional details only.",
    "button": "Start with narration"
  }
}
const main=document.querySelector('main'),track=document.querySelector('audio'),film=document.querySelector('#nurse'),voice=document.querySelector('#voice')
let audio=track, original=''
function sound(){
 const motion=main.querySelector('.motion')
 if(motion){
  const playing=!audio.paused&&!audio.ended
  motion.classList.toggle('playing',playing)
  motion.querySelector('span').textContent=audio.ended?'Replay scene':playing?'Pause scene':audio.currentTime?'Resume scene':'Play scene'
  return
 }
 let title=audio.ended?'Replay narration':audio.paused?(audio.currentTime?'Resume narration':'Play narration'):'Pause narration'
const intro=main.querySelector('.play-intro')
if(intro)intro.textContent=title
voice.innerHTML='<svg viewBox="0 0 24 24"><path d="M3 9h4l5-5v16l-5-5H3zM16 8q4 4 0 8M19 5q7 7 0 14"/></svg><span>'+title+'</span>';voice.setAttribute('aria-label',title);voice.title=title}

const restart=document.querySelector('#restart'),nav=document.querySelector('nav'),footer=document.querySelector('footer')
const speak=()=>audio.play().catch(sound)
voice.onclick=()=>audio.paused?speak():audio.pause()
for(const media of [track,film]){
 media.onplay=media.onpause=media.onended=()=>{if(media===audio)sound()}
}
function resetMedia(){
 audio.pause()
 audio=track
 document.body.prepend(film)
 for(const player of [track,film]){
  player.removeAttribute('src')
  player.load()
 }
 document.body.classList.remove('nurse','cinema')
 film.classList.remove('team')
 voice.hidden=false
}
function selectClip(i){
 original=i===0?'briefing.mp3':i===33?closing.audio:'visit-v3-'+i+'.mp3'
 film.poster=i===2?'nursing-poster.jpg?v=layers1':'motion/'+i+'.jpg?rev='+(i===33?59:i===11?58:56)
 film.preload='none'
 if(matchMedia('(prefers-reduced-motion: reduce)').matches)track.src=original
 else{
  audio=film
  film.src=i===2?'nursing-station.mp4?v=layers1':'motion/'+i+'.mp4?rev='+(i===33?59:i===11?58:56)
 }
}
film.onerror=()=>{
 if(audio!==film||!film.error)return
 const start=film.currentTime
 film.pause()
 audio=track
 track.src=original
 track.currentTime=Math.max(0,start)
 sound()
}
function focusScreen(){main.focus({preventScroll:true});window.scrollTo(0,0)}
function showBrief(auto=false){
 resetMedia()
 document.body.className='cinema opening'
 nav.hidden=true
 footer.hidden=true
 selectClip(0)
 document.querySelector('header').after(film)
 main.className='brief'
 main.innerHTML='<small>PROJECT MANAGEMENT &nbsp; / &nbsp; FOUR ACTS</small><h1>'+opening.title+'</h1><h2>'+opening.challenge+'</h2><p>'+opening.purpose+'</p><ol>'+opening.steps.map(([role,line])=>'<li><strong>'+role+'</strong> '+line+'</li>').join('')+'</ol><div class="brief-actions"><button type="button" class="primary play-intro">Play narration</button><button class="visit">Begin the visit</button><span>'+opening.note+'</span></div>'
 main.querySelector('.play-intro').onclick=()=>voice.onclick()
 main.querySelector('.visit').onclick=()=>go(1)
 sound()
 if(auto)speak()
 focusScreen()
}
function go(i,auto=true){
 if(i===0)return showBrief(auto)
 document.body.classList.remove('launch','opening')
 nav.hidden=false
 resetMedia()
 restart.hidden=i===-1
 document.body.classList.toggle('complete',i===-1)
 footer.hidden=i===-1
 if(i===-1){
  selectClip(33)
  document.querySelector('#photo').style.backgroundImage='none'
  main.className='recap'
  main.innerHTML='<div class="copy"><small>ALL FOUR ACTS COMPLETE &nbsp; / &nbsp; WILLOW HOSPITAL</small><h1>Journey complete</h1><p>'+completion+'</p><h2>Project management in practice</h2><dl>'+recap.map(([concept,lesson])=>'<div><dt>'+concept+'</dt><dd>'+lesson+'</dd></div>').join('')+'</dl><div class="end-actions"><button type="button" class="replay">Replay the journey</button><details><summary>Narration transcript</summary>'+closing.transcript.map(t=>'<p>'+t+'</p>').join('')+'</details></div></div><img class="team" src="'+closing.art+'" alt="'+closing.alt+'">'
  film.classList.add('team')
  main.querySelector('img.team').replaceWith(film)
  main.querySelector('.replay').onclick=()=>{history.replaceState(null,'',location.pathname+location.search);showBrief()}
  focusScreen()
  sound()
  if(auto)speak()
  return
 }
 const [pic,h,t,c]=scenes[i]
 document.querySelector('#photo').style.backgroundImage='url('+pic+'.jpg)'
 document.body.classList.add(i===2?'nurse':'cinema')
 voice.hidden=i===2
 selectClip(i)
 document.querySelector('header').after(film)
 sound()
 const act=starts.filter(n=>n<=i).length
 restart.querySelector('span').textContent='Restart Act '+act
 restart.onclick=()=>go(starts[act-1])
 const role=(i<7||i>=29&&i<32)?'Alex, patient':i===32?'Project results':'Administrator'
 const who=i===11?'Team meeting':speakers[i]
document.querySelector('footer').innerHTML=heads.map((x,k)=>'<div class="'+(k<act?'on':'')+'" '+(k===act-1?'aria-current="step"':'')+'>'+(k+1)+' · '+x+'</div>').join('')
main.className=i===7?'office':facts[i]?'report':''
main.innerHTML='<small>ACT '+act+' &nbsp; / &nbsp; '+role.toUpperCase()+' &nbsp; / &nbsp; '+who.toUpperCase()+'</small><h1 class="'+(i?'':'intro')+'">'+h+'</h1>'
if(i===11)main.innerHTML+=t.split('\n').map(line=>'<p><strong>'+line.split(' · ')[0]+'</strong><br>'+line.split(' · ')[1]+'</p>').join('')
else main.innerHTML+='<p>'+t+'</p>'
if(i===2){
 main.insertAdjacentHTML('beforeend','<button type="button" class="motion"><b aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></b><span>Play scene</span></button><h2 class="respond">How do you respond?</h2>')
 main.querySelector('.motion').onclick=()=>voice.onclick()
 sound()
}
if(i===7)main.innerHTML+='<section><div class="mail"><small>FROM THE DIRECTOR OF OPERATIONS</small><h2>Check-in delays</h2>Patients report giving the same details twice. Investigate the delay and propose a way to shorten check-in without increasing errors.</div><div class="stats"><small>OUTPATIENT BASELINE</small><dl>'+facts[i].map(x=>'<div><dt>'+x.split('|')[0]+'</dt><dd>'+x.split('|')[1]+'</dd></div>').join('')+'</dl>Simulated figures</div></section>'
else if(facts[i]){
 const metric=[14,27,32].includes(i)
 main.innerHTML+='<aside class="numbers"><table>'+(metric?'<caption>Simulated clinic results</caption>':'')+facts[i].map((row,j)=>'<tr>'+row.split('|').map((cell,k)=>k===0||metric&&!j?'<th scope="'+(k===0?'row':'col')+'">'+cell+'</th>':'<td>'+cell+'</td>').join('')+'</tr>').join('')+'</table></aside>'
}
if(![1,4,5].includes(i)){
 const actions=document.createElement('div')
 actions.className=c.length>1?'choices':''
 for(const [label,n] of c){
  const b=document.createElement('button')
  b.textContent=label
  if(c.length===1)b.className='primary'
  b.onclick=()=>go(n)
  actions.append(b)
 }
 if(i===0){
  actions.className='intro-actions'
  const intro=document.createElement('button')
  intro.className='play-intro primary'
  intro.textContent='Play introduction'
  intro.onclick=()=>voice.onclick()
  actions.querySelector('button').className='visit'
  actions.prepend(intro)
 }
 main.append(actions)
}
else{
let quiz=i===5
main.innerHTML+='<form autocomplete="off">'+(quiz?'<strong>Select two answers.</strong>'+['Typing the same address twice','Waiting for details to be re-entered','Checking the patient’s identity'].map(x=>'<label><input type=checkbox>'+x+'</label>').join(''):'<aside><b>Alex Morgan · MR 104582</b><br>Example address · 24 Willow Street<br>Example phone · 555-0142</aside>Use any fictional address and phone number.<label>Street address<input required spellcheck=false></label><label>Phone number<input required type=tel></label>')+'<div id=msg role=status></div><button class=primary>'+(quiz?'Check answers':'Submit details')+'</button></form>'
main.querySelector('form').onsubmit=e=>{e.preventDefault();let a=[...main.querySelectorAll('input')],ok=quiz?a.every((x,k)=>x.checked===(k!==2)):a.every(x=>x.value.trim().length>0)
if(ok)go(c[0][1]);else main.querySelector('#msg').textContent=quiz?'Hint: Typing the same address twice, Waiting for details to be re-entered':'Enter any fictional address and phone number.'}
}

 focusScreen()
 if(auto)speak()
}
function openAct(){if(location.hash==="#nurse")return go(2,false);if(!location.hash)return showBrief(true);go(location.hash==="#ending"?-1:starts[Number(location.hash.slice(4))-1]??0,true)}
window.addEventListener('hashchange',openAct)
window.addEventListener('pagehide',()=>audio.pause())
openAct()
