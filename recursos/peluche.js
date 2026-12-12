;(()=>{
window.openPlush=()=>{
 const lang=document.documentElement.lang
 const [hint,tickle,angry,cold,ice,won,face,belly,feet,scarf]={
 es:['Prueba a tocarle la pancita, las patitas, la cara o la bufanda.','¡Jijiji! ¡Ahí tengo cosquillas!','¡Oye! ¡La cara no!','Brrr… ¡mi bufanda!','Rompe el hielo','¡Gracias! Ahora sí, bien abrigado.','Tocar la cara','Hacer cosquillas en la pancita','Tocar las patitas','Quitar la bufanda'],
 pt:['Toque na barriguinha, nas patinhas, no rosto ou no cachecol.','Hihihi! Aí faz cócegas!','Ei! No rosto não!','Brrr… meu cachecol!','Quebre o gelo','Obrigado! Agora estou quentinho.','Tocar no rosto','Fazer cócegas na barriga','Tocar nas patinhas','Tirar o cachecol'],
 en:['Try tapping his tummy, feet, face or scarf.','Hee hee! That tickles!','Hey! Not the face!','Brrr… my scarf!','Break the ice','Thanks! I’m all warm again.','Touch his face','Tickle his tummy','Touch his feet','Take off his scarf']
 }[lang]
 stage.innerHTML='<small>Glaciko</small><h2>El guardián del escritorio</h2><div class="toy" data-pose="idle"><div class="plush"></div><div class="ice"></div><div class="knit"></div><div class="mallet"></div><svg class="fracture" viewBox="0 0 100 100" fill="none" stroke="#edffff" stroke-width=".75" stroke-linejoin="round"><path d="M13 9L29 20 26 28 44 39 32 39 41 50 21 42 9 50M26 28L17 30 11 24M32 39L24 48 26 59"/><path d="M89 82L71 72 76 63 58 55 68 48 63 35 84 15M76 63L89 59 93 45M71 72L63 82 59 97M58 55L39 50M68 48L81 40 91 42"/></svg></div><p aria-live="polite"></p>'
 const toy=stage.querySelector('.toy'),pic=toy.querySelector('.plush'),block=toy.querySelector('.ice'),wool=toy.querySelector('.knit'),hammer=toy.querySelector('.mallet'),text=stage.querySelector('p')
 const stamp=token
 let seq=0,hits=0
 const animate=(el,frames,duration,iterations=1)=>{if(!reduced.matches)el.animate(frames,{duration,iterations,easing:'ease-in-out'})}
 const state=(name,line)=>{toy.dataset.pose=name;text.textContent=line}
 const sound=name=>document.dispatchEvent(new CustomEvent('plushSound',{detail:name}))
 const add=(cls,label,fn)=>{const b=document.createElement('button');b.className=cls;b.ariaLabel=label;b.onclick=fn;toy.append(b);return b}
 function react(mad){
  const ticket=++seq
  pic.getAnimations().forEach(a=>a.cancel())
  state(mad?'mad':'joy',mad?angry:tickle);sound(mad?'mad':'joy')
  animate(pic,mad?{transform:['rotate(0)','rotate(-5deg)','rotate(4deg)','rotate(0)']}:{transform:['none','translateY(-4%) rotate(3deg)','scale(1.04,.95)','none']},mad?360:280,mad?2:4)
  delay(1600,()=>{if(ticket===seq)state('idle',hint)})
 }
 const controls=[add('face',face,()=>react(true)),add('belly',belly,()=>react(false)),add('footL',feet,()=>react(false)),add('footR',feet,()=>react(false)),add('scarf',scarf,freeze)]
 const hit=add('hitIce',ice,smash);hit.hidden=true;text.textContent=hint
 function freeze(e){
  const keyboard=e.detail===0;if(!keyboard)locate(e)
  ++seq;hits=0;toy.dataset.hits=0
  controls.forEach(b=>b.hidden=true);pic.getAnimations().forEach(a=>a.cancel())
  state('cold',cold);sound('cold')
  animate(wool,{transform:['none','translate(-38%,20%) rotate(-35deg)','translate(-57%,65%) rotate(-26deg) scale(.73)']},620)
  animate(pic,{transform:['translateX(-1.2%)','translateX(1.2%)','translateX(-1.2%)']},105,8)
  delay(900,()=>{
   state('frozen',ice+' · 0/3');sound('freeze');hit.hidden=false
   animate(block,{transform:['scale(.94)','scale(1.06)','scale(1)']},380)
   if(keyboard)hit.focus({preventScroll:true})
  })
 }
 function locate(e){
  if(e.pointerType==='touch')return
  const r=toy.getBoundingClientRect()
  hammer.style.left=(e.clientX-r.left)/r.width*100-7+'%';hammer.style.top=(e.clientY-r.top)/r.height*100-9+'%'
 }
 hit.onpointermove=locate
 hit.onpointerleave=()=>{hammer.style.left='';hammer.style.top=''}
 function smash(e){
  if(stamp!==token||hit.hidden)return
  if(e.detail)locate(e)
  sound('hit');animate(hammer,{transform:['rotate(0)','rotate(-38deg)','rotate(0)']},215)
  animate(block,{transform:['translateX(-1%)','translateX(1.5%)','translateX(0)']},180)
  toy.dataset.hits=++hits
  if(hits<3){text.textContent=ice+' · '+hits+'/3';return}
  hit.hidden=true
  delay(110,()=>{
   state('cold',cold);sound('break')
   if(!reduced.matches)for(let i=0;i<12;i++){
    const piece=document.createElement('i'),a=i*Math.PI/6,point=t=>(50+85*Math.cos(t))+'% '+(50+85*Math.sin(t))+'%'
    piece.className='shard';piece.style.clipPath='polygon(50% 50%,'+point(a)+','+point(a+Math.PI/6)+')';toy.append(piece)
    piece.animate([{transform:'none',opacity:1},{transform:'translate('+42*Math.cos(a)+'%,'+(42*Math.sin(a)+24)+'%) rotate('+Math.sin(a)*32+'deg)',opacity:0}],{duration:550,easing:'ease-out'}).onfinish=()=>piece.remove()
   }
   animate(wool,{transform:['translate(-57%,65%) rotate(-26deg) scale(.73)','translateY(-8%)','none']},560)
   delay(550,()=>{state('idle',won);controls.forEach(b=>b.hidden=false);if(e.detail===0)controls[1].focus({preventScroll:true});animate(pic,{transform:['none','translateY(-5%)','none']},360);let ticket=++seq;delay(2100,()=>{if(seq===ticket)text.textContent=hint})})
  })
 }
}
})()
