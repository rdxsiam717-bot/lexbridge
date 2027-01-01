
(function(){
 var s=null;try{s=localStorage.getItem('lexbridge-theme')}catch(e){}
 if(s)document.documentElement.setAttribute('data-theme',s);
 else if(matchMedia('(prefers-color-scheme: dark)').matches)document.documentElement.setAttribute('data-theme','dark');
 document.addEventListener('DOMContentLoaded',function(){
  var t=document.querySelector('[data-theme-toggle]');
  function lab(){if(t)t.textContent=document.documentElement.getAttribute('data-theme')==='dark'?'☀':'☾';if(t)t.setAttribute('aria-label','Switch colour theme')}
  lab();if(t)t.addEventListener('click',function(){var n=document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark';document.documentElement.setAttribute('data-theme',n);try{localStorage.setItem('lexbridge-theme',n)}catch(e){}lab()});
  var m=document.querySelector('.menu-btn'),n=document.querySelector('nav.main');
  if(m&&n)m.addEventListener('click',function(){m.setAttribute('aria-expanded',n.classList.toggle('open'))});
  var sb=document.querySelector('[data-search-btn]'),bar=document.querySelector('.searchbar'),inp=document.querySelector('.searchbar input');
  if(sb&&bar)sb.addEventListener('click',function(){bar.classList.toggle('open');if(inp)inp.focus()});
  if(inp)inp.addEventListener('input',function(){var q=inp.value.toLowerCase();document.querySelectorAll('.searchbar li').forEach(function(li){li.style.display=li.textContent.toLowerCase().includes(q)?'':'none'})});
  var f=document.querySelector('form[data-gated]');
  if(f)f.addEventListener('submit',function(e){e.preventDefault();var o=document.querySelector('[data-gate-result]');if(o){o.hidden=false;o.focus()}});
  var sh=document.querySelector('[data-share]');
  if(sh)sh.addEventListener('click',function(){var url=location.href;if(navigator.share){navigator.share({title:document.title,url:url})}else if(navigator.clipboard){navigator.clipboard.writeText(url);sh.textContent='Link copied'}});
  var y=document.querySelector('[data-year]');if(y)y.textContent=new Date().getFullYear();
 });
})();
