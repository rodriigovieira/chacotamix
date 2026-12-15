(function(){
  var el=document.getElementById('mac-dl'); if(!el) return;
  var base=el.getAttribute('data-base');
  fetch(base+'releases.json',{cache:'no-store'}).then(function(r){return r.json()}).then(function(j){
    var m=j&&j.mac; if(!m||!m.url) return;
    var a=document.getElementById('mac-btn');
    a.href=m.url; a.className='btn'; a.removeAttribute('aria-disabled'); a.textContent=el.getAttribute('data-label');
    document.getElementById('mac-ver').textContent=el.getAttribute('data-ver')+' '+m.version+(m.date?' · '+m.date:'');
    if(m.sha256){var s=document.getElementById('mac-sha'); s.textContent=el.getAttribute('data-sha')+': '+m.sha256; s.hidden=false;}
  }).catch(function(){});
})();
