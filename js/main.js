(function(){
  var b=document.querySelector('.burger'),m=document.querySelector('.mnav');
  if(b&&m){b.addEventListener('click',function(){var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
    m.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){m.classList.remove('open');document.body.style.overflow=''})})}

  // Quote forms: send the enquiry by WhatsApp or email (no server needed)
  var WA='353870651238',EMAIL='rightchoiceroofing.ie@gmail.com';
  document.querySelectorAll('form.form').forEach(function(f){
    var err=f.querySelector('.err');
    function msg(){
      var d=new FormData(f),n=(d.get('name')||'').trim(),p=(d.get('phone')||'').trim();
      if(!n||!p){if(err){err.style.display='block'}return null}
      if(err)err.style.display='none';
      var lines=['Hi Right Choice Roofing, I\'d like a free quote.','Name: '+n,'Phone: '+p];
      if(d.get('area'))lines.push('Area: '+d.get('area'));
      if(d.get('service'))lines.push('Job: '+d.get('service'));
      if(d.get('details'))lines.push('Details: '+d.get('details'));
      lines.push('(Sent from '+document.title.split('|')[0].trim()+')');
      return lines.join('\n');
    }
    f.addEventListener('submit',function(e){e.preventDefault()});
    f.querySelectorAll('[data-send]').forEach(function(btn){
      btn.addEventListener('click',function(e){
        e.preventDefault();var t=msg();if(!t)return;
        if(btn.dataset.send==='wa'){window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(t),'_blank','noopener')}
        else{location.href='mailto:'+EMAIL+'?subject='+encodeURIComponent('Free quote request')+'&body='+encodeURIComponent(t)}
      });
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
