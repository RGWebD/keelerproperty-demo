/* The Keeler Property · RGWebD demo · no libraries */
(()=>{
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const root=document.documentElement;
/* intro: barn doors */
const doors=$('#doors');
if(doors){
  let seen=false;try{seen=sessionStorage.getItem('kpDoors')}catch(e){}
  if(RM||seen){doors.remove()}else{
    try{sessionStorage.setItem('kpDoors','1')}catch(e){}
    doors.hidden=false;doors.removeAttribute('aria-hidden');document.body.style.overflow='hidden';
    let done=false;const end=()=>{if(done)return;done=true;doors.classList.add('open');setTimeout(()=>doors.classList.add('fade'),900);setTimeout(()=>{doors.remove();document.body.style.overflow=''},1400)};
    const t1=setTimeout(end,900);
    const skip=()=>{clearTimeout(t1);end()};
    doors.addEventListener('click',skip);addEventListener('keydown',skip,{once:true});
  }
}
/* nav */
const nav=$('.nav');
const onScroll=()=>{const y=scrollY;if(nav&&!nav.classList.contains('is-inner'))nav.classList.toggle('is-solid',y>60);
  const h=root.scrollHeight-innerHeight;const p=h>0?Math.min(1,y/h):0;lightUp(p);
  const mb=$('.mbar');if(mb)mb.classList.toggle('show',y>500);tlUpd();};
/* burger */
const bg=$('.burger'),mm=$('#mmenu');
if(bg&&mm){const set=o=>{bg.setAttribute('aria-expanded',o);mm.hidden=!o;document.body.style.overflow=o?'hidden':'';nav.classList.toggle('menu-open',o);if(o)nav.classList.add('is-solid')};
  bg.addEventListener('click',()=>set(bg.getAttribute('aria-expanded')!=='true'));
  addEventListener('keydown',e=>{if(e.key==='Escape'&&bg.getAttribute('aria-expanded')==='true'){set(false);bg.focus()}});
  $$('a',mm).forEach(a=>a.addEventListener('click',()=>set(false)));}
/* string lights meter */
const L=$('.lights svg');let bulbs=[];
if(L){const W=1440,N=36,ns='http://www.w3.org/2000/svg';let d='M0 4';
  for(let i=0;i<N;i++){const x0=i*W/N,x1=(i+1)*W/N;d+=` Q${(x0+x1)/2} 16 ${x1} 4`;}
  const p=document.createElementNS(ns,'path');p.setAttribute('d',d);p.setAttribute('class','wire');L.appendChild(p);
  for(let i=0;i<N;i++){const x=(i+.5)*W/N;const c=document.createElementNS(ns,'ellipse');c.setAttribute('cx',x);c.setAttribute('cy',14);c.setAttribute('rx',3.2);c.setAttribute('ry',4.6);c.setAttribute('class','b');L.appendChild(c);bulbs.push(c)}}
function lightUp(p){const n=Math.round(p*bulbs.length);bulbs.forEach((b,i)=>b.classList.toggle('on',i<n||(i===0)))}
/* split words */
$$('.split').forEach(el=>{const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const parts=c.textContent.split(/(\s+)/);const f=document.createDocumentFragment();parts.forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.appendChild(document.createTextNode(t))}else{const w=document.createElement('span');w.className='w';const s=document.createElement('span');s.textContent=t;w.appendChild(s);f.appendChild(w)}});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('sr'))walk(c)})};walk(el);
  $$('.w>span',el).forEach((s,i)=>s.style.transitionDelay=Math.min(i*45,700)+'ms')});
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');if(e.target.classList.contains('odo'))runOdo(e.target);io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r],.split,.odo').forEach(el=>{if(RM){el.classList.add('in')}io.observe(el)});
/* odometers */
$$('.odo').forEach(o=>{const v=o.dataset.v;o.setAttribute('aria-hidden','true');o.innerHTML='';[...v].forEach(ch=>{if(/\d/.test(ch)){const c=document.createElement('span');c.className='col';const s=document.createElement('span');for(let d=0;d<10;d++){const i=document.createElement('i');i.textContent=d;s.appendChild(i)}c.appendChild(s);c.dataset.d=ch;o.appendChild(c);if(RM)s.style.transform=`translateY(-${ch*1.2}em)`}else{const f=document.createElement('span');f.className='fx';f.textContent=ch;o.appendChild(f)}})});
function runOdo(o){$$('.col',o).forEach((c,i)=>{const s=c.firstChild;s.style.transitionDelay=(i*120)+'ms';s.style.transform=`translateY(-${c.dataset.d*1.2}em)`})}
/* portal carousel */
$$('.portal').forEach(pt=>{const im=$$('.portal__open img',pt),cap=$('.portal__cap',pt),no=$('.portal__no',pt);let k=0,tm=null,hold=false;
  const show=n=>{k=(n+im.length)%im.length;im.forEach((m,i)=>{if(i===k){m.loading='eager'}m.classList.toggle('on',i===k)});cap.textContent=im[k].dataset.cap;no.textContent=`No. ${k+1} of ${im.length}`;if(im[k+1])im[k+1].loading='eager'};
  $('.pbtn.pv',pt).addEventListener('click',()=>{show(k-1);stop()});$('.pbtn.nx',pt).addEventListener('click',()=>{show(k+1);stop()});
  const play=()=>{if(RM||tm||hold)return;tm=setInterval(()=>{if(!document.hidden)show(k+1)},5200)};const stop=()=>{clearInterval(tm);tm=null};
  pt.addEventListener('mouseenter',()=>{hold=true;stop()});pt.addEventListener('mouseleave',()=>{hold=false;play()});
  pt.addEventListener('focusin',()=>{hold=true;stop()});pt.addEventListener('focusout',()=>{hold=false;play()});
  new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting?play():stop())).observe(pt);
  setTimeout(()=>im.forEach(m=>m.loading='eager'),1500);});
/* segmented toggles (ready / dressed) */
$$('.dress').forEach(d=>{const bs=$$('.seg button',d),im=$$('.dress__stage img',d),cap=$('.dress__cap',d);
  bs.forEach((b,i)=>b.addEventListener('click',()=>{bs.forEach((x,j)=>x.setAttribute('aria-pressed',j===i));im.forEach((m,j)=>{if(j===i)m.loading='eager';m.classList.toggle('on',j===i)});cap.textContent=b.dataset.cap}))});
/* tabs */
$$('[role=tablist]').forEach(tl=>{const tabs=$$('[role=tab]',tl);const sel=(t,f)=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;const p=document.getElementById(x.getAttribute('aria-controls'));if(p){p.hidden=!on;if(on)$$('img',p).forEach(i=>i.loading='eager')}});if(f)t.focus();tl.dispatchEvent(new CustomEvent('tabchange',{detail:t}))};
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{let n=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')n=(i+1)%tabs.length;if(e.key==='ArrowLeft'||e.key==='ArrowUp')n=(i-1+tabs.length)%tabs.length;if(e.key==='Home')n=0;if(e.key==='End')n=tabs.length-1;if(n!==null){e.preventDefault();sel(tabs[n],true)}})})});
/* 360 walk-through */
$$('.pano').forEach(pn=>{const st=$('.pano__strip',pn),lb=$('.pano__lb',pn);let x=0,w=0,drag=false,sx=0,sx0=0,vis=false,last=0;
  const load=(src,label,alt)=>{st.innerHTML='';for(let i=0;i<2;i++){const m=new Image();m.src=src;m.alt=i?'':alt;if(i)m.setAttribute('aria-hidden','true');m.decoding='async';st.appendChild(m);m.onload=()=>{w=st.firstChild.getBoundingClientRect().width}}lb.textContent=label;pn.setAttribute('aria-label',alt+' — drag or use arrow keys to look around');x=0;apply()};
  const apply=()=>{if(w){x=((x%w)+w)%w;}st.style.transform=`translate3d(${-x}px,0,0)`};
  pn.addEventListener('pointerdown',e=>{drag=true;sx=e.clientX;sx0=x;pn.classList.add('drag');pn.setPointerCapture(e.pointerId)});
  pn.addEventListener('pointermove',e=>{if(!drag)return;x=sx0-(e.clientX-sx)*1.2;apply()});
  const up=()=>{drag=false;pn.classList.remove('drag')};pn.addEventListener('pointerup',up);pn.addEventListener('pointercancel',up);
  pn.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){x+=120;apply();e.preventDefault()}if(e.key==='ArrowLeft'){x-=120;apply();e.preventDefault()}});
  new IntersectionObserver(es=>es.forEach(e=>vis=e.isIntersecting)).observe(pn);
  const tick=t=>{if(vis&&!drag&&!RM&&!pn.matches(':hover')&&w){x+=Math.min(32,(t-last))*0.025;apply()}last=t;requestAnimationFrame(tick)};requestAnimationFrame(tick);
  const tl=document.getElementById(pn.dataset.tabs);
  const fromTab=t=>load(t.dataset.src,t.dataset.label,t.dataset.alt);
  if(tl){tl.addEventListener('tabchange',e=>fromTab(e.detail));fromTab($('[aria-selected=true]',tl))}
  addEventListener('resize',()=>{if(st.firstChild)w=st.firstChild.getBoundingClientRect().width});});
/* plank timeline */
const tls=$$('.tl');
function tlUpd(){tls.forEach(t=>{const r=t.getBoundingClientRect();const q=Math.max(0,Math.min(1,(innerHeight*.6-r.top)/r.height));t.style.setProperty('--q',q.toFixed(3));$$('.tl__s',t).forEach(s=>{if(s.getBoundingClientRect().top<innerHeight*.66)s.classList.add('on')})})}
if(RM)$$('.tl__s').forEach(s=>s.classList.add('on'));
/* price builder */
const bd=$('#builder');
if(bd){const fmt=n=>'$'+Math.round(n).toLocaleString('en-US');const ins=$$('input[type=checkbox]',bd);
  const upd=()=>{let lo=0,hi=0,parts=[];ins.forEach(i=>{const row=$(`.rline[data-k="${i.value}"]`,bd);row.classList.toggle('off',!i.checked);if(i.checked){lo+=+i.dataset.lo;hi+=+i.dataset.hi;parts.push(i.dataset.name)}});
    $('#rtot',bd).textContent=lo===hi?fmt(lo):`${fmt(lo)} – ${fmt(hi)}`;$('#rdep',bd).textContent=lo?`One-third reserves your date: about ${lo===hi?fmt(lo/3):fmt(lo/3)+' – '+fmt(hi/3)}. The balance is due 30 days before your event.`:'';
    const est=lo===hi?fmt(lo):`${fmt(lo)}–${fmt(hi)}`;$('#rsend',bd).href=`visit.html?est=${encodeURIComponent(parts.join(' + ')+' ('+est+')')}#inquire`};
  ins.forEach(i=>i.addEventListener('change',upd));upd();}
/* inquiry form -> mailto */
const fm=$('#inq');
if(fm){const q=new URLSearchParams(location.search);const msg=fm.elements.msg;
  if(q.get('est'))msg.value=`We're interested in: ${q.get('est')}.\n\n`;
  if(q.get('type')){const s=fm.elements.type;[...s.options].forEach(o=>{if(o.value===q.get('type'))s.value=o.value})}
  fm.addEventListener('submit',e=>{e.preventDefault();if(!fm.reportValidity())return;const f=new FormData(fm);
    const sp=f.getAll('space').join(', ');
    const lines=[`Name(s): ${f.get('name')}`,`Email: ${f.get('email')}`,`Phone: ${f.get('phone')||''}`,`Event: ${f.get('type')}`,`Date: ${f.get('date')||'not set yet'}${f.get('flex')?' (flexible)':''}`,`Guests: ${f.get('guests')}`,sp?`Spaces we love: ${sp}`:'',`I'd like to: ${f.get('want')}`,'',f.get('msg')||''].filter(x=>x!=='');
    const sub=`${f.get('want')==='Book a tour'?'Tour request':'Event inquiry'}: ${f.get('type')} – ${f.get('name')}`;
    location.href=`mailto:${fm.dataset.to}?subject=${encodeURIComponent(sub)}&body=${encodeURIComponent(lines.join('\n'))}`;
    $('#inqdone').hidden=false;});}
/* gallery filter + lightbox */
const gal=$('.gal');
if(gal){$$('.chips [data-f]').forEach(c=>c.addEventListener('click',()=>{$$('.chips [data-f]').forEach(x=>x.setAttribute('aria-pressed',x===c));const f=c.dataset.f;$$('figure',gal).forEach(fg=>fg.classList.toggle('hide',f!=='all'&&!fg.dataset.cat.split(' ').includes(f)))}));}
const lb=$('.tlb');
if(lb){let list=[],k=0,last=null;const im=$('img',lb),cp=$('figcaption',lb);
  const show=n=>{k=(n+list.length)%list.length;const b=list[k];im.src=b.dataset.full;im.alt=b.dataset.alt;cp.textContent=b.dataset.alt;im.style.maxWidth='';im.onload=()=>{im.style.maxWidth=Math.min(im.naturalWidth,innerWidth*.94)+'px'}};
  const open=b=>{const scope=b.closest('[data-lbscope]')||document;list=$$('[data-full]',scope).filter(x=>!x.closest('.hide'));last=b;show(list.indexOf(b));lb.hidden=false;document.body.style.overflow='hidden';$('.x',lb).focus()};
  const close=()=>{lb.hidden=true;document.body.style.overflow='';im.removeAttribute('src');last&&last.focus()};
  $$('[data-full]').forEach(b=>b.addEventListener('click',()=>open(b)));
  $('.x',lb).addEventListener('click',close);$('.pv',lb).addEventListener('click',()=>show(k-1));$('.nx',lb).addEventListener('click',()=>show(k+1));
  lb.addEventListener('click',e=>{if(e.target===lb)close()});
  addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')show(k+1);if(e.key==='ArrowLeft')show(k-1);
    if(e.key==='Tab'){const f=$$('button',lb);const i=f.indexOf(document.activeElement);if(e.shiftKey&&i<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&i===f.length-1){e.preventDefault();f[0].focus()}}});
  let tx=0;lb.addEventListener('touchstart',e=>tx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>50)show(k+(d<0?1:-1))});}
/* fireflies over the lake */
$$('.cta canvas').forEach(cv=>{const ctx=cv.getContext('2d');let W,H,ps=[],vis=false,raf;const dpr=Math.min(2,devicePixelRatio||1);
  const size=()=>{W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);const n=Math.min(90,Math.round(W*H/16000));ps=Array.from({length:n},()=>({x:Math.random()*W,y:H*.35+Math.random()*H*.65,a:Math.random()*6.28,s:.15+Math.random()*.35,p:Math.random()*6.28,r:1+Math.random()*1.8}))};
  const draw=t=>{ctx.clearRect(0,0,W,H);ctx.globalCompositeOperation='lighter';ps.forEach(f=>{if(!RM){f.a+=(Math.random()-.5)*.25;f.x+=Math.cos(f.a)*f.s;f.y+=Math.sin(f.a)*f.s*.6;if(f.x<0)f.x=W;if(f.x>W)f.x=0;if(f.y<H*.25)f.y=H;if(f.y>H)f.y=H*.3}
    const g=.35+.65*Math.max(0,Math.sin(t/900+f.p));const gr=ctx.createRadialGradient(f.x,f.y,0,f.x,f.y,f.r*7);gr.addColorStop(0,`rgba(255,236,150,${.9*g})`);gr.addColorStop(.25,`rgba(240,210,90,${.35*g})`);gr.addColorStop(1,'rgba(240,210,90,0)');ctx.fillStyle=gr;ctx.beginPath();ctx.arc(f.x,f.y,f.r*7,0,6.28);ctx.fill()});
    if(vis&&!RM)raf=requestAnimationFrame(draw)};
  size();addEventListener('resize',size);
  new IntersectionObserver(es=>es.forEach(e=>{vis=e.isIntersecting;cancelAnimationFrame(raf);if(vis||RM)raf=requestAnimationFrame(draw)})).observe(cv);});
/* drag-scroll strip */
$$('.strip').forEach(s=>{let d=false,x0=0,s0=0;s.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;d=true;x0=e.clientX;s0=s.scrollLeft;s.style.scrollSnapType='none'});addEventListener('pointerup',()=>{d=false;s.style.scrollSnapType=''});s.addEventListener('pointermove',e=>{if(d){s.scrollLeft=s0-(e.clientX-x0)}})});
/* demo pill */
const dm=$('.demo');if(dm){try{if(sessionStorage.getItem('kpDemo'))dm.remove()}catch(e){}const b=$('button',dm);b&&b.addEventListener('click',()=>{dm.remove();try{sessionStorage.setItem('kpDemo','1')}catch(e){}})}
/* easter egg: type "ido" */
let buf='';addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea,select'))return;buf=(buf+(e.key||'').toLowerCase()).slice(-3);if(buf==='ido'){buf='';const tag=document.createElement('div');tag.className='egg';tag.textContent='Just married!';tag.setAttribute('role','status');document.body.appendChild(tag);
  if(!RM)for(let i=0;i<60;i++){const p=document.createElement('i');p.className='petal';p.style.left=Math.random()*100+'vw';p.style.setProperty('--dx',(Math.random()*160-80)+'px');p.style.setProperty('--r',(Math.random()*720)+'deg');p.style.animationDuration=(2.8+Math.random()*2.4)+'s';p.style.animationDelay=(Math.random()*.8)+'s';document.body.appendChild(p);setTimeout(()=>p.remove(),6500)}
  setTimeout(()=>tag.remove(),3200)}});
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);onScroll();
})();
