;(()=>{
const lang=new URLSearchParams(location.search).get('lang')
if(!['pt','en'].includes(lang))return
const pt=lang==='pt'
document.documentElement.lang=lang
document.querySelector('.brand').ariaLabel=pt?'Voltar ao quarto':'Back to the room'
document.title=document.querySelector('h1').textContent=pt?'Privacidade e termos de uso':'Privacy and terms of use'
document.querySelector('main p').textContent=pt?'Escolha um documento para abri-lo em uma nova aba.':'Choose a document to open it in a new tab.'
const sh=document.querySelector('section h2');if(sh)sh.firstChild.data=pt?'O quarto de Nyx ':'Nyx’s room '
for(const a of document.querySelectorAll('a[target]')){
 const priv=a.classList.contains('priv'),game=a.closest('article')
 a.firstChild.data=(pt?(priv?'Política de privacidade':'Termos de uso'):(priv?'Privacy policy':'Terms of use'))+(game?' ':' (ES) ')
 if(game)a.href=a.href.replace(/\/(privacidad|condiciones)\//,'/'+(pt?(priv?'privacidade':'termos'):(priv?'privacy':'terms'))+'/')
}
})()
