(() => {
 const id=window.SOTAY_CONFIG?.ga4 || '';
 const key='svj_analytics';
 const form=document.querySelector('#analytics-choice');
 if (!/^G-[A-Z0-9]{4,}$/.test(id) || !form) return;
 let consent='';
 try {consent=localStorage.getItem(key)||'';} catch {return;}
 let enabled=false;
 const allow=form.querySelector('button[data-mode="yes"]');
 const revoke=form.querySelector('button[data-mode="no"]');
 form.hidden=false;
 function update(){allow.hidden=consent==='yes'; form.querySelector('span').textContent=consent==='yes'?'Đo lượt dùng đang bật.':consent==='no'?'Đo lượt dùng đang tắt.':'Cho phép đo lượt dùng bằng Google Analytics?';}
 function start(){
  if(enabled)return;enabled=true;
  window.dataLayer=window.dataLayer||[];function gtag(){window.dataLayer.push(arguments)}
  window['ga-disable-'+id]=false;
  gtag('js',new Date());gtag('config',id,{send_page_view:false,allow_google_signals:false,allow_ad_personalization_signals:false});
  gtag('event','page_view',{page_location:location.origin+location.pathname,page_referrer:''});
  window.sotayMeasure=(event,tool)=>{if(consent==='yes'&&event==='calculator_complete'&&['nenkin','dependent'].includes(tool))gtag('event',event,{tool_name:tool});};
  const script=document.createElement('script');script.async=true;script.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(id);document.head.append(script);
 }
 form.addEventListener('click',ev=>{const mode=ev.target.closest('button')?.dataset.mode;if(!mode)return;try{localStorage.setItem(key,mode);}catch{return;}consent=mode;if(mode==='yes')start();else{window['ga-disable-'+id]=true;location.reload();}update();});
 if(consent==='yes')start();update();
})();
