(function(){
  var b=document.querySelector('.burger'),m=document.querySelector('.mnav');
  if(b&&m){b.addEventListener('click',function(){var h=document.querySelector('header.site');if(h)m.style.top=Math.max(0,h.getBoundingClientRect().bottom)+'px';var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
    m.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){m.classList.remove('open');document.body.style.overflow=''})})}

  // ---- Tracking: Google tag runs in Consent Mode (see <head>); cookie banner sets consent
  var T=window.RC_TRACK||{};
  function hasTags(){return typeof window.gtag==='function'&&(T.ga4||T.ads)}
  function track(name,params,label,cb){
    var done=false;function fin(){if(!done){done=true;if(cb)cb()}}
    if(hasTags()){
      var p={};for(var k in params)p[k]=params[k];p.event_callback=fin;p.event_timeout=1500;
      gtag('event',name,p);
      if(T.ads&&label)gtag('event','conversion',{send_to:T.ads+'/'+label});
      setTimeout(fin,1600);
    }else fin();
  }
  document.addEventListener('click',function(ev){
    var a=ev.target.closest&&ev.target.closest('a[href^="tel:"]');
    if(a)track('phone_call_click',{link_url:a.getAttribute('href'),page_location:location.href},T.callLabel);
    var w=ev.target.closest&&ev.target.closest('a[href*="wa.me/"]');
    if(w)track('whatsapp_click',{link_url:w.getAttribute('href'),page_location:location.href},T.leadLabel);
  });
  // Thank-you page: fire generate_lead once, only when we arrived from a successful form send
  try{var pending=sessionStorage.getItem('rc_lead');
    if(pending&&/^\/thank-you\/?$/.test(location.pathname)){sessionStorage.removeItem('rc_lead');track('generate_lead',JSON.parse(pending),T.leadLabel)}
  }catch(e){}
  var ck=document.querySelector('.cookie');
  function getC(){try{return localStorage.getItem('rc_consent')}catch(e){return null}}
  function setC(v){
    try{localStorage.setItem('rc_consent',v)}catch(e){}
    var g=v==='granted'?'granted':'denied';
    if(typeof window.gtag==='function')gtag('consent','update',{analytics_storage:g,ad_storage:g,ad_user_data:g,ad_personalization:'denied'});
    if(g==='denied'){ // remove any Google cookies set under an earlier "Accept"
      document.cookie.split(';').forEach(function(c){var n=c.split('=')[0].trim();
        if(/^(_ga|_gid|_gat|_gcl)/.test(n)){var h=location.hostname.split('.');
          for(var i=0;i<h.length-1;i++){var dm=h.slice(i).join('.');document.cookie=n+'=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/;domain=.'+dm}
          document.cookie=n+'=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/'}});
    }
    if(ck)ck.hidden=true;
  }
  if(ck){
    if(!getC())ck.hidden=false;
    ck.querySelectorAll('[data-consent]').forEach(function(b){b.addEventListener('click',function(){setC(b.getAttribute('data-consent'))})});
  }
  document.querySelectorAll('[data-cookie-settings]').forEach(function(b){b.addEventListener('click',function(){if(ck)ck.hidden=false})});

  // Quote forms: submit to Web3Forms (emails the enquiry), then go to /thank-you/; WhatsApp as an alternative
  var WA='353858625446';
  document.querySelectorAll('form.form').forEach(function(f){
    var err=f.querySelector('.err'),btn=f.querySelector('.btn-submit');
    // Name and phone are a must. +353 is fixed in front of the phone box, so we want the 9 digits after it
    // (85 123 4567); 085 123 4567, +353 85 123 4567 and 8-digit Dublin landlines (1 234 5678) are accepted too.
    function valid(){
      var nEl=f.elements.name,pEl=f.elements.phone,eEl=f.elements.email;
      nEl.classList.remove('bad');pEl.classList.remove('bad');if(eEl)eEl.classList.remove('bad');
      var em=eEl?eEl.value.trim():'';
      var n=nEl.value.trim().replace(/\s+/g,' '),dg=pEl.value.replace(/\D/g,'');
      if(dg.indexOf('00353')===0)dg=dg.slice(5);else if(dg.indexOf('353')===0&&dg.length>10)dg=dg.slice(3);
      if(dg.charAt(0)==='0')dg=dg.slice(1);
      var okP=(dg.length===9||(dg.length===8&&dg.charAt(0)==='1'))&&!/^(\d)\1+$/.test(dg);
      var bad=!/[A-Za-z\u00C0-\u024F]{2,}/.test(n)?[nEl,'Please enter your name.']:!okP?[pEl,'Please enter your 9-digit number after +353, e.g. 85 123 4567.']:em&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)?[eEl,'Please check your email address, or leave it blank.']:null;
      if(bad){bad[0].classList.add('bad');err.textContent=bad[1];err.style.display='block';bad[0].focus();return null}
      err.style.display='none';
      nEl.value=n;if(eEl)eEl.value=em;
      pEl.value=dg.length===9?dg.replace(/^(\d{2})(\d{3})(\d{4})$/,'$1 $2 $3'):dg.replace(/^(\d)(\d{3})(\d{4})$/,'$1 $2 $3');
      var d=new FormData(f);d.set('phone','+353 '+pEl.value);if(eEl)d.set('email',em);return d;
    }
    f.addEventListener('submit',function(e){
      e.preventDefault();var d=valid();if(!d)return;
      d.append('page',location.href);
      var label=btn.querySelector('span'),old=label.textContent;btn.disabled=true;label.textContent='Sending…';
      fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Accept':'application/json'},body:d})
        .then(function(r){return r.json()})
        .then(function(res){
          if(!res.success)throw new Error(res.message||'failed');
          label.textContent='Sent ✓';
          // The lead event is fired on the thank-you page (below) so it isn't lost when this page unloads
          var lead={form_location:location.pathname,service:d.get('service')||'',area:d.get('area')||''},stored=false;
          try{sessionStorage.setItem('rc_lead',JSON.stringify(lead));stored=true}catch(e){}
          if(stored)location.href='/thank-you/';
          else track('generate_lead',lead,T.leadLabel,function(){location.href='/thank-you/'});
        })
        .catch(function(){
          err.innerHTML='Sorry, that didn’t send. Please call <a href="tel:+353858625446">085 862 5446</a> or use WhatsApp.';
          err.style.display='block';btn.disabled=false;label.textContent=old;
        });
    });
    var wa=f.querySelector('[data-send="wa"]');
    if(wa)wa.addEventListener('click',function(){
      var d=valid();if(!d)return;
      var t=['Hi Right Choice Roofing, I\'d like a free quote.','Name: '+d.get('name'),'Phone: '+d.get('phone')];
      if(d.get('email'))t.push('Email: '+d.get('email'));
      if(d.get('area'))t.push('Area: '+d.get('area'));if(d.get('service'))t.push('Job: '+d.get('service'));if(d.get('details'))t.push('Details: '+d.get('details'));
      track('generate_lead',{method:'whatsapp',page_location:location.href},T.leadLabel);
      window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(t.join('\n')),'_blank','noopener');
    });
  });

  // Gallery lightbox
  var lb=document.querySelector('.lightbox');
  if(lb){var li=lb.querySelector('img');
    document.querySelectorAll('.gallery figure').forEach(function(fg){fg.addEventListener('click',function(){var i=fg.querySelector('img');li.src=i.currentSrc||i.src;li.alt=i.alt;lb.classList.add('open')})});
    lb.addEventListener('click',function(e){if(e.target!==li)lb.classList.remove('open')});
    document.addEventListener('keydown',function(e){if(e.key==='Escape')lb.classList.remove('open')});
  }
  var y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
})();
