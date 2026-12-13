(()=>{
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const hasG=!!(window.gsap&&window.ScrollTrigger);
const isTouch=matchMedia('(hover:none)').matches;

/* ---------- Smooth scroll ---------- */
let lenis=null;
if(hasG)gsap.registerPlugin(ScrollTrigger);
if(hasG&&window.Lenis&&!reduce){
  lenis=new Lenis({lerp:.1,smoothWheel:true});
  lenis.on('scroll',ScrollTrigger.update);
  gsap.ticker.add(t=>lenis.raf(t*1000));
  gsap.ticker.lagSmoothing(0);
}
addEventListener('pageshow',e=>{if(e.persisted&&!location.hash){scrollTo(0,0);lenis&&lenis.scrollTo(0,{immediate:true,force:true});}});
const goTo=t=>{if(lenis)lenis.scrollTo(t,{duration:1.6});else{const el=typeof t==='string'?$(t):null;el?el.scrollIntoView({behavior:reduce?'auto':'smooth'}):scrollTo({top:0,behavior:reduce?'auto':'smooth'});}};

/* ---------- Menu ---------- */
const menuBtn=$('#menuBtn');
function closeMenu(){document.body.classList.remove('menu-open');menuBtn.setAttribute('aria-expanded','false');menuBtn.setAttribute('aria-label','Menü öffnen');lenis&&lenis.start();}
menuBtn.addEventListener('click',()=>{const o=document.body.classList.toggle('menu-open');menuBtn.setAttribute('aria-expanded',o);menuBtn.setAttribute('aria-label',o?'Menü schließen':'Menü öffnen');o?(lenis&&lenis.stop()):(lenis&&lenis.start());});
addEventListener('keydown',e=>{if(e.key==='Escape')closeMenu();});
$$('[data-scroll]').forEach(a=>a.addEventListener('click',e=>{const h=a.getAttribute('href');if(h&&h.startsWith('#')){e.preventDefault();closeMenu();goTo(h==='#top'?0:h);}}));

/* ---------- Split words ---------- */
function split(el){
  const walk=n=>[...n.childNodes].forEach(c=>{
    if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(p=>{if(!p)return;if(/^\s+$/.test(p)){f.append(p);return;}const w=document.createElement('span');w.className='w';const i=document.createElement('span');i.textContent=p;w.append(i);f.append(w);});c.replaceWith(f);}
    else if(c.nodeType===1&&c.tagName!=='BR'){if(c.tagName==='EM'){const w=document.createElement('span');w.className='w';const i=document.createElement('span');c.replaceWith(w);i.append(c);w.append(i);}else walk(c);}
  });walk(el);return $$('.w>span',el);
}

/* ---------- Fallback without GSAP / reduced motion ---------- */
if(!hasG||reduce){
  const f=$('.intro-full');f.style.visibility='visible';f.style.clipPath='none';$('.sort-final').style.opacity=1;$$('.sort-head,.sort .intro-meta').forEach(e=>e.style.opacity=0);
  $('.scan-after').style.clipPath='inset(0 0 0 0)';$('#scanLine').style.display='none';$('#tagAfter').style.opacity=1;$('#scanPct').textContent='100%';$('#scanState').textContent='Besenrein';
  initCommon();return;
}

/* ---------- Hero entrance ---------- */
/* headline + texts animate via CSS so they paint immediately (fast LCP) */
gsap.fromTo('.hero-bg img',{scale:1.25},{scale:1,duration:2.4,ease:'power3.out'});

/* ---------- Hero parallax (no pin: who we are + CTAs stay readable) ---------- */
gsap.to('.hero-bg',{yPercent:18,scale:1.08,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});
gsap.to('.hero-inner',{yPercent:-10,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});

/* ---------- Sort (former intro, now on scroll) ---------- */
(()=>{
  const tiles=$$('.sort .itile'),n=tiles.length,box=$('.sort .intro-tiles'),pin=$('.sort-pin'),sc=.38;
  const iw=()=>box.offsetWidth,ih=()=>box.offsetHeight,step=()=>Math.min(innerWidth*.9/n,iw()*.42);
  const seed=tiles.map(()=>({x:gsap.utils.random(-.95,.95),y:gsap.utils.random(-.45,.45),r:gsap.utils.random(-30,30)}));
  const finalInset=()=>{const W=pin.offsetWidth,H=pin.offsetHeight,w=iw()*sc,h=ih()*sc,cx=W/2+((n-1)/2)*step(),cy=H/2;return `inset(${cy-h/2}px ${W-(cx+w/2)}px ${H-(cy+h/2)}px ${cx-w/2}px round 6px)`;};
  gsap.timeline({scrollTrigger:{trigger:'.sort',start:'top top',end:()=>innerWidth<=900?'+=140%':'+=260%',pin:true,scrub:.8,invalidateOnRefresh:true,onUpdate:s=>{const p=s.progress;$('#count').textContent=Math.round(Math.min(1,p/.5)*100);$('#introLabel').innerHTML=p<.5?'Chaos wird <b>sortiert</b>':'Alles <b>sortiert</b>';}}})
    .fromTo(tiles,{x:i=>seed[i].x*iw(),y:i=>seed[i].y*iw(),rotation:i=>seed[i].r,scale:.6,opacity:0},{opacity:1,scale:1,duration:.12,stagger:.045,ease:'back.out(1.6)'},0)
    .to(tiles,{x:i=>(i-(n-1)/2)*step(),y:0,rotation:0,scale:sc,duration:.24,ease:'power3.inOut',stagger:.01},.45)
    .to(tiles.slice(0,-1),{opacity:0,y:-50,duration:.08,stagger:.008},.72)
    .to('.sort-head,.sort .intro-meta',{opacity:0,duration:.06},.72)
    .set('.intro-full',{visibility:'visible'},.78)
    .fromTo('.intro-full',{clipPath:finalInset},{clipPath:'inset(0px 0px 0px 0px round 0px)',duration:.14,ease:'power2.inOut',immediateRender:false},.78)
    .fromTo('.intro-full img',{scale:1.35},{scale:1,duration:.2,immediateRender:false},.78)
    .set(tiles[n-1],{opacity:0},.79)
    .fromTo('.sort-final',{opacity:0,y:40},{opacity:1,y:0,duration:.07,immediateRender:false},.92);
})();

/* ---------- Progress & nav ---------- */
gsap.to('.progress',{scaleX:1,ease:'none',scrollTrigger:{start:0,end:'max',scrub:.3}});
let lastY=0;ScrollTrigger.create({start:0,end:'max',onUpdate:s=>{const y=s.scroll();$('#nav').classList.toggle('hide',y>lastY&&y>innerHeight*1.6&&!document.body.classList.contains('menu-open'));lastY=y;$('#mbar').classList.toggle('show',y>innerHeight*.8);}});

/* ---------- Manifest scrub ---------- */
const sw=split($('#scrub'));sw.forEach(s=>s.classList.add('sw'));
gsap.fromTo(sw,{opacity:.42},{opacity:1,stagger:.1,ease:'none',scrollTrigger:{trigger:'#scrub',start:'top 80%',end:'bottom 45%',scrub:true}});
gsap.from('.manifest-foot div',{opacity:0,y:30,stagger:.12,duration:1,ease:'expo.out',scrollTrigger:{trigger:'.manifest-foot',start:'top 92%'}});

/* ---------- Split headings ---------- */
$$('.split').forEach(h=>{const w=split(h);gsap.from(w,{yPercent:115,duration:1.3,stagger:.06,ease:'expo.out',scrollTrigger:{trigger:h,start:'top 90%'}});});

/* ---------- Scan ---------- */
const steps=$$('#scanSteps li'),states=['Sichten','Tragen','Entsorgen','Besenrein'];
gsap.timeline({scrollTrigger:{trigger:'.scan',start:'top top',end:()=>innerWidth<=900?'+=110%':'+=220%',pin:true,scrub:.6,onUpdate:s=>{
  const p=s.progress,i=Math.min(3,Math.floor(p*4));
  steps.forEach((li,j)=>li.classList.toggle('on',j===i));$('#scanState').textContent=states[i];
  $('#scanPct').textContent=Math.round(Math.min(1,p/.92)*100)+'%';
}}})
  .fromTo('.scan-after',{clipPath:'inset(0% 100% 0% 0%)'},{clipPath:'inset(0% 0% 0% 0%)',ease:'none',duration:.92},0)
  .fromTo('#scanLine',{left:'0%'},{left:'100%',ease:'none',duration:.92},0)
  .fromTo('.scan-before',{scale:1.15},{scale:1,ease:'none',duration:1},0)
  .to('#scanLine',{opacity:0,duration:.06},.9)
  .to('#tagAfter',{opacity:1,duration:.06},.88);

/* ---------- Reveal blocks ---------- */
gsap.set('.rv',{opacity:0,y:70});
ScrollTrigger.batch('.rv',{start:'top 90%',onEnter:b=>gsap.to(b,{y:0,opacity:1,duration:1.2,stagger:.1,ease:'expo.out',overwrite:true})});

/* counters */
$$('.cnt').forEach(c=>{const to=+c.dataset.to;if(to<2){gsap.from(c,{scale:.3,opacity:0,duration:1.1,ease:'back.out(2)',scrollTrigger:{trigger:c,start:'top 92%'}});return;}const o={v:0};c.textContent='0';gsap.to(o,{v:to,duration:2,ease:'power3.out',scrollTrigger:{trigger:c,start:'top 92%'},onUpdate:()=>c.textContent=Math.round(o.v)});});

/* ---------- Stack cards ---------- */
const sc=$$('.scard');
if(innerWidth>900)sc.forEach((c,i)=>{if(i===sc.length-1)return;gsap.to(c,{scale:.93,filter:'brightness(.55)',ease:'none',scrollTrigger:{trigger:sc[i+1],start:'top bottom',end:'top 30%',scrub:true}});});

/* ---------- Area ---------- */
gsap.fromTo('#areaImg',{yPercent:-10,scale:1.2},{yPercent:10,scale:1,ease:'none',scrollTrigger:{trigger:'.area-img',start:'top bottom',end:'bottom top',scrub:true}});
gsap.fromTo('.area-img',{clipPath:'inset(10% 8% 10% 8% round 28px)'},{clipPath:'inset(0% 0% 0% 0% round 28px)',ease:'none',scrollTrigger:{trigger:'.area-img',start:'top bottom',end:'top 25%',scrub:true}});
gsap.from('.pin-dot',{scale:0,stagger:.2,duration:.8,ease:'back.out(3)',scrollTrigger:{trigger:'.area-img',start:'top 50%'}});

/* ---------- Contact ---------- */
gsap.fromTo('#contactBig',{scale:.7,opacity:.55},{scale:1,opacity:1,ease:'none',scrollTrigger:{trigger:'.contact',start:'top bottom',end:'top 15%',scrub:true}});

/* ---------- Footer letters ---------- */
gsap.from('#fGiant span',{yPercent:110,stagger:.05,duration:1.2,ease:'expo.out',scrollTrigger:{trigger:'#fGiant',start:'top 98%'}});

/* ---------- Velocity marquee ---------- */
$$('.vmarq').forEach((m,i)=>{
  const t=$('.vtrack',m);t.innerHTML+=t.innerHTML;let x=i%2?-t.scrollWidth/4:0;const dir=i%2?1:-1;
  gsap.ticker.add(()=>{const half=t.scrollWidth/2;x+=dir*.6;if(x<=-half)x+=half;if(x>0)x-=half;t.style.transform=`translate3d(${x}px,0,0)`;});
});

initCommon();

/* ================= common ================= */
function initCommon(){
  if(!isTouch&&!reduce){
    const c=$('.cursor'),d=$('.cursor-dot'),lab=$('span',c);let mx=innerWidth/2,my=innerHeight/2,cx=mx,cy=my;
    addEventListener('pointermove',e=>{mx=e.clientX;my=e.clientY;d.style.transform=`translate(${mx}px,${my}px)`;});
    (function loop(){cx+=(mx-cx)*.18;cy+=(my-cy)*.18;c.style.transform=`translate(${cx}px,${cy}px)`;requestAnimationFrame(loop);})();
    $$('a,button,label.chip,input[type=range]').forEach(el=>{el.addEventListener('mouseenter',()=>c.classList.add('hover'));el.addEventListener('mouseleave',()=>c.classList.remove('hover'));});
    $$('[data-cursor]').forEach(el=>{el.addEventListener('mouseenter',()=>{lab.textContent=el.dataset.cursor;c.classList.add('label');});el.addEventListener('mouseleave',()=>c.classList.remove('label'));});
  }
  $$('.tile').forEach(t=>t.addEventListener('pointermove',e=>{const r=t.getBoundingClientRect();t.style.setProperty('--mx',(e.clientX-r.left)+'px');t.style.setProperty('--my',(e.clientY-r.top)+'px');}));
  $$('.qa').forEach(q=>{const b=$('button',q),a=$('.ans',q);if(q.classList.contains('open'))a.style.height='auto';
    b.addEventListener('click',()=>{const open=q.classList.toggle('open');b.setAttribute('aria-expanded',open);
      if(open){a.style.height=a.scrollHeight+'px';a.addEventListener('transitionend',()=>{if(q.classList.contains('open'))a.style.height='auto';},{once:true});}
      else{a.style.height=a.scrollHeight+'px';requestAnimationFrame(()=>requestAnimationFrame(()=>a.style.height='0px'));}
      setTimeout(()=>window.ScrollTrigger&&ScrollTrigger.refresh(),650);
    });});
  const qm=$('#qm'),out=$('#qmOut'),price=$('#price'),mini=$('#priceMini');let sl=0,sh=0;const fmt=n=>n.toLocaleString('de-DE');
  const calc=()=>{const a=+qm.value,ty=+$('[name=type]:checked').value,f=+$('[name=fill]:checked').value,fl=+$('[name=floor]:checked').value;
    const base=(a*24+150)*ty*f*fl,lo=Math.round(base*.88/50)*50,hi=Math.round(base*1.18/50)*50;
    out.textContent=a+' m²';qm.style.setProperty('--fill',((a-10)/240*100)+'%');
    mini.textContent=fmt(lo)+' – '+fmt(hi)+' €';if(reduce){price.textContent=fmt(lo)+' – '+fmt(hi)+' €';return;}
    const a0=sl,b0=sh,t0=performance.now();const st=t=>{const k=Math.min(1,(t-t0)/500),e=1-Math.pow(1-k,3);sl=Math.round((a0+(lo-a0)*e)/10)*10;sh=Math.round((b0+(hi-b0)*e)/10)*10;price.textContent=fmt(sl)+' – '+fmt(sh)+' €';if(k<1)requestAnimationFrame(st);};requestAnimationFrame(st);};
  $$('#preise input').forEach(i=>i.addEventListener('input',calc));calc();
  const f=$('#cf');
  const valid=()=>{let ok=true;['#n','#t'].forEach(s=>{const i=$(s);const bad=!i.value.trim();i.parentElement.classList.toggle('err',bad);if(bad&&ok){i.focus();ok=false;}});return ok;};
  const msg=()=>['Hallo RatzFatz, ich interessiere mich für eine kostenlose Besichtigung.','','Name: '+$('#n').value.trim(),'Telefon: '+$('#t').value.trim(),'Art: '+$('#a').value,'Ort: '+($('#o').value.trim()||'-'),'Nachricht: '+($('#m').value.trim()||'-')].join('\n');
  const done=()=>{f.classList.add('sent');window.ScrollTrigger&&ScrollTrigger.refresh();};
  f.addEventListener('submit',e=>{e.preventDefault();if(!valid())return;window.open('https://wa.me/4915751185235?text='+encodeURIComponent(msg()),'_blank','noopener');done();});
  $('#cfMail').addEventListener('click',e=>{e.preventDefault();if(!valid())return;location.href='mailto:info@ratzfatze.de?subject='+encodeURIComponent('Anfrage Besichtigung – '+$('#n').value.trim())+'&body='+encodeURIComponent(msg());done();});
  if(!hasG||reduce)addEventListener('scroll',()=>$('#mbar').classList.toggle('show',scrollY>innerHeight*.8),{passive:true});
  window.ScrollTrigger&&ScrollTrigger.refresh();
}
})();
