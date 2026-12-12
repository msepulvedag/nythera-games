;(()=>{
const glass='<img class="jarGlass" src="recursos/frasco.webp" alt=""><img class="jarCap" src="recursos/tapa.webp" alt="">'
const insect='<img src="recursos/luciernaga.webp" draggable="false" alt="">'
const mini=document.createElement('div')
mini.id='nightJar';mini.ariaHidden='true';mini.innerHTML=glass+('<span class="bug">'+insect+'</span>').repeat(3)
main.insertBefore(mini,main.querySelector('.spot'))
window.openFireflies=()=>{
 const lang=document.documentElement.lang
 const [title,initial,open,guide,close,done,label,remaining]={
 es:['Una noche en un frasco','Hay tres luciérnagas despiertas.','Abrir el frasco','Toca cada luciérnaga para que vuelva.','Poner la tapa','Ya están todas dentro.','Devolver al frasco la luciérnaga','Dentro'],
 pt:['Uma noite num pote','Três vaga-lumes estão acordados.','Abrir o pote','Toque em cada vaga-lume para que ele volte.','Colocar a tampa','Todos voltaram para o pote.','Devolver ao pote o vaga-lume','Dentro'],
 en:['A night in a jar','Three fireflies are awake.','Open the jar','Tap each firefly to bring it back.','Put the lid on','They’re all back inside.','Bring back firefly','Inside']
 }[lang]
 stage.innerHTML='<div class="nightField"><div class="jarLabel"><small>Luciérnagas</small><h2>'+title+'</h2></div><div class="jar">'+glass+'<button class="jarSwitch"></button></div><div class="jarFoot"><p role="status"></p><button class="pill"></button></div></div>'
 const field=stage.firstChild,jar=field.querySelector('.jar'),action=field.querySelector('.pill'),cap=field.querySelector('button'),info=field.querySelector('p'),stamp=token
 const flies=Array.from({length:3},(_,i)=>{
  const b=document.createElement('button');b.className='fly';b.innerHTML=insect;b.ariaLabel=label+' '+(i+1);b.disabled=true;field.append(b)
  const fly={b,i,state:'in',x:0,y:0}
  b.onclick=()=>{
   if(fly.state!=='out')return
   fly.state='back';fly.start=performance.now();fly.origin=[fly.x,fly.y];b.disabled=true
  }
  return fly
 })
 let opened=false
 function status(){
  const inside=flies.filter(f=>f.state==='in').length
  action.hidden=cap.disabled=opened&&inside<3
  action.textContent=cap.ariaLabel=opened?close:open
  info.textContent=!opened?initial:inside===3?done:guide+'  '+remaining+' '+inside+'/3'
  if(inside===3&&opened)action.focus({preventScroll:true})
 }
 cap.onclick=action.onclick=()=>{
  if(cap.disabled)return
  opened=!opened;field.classList.toggle('open',opened)
  if(opened)flies.forEach(f=>{f.start=performance.now()+(reduced.matches?0:330+f.i*240);f.state='leaving';f.origin=[f.x,f.y]})
  status()
 }
 status()
 const ease=v=>v*v*(3-2*v),mix=(a,b,p)=>a.map((v,i)=>v+(b[i]-v)*p)
 function tick(now){
  if(stamp!==token||!field.isConnected)return
  const w=field.clientWidth,h=field.clientHeight,jh=jar.offsetHeight,jw=jar.offsetWidth,mouth=[w*.5,h*.5-jh*.41]
  const t=reduced.matches?0:now/1000
  for(const f of flies){
   const {b,i}=f,phase=t*.72+i*2.1
   const home=[w*.5+jw*([-.15,.15,-.12][i]+.07*Math.sin(phase)),h*.5+jh*([-.13,-.015,.113][i]+.048*Math.cos(phase*1.2))]
   const dest=[w*(.5+.395*Math.sin(t*.37+i*2.094+.49)),h*(.47+.29*Math.sin(t*.6+i*2.094+.4))]
   if(w<600){dest[0]=w*(.5+.383*Math.sin(t*.31+i*2.094+.74));dest[1]=h*(.48+.285*Math.cos(t*.31+i*2.094+.74))}
   let pos=home,far=0
   if(f.state==='out'){pos=dest;far=1}
   else if(f.state!=='in'){
    const back=f.state==='back',u=reduced.matches?1:Math.max(0,Math.min(1,(now-f.start)/(back?1150:1460))),split=back?.68:.32
    if(u<split){let p=ease(u/split);pos=mix(f.origin,mouth,p);far=back?1-p:0}
    else{let p=ease((u-split)/(1-split));pos=mix(mouth,back?home:dest,p);far=back?0:p}
    if(u===1){f.state=back?'in':'out';b.disabled=back;if(back)status()}
   }
   f.x=pos[0];f.y=pos[1]
   const size=Math.max(38,jw*.33)*(1-far)+Math.max(65,Math.min(132,w*.105))*(1+.16*Math.sin(phase))*far
   b.style.setProperty('--size',size+'px')
   b.style.transform='translate3d('+(f.x-size/2)+'px,'+(f.y-size/2)+'px,0) rotate('+(24*Math.sin(phase*1.4))+'deg)'
  }
  requestAnimationFrame(tick)
 }
 tick(performance.now())
}
})()
