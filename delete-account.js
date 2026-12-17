(function(){
  var box=document.getElementById('del'); if(!box) return;
  var M=JSON.parse(box.getAttribute('data-msgs')), lang=box.getAttribute('data-lang'), base=box.getAttribute('data-convex');
  var loop=/^http:\/\/(127\.0\.0\.1|localhost)(:\d+)?$/;
  try{var o=new URLSearchParams(location.search).get('backend');
    if(o&&loop.test(o)&&/^(127\.0\.0\.1|localhost)$/.test(location.hostname)) base=o;}catch(e){}
  var S={email:null,access:null,refresh:null};
  function $(id){return document.getElementById(id)}
  function show(id){['del-email','del-code','del-acct','del-done'].forEach(function(x){$(x).hidden=(x!==id)})}
  function err(t){$('del-err').textContent=t||''}
  function fmt(s,v){return s.replace(/\{(\w+)\}/g,function(_,k){return v[k]==null?'':v[k]})}
  function call(kind,path,args){
    var h={'content-type':'application/json'}; if(S.access) h.authorization='Bearer '+S.access;
    return fetch(base+'/api/'+kind,{method:'POST',headers:h,credentials:'omit',referrerPolicy:'no-referrer',
      body:JSON.stringify({path:path,args:args,format:'json'})})
      .then(function(r){return r.json()},function(){throw {net:true}})
      .then(function(j){if(j.status!=='success') throw {msg:String(j.errorMessage||'error')}; return j.value});
  }
  function fail(e){
    if(e&&e.net) return err(M.network);
    var m=(e&&e.msg)||String(e);
    if(/NOT_SIGNED_IN/.test(m)){S.access=S.refresh=null;show('del-email');return err(M.NOT_SIGNED_IN)}
    err(fmt(M.error,{detail:m.split('\n')[0].slice(0,200)}));
  }
  function busy(b,on){b.disabled=on;b.setAttribute('aria-busy',on?'true':'false');
    if(on){b.setAttribute('data-l',b.textContent);b.textContent=M.busy}else if(b.getAttribute('data-l')){b.textContent=b.getAttribute('data-l')}}
  function size(n){if(!n) return '0 MB'; var u=['B','KB','MB','GB'],i=0; while(n>=1000&&i<3){n/=1000;i++} return n.toFixed(i?1:0).replace('.',lang==='en'?'.':',')+' '+u[i]}
  function refresh(){ // the access token lives 5 minutes: get a fresh one before deleting
    if(!S.refresh) return Promise.resolve();
    var a=S.access; S.access=null;
    return call('mutation','signin:refreshSession',{refreshToken:S.refresh}).then(function(r){
      if(r&&r.kind==='rotated'&&r.tokens){S.access=r.tokens.accessToken;S.refresh=r.tokens.refreshToken}
      else{S.access=S.refresh=null;throw {msg:'NOT_SIGNED_IN'}}
    },function(e){S.access=a;throw e});
  }
  $('del-email').addEventListener('submit',function(ev){
    ev.preventDefault(); err(); var b=this.querySelector('button'); var e=$('del-email-in').value.trim(); busy(b,true);
    call('mutation','signin:startEmailSignIn',{email:e,locale:lang}).then(function(r){
      if(!r.ok) return err(M[r.error]||fmt(M.error,{detail:r.error}));
      S.email=e; $('del-sent').textContent=fmt(M.sent,{email:e}); $('del-code-in').value=''; show('del-code'); $('del-code-in').focus();
    }).catch(fail).then(function(){busy(b,false)});
  });
  $('del-code').addEventListener('submit',function(ev){
    ev.preventDefault(); err(); var b=this.querySelector('button'); busy(b,true);
    call('mutation','signin:completeEmailSignIn',{email:S.email,code:$('del-code-in').value}).then(function(r){
      if(r.status!=='complete'){var u=(r.userError||{}); return err(fmt(M[u.error]||M.error,{n:u.attemptsLeft,detail:u.error}))}
      S.access=r.tokens.accessToken; S.refresh=r.tokens.refreshToken;
      return call('query','users:me',{}).then(function(me){
        if(!me) throw {msg:'NOT_SIGNED_IN'};
        $('del-name').textContent=me.displayName||'—'; $('del-handle').textContent='@'+me.handle;
        $('del-mail').textContent=me.email||'—'; $('del-used').textContent=size(me.usedBytes);
        $('del-check').checked=false; $('del-go').disabled=true; show('del-acct'); $('del-check').focus();
      });
    }).catch(fail).then(function(){busy(b,false)});
  });
  $('del-again').addEventListener('click',function(){err();show('del-email');$('del-email-in').focus()});
  $('del-check').addEventListener('change',function(){$('del-go').disabled=!this.checked});
  $('del-go').addEventListener('click',function(){
    if(!$('del-check').checked) return; var b=this; err(); busy(b,true);
    refresh().then(function(){return call('mutation','users:deleteAccount',{token:'',confirm:'DELETE'})}).then(function(){
      S={email:null,access:null,refresh:null}; $('del-done').textContent=M.done; show('del-done'); $('del-done').focus();
    }).catch(fail).then(function(){busy(b,false);$('del-go').disabled=!$('del-check').checked});
  });
  $('del-cancel').addEventListener('click',function(){
    var b=this; err(); busy(b,true);
    refresh().then(function(){return call('mutation','users:signOutDevice',{token:'',refreshToken:S.refresh})}).catch(function(){}).then(function(){
      S={email:null,access:null,refresh:null}; busy(b,false); show('del-email'); err(M.cancelled);
    });
  });
  show('del-email');
})();
