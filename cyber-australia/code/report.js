(function(){var t=document.getElementById('tip');
function show(e){var el=e.target.closest('[data-tip]');if(!el){t.style.display='none';return}
t.textContent=el.getAttribute('data-tip');t.style.display='block';var x=e.clientX+14,y=e.clientY+14,r=t.getBoundingClientRect();
if(x+r.width>innerWidth-8)x=Math.max(8,e.clientX-r.width-14);if(y+r.height>innerHeight-8)y=Math.max(8,e.clientY-r.height-14);t.style.left=x+'px';t.style.top=y+'px'}
document.addEventListener('mousemove',show);document.addEventListener('click',show);document.addEventListener('scroll',function(){t.style.display='none'},true);
var bs=document.querySelectorAll('.filters button'),rows=document.querySelectorAll('#inc tbody tr'),cnt=document.getElementById('inc-count');
bs.forEach(function(b){b.addEventListener('click',function(){var f=b.getAttribute('data-f'),n=0;bs.forEach(function(o){o.setAttribute('aria-pressed',o===b)});
rows.forEach(function(r){var ok=f==='all'||r.getAttribute('data-g')===f;r.style.display=ok?'':'none';if(ok)n++});cnt.textContent=n+' incidents shown'})})})();
