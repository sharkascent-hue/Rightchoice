(function(){
  var b=document.querySelector('.burger'),m=document.querySelector('.mnav');
  if(b&&m){b.addEventListener('click',function(){var h=document.querySelector('header.site');if(h)m.style.top=Math.max(0,h.getBoundingClientRect().bottom)+'px';var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
    m.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){m.classList.remove('open');document.body.style.overflow=''})})}

  // Quote forms: submit to Web3Forms (emails the enquiry); WhatsApp as an alternative
  var WA='353870651238';
  document.querySelectorAll('form.form').forEach(function(f){
    var err=f.querySelector('.err'),ok=f.querySelector('.ok'),btn=f.querySelector('.btn-submit');
    function valid(){
      var d=new FormData(f),n=(d.get('name')||'').trim(),p=(d.get('phone')||'').trim();
      if(!n||!p){err.textContent='Please add your name and phone number.';err.style.display='block';(n?f.phone:f.name).focus();return null}
      err.style.display='none';return d;
    }
    f.addEventListener('submit',function(e){
      e.preventDefault();var d=valid();if(!d)return;
      d.append('page',location.href);
      var label=btn.querySelector('span'),old=label.textContent;btn.disabled=true;label.textContent='Sending…';
      fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Accept':'application/json'},body:d})
        .then(function(r){return r.json()})
        .then(function(res){
          if(!res.success)throw new Error(res.message||'failed');
          [].forEach.call(f.children,function(el){if(!el.classList.contains('ok'))el.style.display='none'});
          ok.hidden=false;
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
      if(d.get('area'))t.push('Area: '+d.get('area'));if(d.get('service'))t.push('Job: '+d.get('service'));if(d.get('details'))t.push('Details: '+d.get('details'));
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
