;(()=>{
const button=document.getElementById('soundRoom'),pref='nythera.sound'
let ctx,master,bed,phone,notes,timer,enabled=false,auto=true,wind,nightsLevel=.46
// Ambiente por momento del día (valores relativos a la noche = 1). La escena la fija el script de cabecera de index.html.
const AMB={
 noche:{vento:.055,freq:530,grillos:1,buho:1,juego:1,notas:1,aves:0,trafico:0},
 madrugada:{vento:.04,freq:420,grillos:.4,buho:.6,juego:0,notas:.6,aves:0,trafico:.1},
 amanecer:{vento:.042,freq:780,grillos:0,buho:0,juego:0,notas:.4,aves:1,trafico:.2},
 dia:{vento:.05,freq:1000,grillos:0,buho:0,juego:0,notas:0,aves:.42,trafico:.6},
 atardecer:{vento:.045,freq:650,grillos:.35,buho:0,juego:0,notas:.5,aves:.3,trafico:.35}
}[document.documentElement.dataset.escena]||{vento:.055,freq:530,grillos:1,buho:1,juego:1,notas:1,aves:0,trafico:0}
// El reproductor (Nythera Nights) regula el ambiente de fuera de la noche con su deslizador.
window.ambienteNights=v=>{nightsLevel=v}
try{auto=localStorage.getItem(pref)!=='off'}catch{}
const update=()=>{
 let l=document.documentElement.lang
 button.title=button.ariaLabel=({es:'Sonido ambiental',pt:'Som ambiente',en:'Ambient sound'})[l]||'Sonido ambiental'
 button.setAttribute('aria-pressed',String(enabled))
}
update()
new MutationObserver(update).observe(document.documentElement,{attributes:true,attributeFilter:['lang']})
function gain(dest,v=0){const n=ctx.createGain();n.gain.value=v;n.connect(dest);return n}
function tone(bus,t,f,end,vol,attack,duration,type='sine'){
 let osc=ctx.createOscillator(),env=gain(bus)
 osc.type=type;osc.frequency.setValueAtTime(f,t);osc.frequency.exponentialRampToValueAtTime(end,t+duration)
 env.gain.setValueAtTime(.00001,t);env.gain.linearRampToValueAtTime(vol,t+attack);env.gain.exponentialRampToValueAtTime(.00001,t+duration)
 osc.connect(env);osc.start(t);osc.stop(t+duration+.02);osc.onended=()=>env.disconnect()
}
function ave(t){ // frases cortas de ave: cuatro tipos con glissandos
 const k=Math.floor(Math.random()*4),b=2300+Math.random()*2200,v=.017+Math.random()*.009
 if(k===0)for(let n=0,m=2+(Math.random()*2|0);n<m;n++)tone(bed,t+n*.19,b,b*1.35,v,.012,.11)
 else if(k===1)for(let n=0,m=6+(Math.random()*6|0);n<m;n++)tone(bed,t+n*.065,b+(n%2)*260,b*1.05+(n%2)*260,v*.7,.008,.05)
 else if(k===2)for(let n=0;n<3;n++)tone(bed,t+n*.27,b*(1.3-n*.12),b*(1.15-n*.15),v*1.1,.04,.22)
 else{tone(bed,t,b*.9,b*1.25,v,.02,.14);tone(bed,t+.2,b*1.25,b*.95,v*.9,.02,.2)}
}
function init(){
 ctx=new AudioContext();master=gain(ctx.destination);const room=gain(master,0.4) // Ambiente a −8 dB. El peluche sigue conectado a master.
 bed=gain(room);phone=gain(room);notes=gain(room)
 const air=ctx.createBuffer(1,ctx.sampleRate*7,ctx.sampleRate),samples=air.getChannelData(0)
 for(let i=0;i<samples.length;i++)samples[i]=(Math.random()*2-1)*Math.min(1,i/500,(samples.length-i)/500)
 wind=ctx.createBufferSource();wind.buffer=air;wind.loop=true
 const filter=ctx.createBiquadFilter();filter.type='bandpass';filter.frequency.value=530;filter.Q.value=.65
 wind.connect(filter);filter.connect(gain(bed,AMB.vento));wind.start()
 if(AMB.trafico){ // zumbido lejano de ciudad con oleadas lentas
 const far=ctx.createBufferSource();far.buffer=air;far.loop=true;far.playbackRate.value=.83
 const low=ctx.createBiquadFilter();low.type='lowpass';low.frequency.value=230;low.Q.value=.4
 const level=gain(bed,AMB.trafico*.045),lfo=ctx.createOscillator(),depth=gain(level.gain,AMB.trafico*.02)
 lfo.frequency.value=.07;lfo.connect(depth);lfo.start()
 far.connect(low);low.connect(level);far.start()
 }
 let chirp=0,owl=6,tap=0,melody=0,index=0,game=0,bird=2+Math.random()*3
 const score=[293.66,440,554.37,659.25,554.37,440,246.94,369.99,440,554.37,493.88,369.99,196,293.66,440,493.88,587.33,440,220,329.63,440,493.88,440,329.63]
 const play=()=>{
 const now=ctx.currentTime,t=now+.03
 const music=nightOpen,quiet=!talk.hidden||!!currentObject||motion||route||!panel.hidden
 const val=!enabled||document.hidden?0:music?(AMB.grillos===1?0:nightsLevel*1.3):quiet?.22:1
 master.gain.setTargetAtTime(val,now,.18)
 bed.gain.setTargetAtTime(1,now,.4);notes.gain.setTargetAtTime(AMB.notas,now,.75)
 phone.gain.setTargetAtTime(quiet||music||!AMB.juego?0:1,now,.045)
 if(!val)return
 if(AMB.grillos&&t>=chirp){
 const f=3210+Math.random()*420
 for(let n=0;n<4;n++)tone(bed,t+n*.084,f,f+130,.0038*AMB.grillos,.019,.082)
 chirp=t+(.95+Math.random()*2.8)/AMB.grillos
 }
 if(AMB.aves&&t>=bird&&!quiet){
 ave(t);if(Math.random()<.35*AMB.aves)ave(t+.5+Math.random()*.9)
 bird=t+(1.8+Math.random()*5.5)/AMB.aves
 }
 if(AMB.buho&&t>=owl&&!quiet){
 for(let [offset,len,f] of [[0,.58,446],[.68,1.12,398]]){
 tone(bed,t+offset,f,f*.85,.022,.105,len)
 tone(bed,t+offset,f*2,f*1.7,.003,.08,len*.8)
 }
 owl=t+(32+Math.random()*38)/AMB.buho
 }
 if(AMB.juego&&t>=tap&&!quiet){
 tone(phone,t,510,145,.032,.002,.063,'triangle')
 if(++game%3===0){let pitch=[659.25,880,739.99,587.33][game%4];tone(phone,t+.045,pitch,pitch,.013,.009,.31);tone(phone,t+.15,pitch*1.5,pitch*1.5,.007,.012,.36)}
 tap=t+(game%4===0?2.8:.48+Math.random()*.75)
 }
 if(AMB.notas&&t>=melody){
 const f=score[index%score.length]
 tone(notes,t,f,f,.013,.19,5.3);tone(notes,t+.012,f*2.002,f*2,.002,.035,2.4)
 if(index%6===0){tone(notes,t,f/2,f/2,.016,.8,10);tone(notes,t,f*.75,f*.75,.009,.7,8)}
 melody=t+[1.8,1.45,2.4,1.5,1.8,4.7][index++%6]
 }
 }
 timer=setInterval(play,90);play()
}
document.addEventListener('plushSound',e=>{
 if(!ctx||!enabled)return
 const t=ctx.currentTime,name=e.detail
 const fx={joy:[590,748,653,826],mad:[344,220],cold:[650,585,690],freeze:[1180,1650,2030],hit:[940,370],break:[1830,2480,1210,805,1040]}
 fx[name].forEach((f,i)=>{
 const start=t+i*(name==='hit'||name==='break'?.036:.125)
 tone(master,start,f,name==='joy'?f*.71:name==='mad'?f*.54:f*.94,.12,.009,name==='mad'?.3:.165,name==='hit'?'triangle':'sine')
 if(name==='joy')tone(master,start,f*2,f*1.46,.041,.02,.12)
 })
})
function switchSound(on){
 enabled=on;update()
 if(on){if(!ctx)init();ctx.resume().catch(()=>{enabled=false;update()})}
 else if(master)master.gain.setTargetAtTime(0,ctx.currentTime,.06)
}
function start(e){
 if(!e.isTrusted||button.contains(e.target)||e.target.closest?.('#roomLang,#legalRoom'))return
 if(auto&&!enabled)switchSound(true)
}
document.addEventListener('pointerdown',start,{capture:true,once:false})
document.addEventListener('keydown',e=>{if(['Enter',' '].includes(e.key))start(e)},true)
button.onclick=()=>{auto=!enabled;switchSound(auto);try{localStorage.setItem(pref,auto?'on':'off')}catch{}}
document.addEventListener('visibilitychange',()=>{
 if(!ctx)return
 if(document.hidden){master.gain.value=0;ctx.suspend().catch(()=>{})}
 else if(enabled)ctx.resume().catch(()=>{})
})
})()
