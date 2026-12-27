/* two looks: white (default) and dark; the choice stays on this device */
(function(){var H=document.documentElement,K='k247theme',t='';try{t=localStorage.getItem(K)||''}catch(e){}
function meta(){var m=document.querySelector('meta[name="theme-color"]');if(m)m.content=H.dataset.theme==='dark'?'#0d0d0f':'#ffffff'}
if(t==='dark')H.dataset.theme='dark';
function add(){meta();var w=document.querySelector('header');if(!w||document.getElementById('k-theme'))return;w.classList.add('k-th');
var b=document.createElement('button');b.id='k-theme';b.type='button';
b.innerHTML='<svg class="mo" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.7 14.6A8.8 8.8 0 0 1 9.4 3.3a.6.6 0 0 0-.8-.7 9.9 9.9 0 1 0 12.8 12.8.6.6 0 0 0-.7-.8z"/></svg><svg class="su" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.4" fill="currentColor"/><path d="M12 1.8v2.4M12 19.8v2.4M1.8 12h2.4M19.8 12h2.4M4.8 4.8l1.7 1.7M17.5 17.5l1.7 1.7M4.8 19.2l1.7-1.7M17.5 6.5l1.7-1.7"/></svg>';
function lab(){var d=H.dataset.theme==='dark',en=false;try{en=localStorage.getItem('k247lang')==='en'}catch(e){}b.title=d?(en?'Light look':'الشكل الفاتح'):(en?'Dark look':'الشكل الغامق');b.setAttribute('aria-label',b.title)}
b.onclick=function(){var d=H.dataset.theme==='dark';if(d)delete H.dataset.theme;else H.dataset.theme='dark';try{if(d)localStorage.removeItem(K);else localStorage.setItem(K,'dark')}catch(e){}meta();lab()};
lab();w.appendChild(b)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',add);else add();})();
