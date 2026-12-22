const S=document.getElementById('s'),D=window.DATA,tl=gsap.timeline({paused:true});
const n=s=>s.toLowerCase().replace(/^[.,¿?¡!:«»"]+|[.,¿?¡!:«»"]+$/g,'');
function W(k,occ=1,p){let c=0;for(const w of D.words){if(p&&w.p!==p)continue;if(n(w.w).startsWith(k)&&++c===occ)return w.t}throw Error('no está '+k)}
function el(h,css='',par=S){const d=document.createElement('div');d.innerHTML=h.trim();const e=d.firstElementChild;if(css)e.style.cssText+=';'+css;par.appendChild(e);return e}
const box=(cls,css,html='',par=S)=>el(`<div class="${cls}">${html}</div>`,css,par);
const NS='http://www.w3.org/2000/svg';
function svg(css='left:0;top:0'){return el(`<svg class="abs" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>`,css)}
function sh(sv,tag,at){const e=document.createElementNS(NS,tag);for(const k in at)e.setAttribute(k,at[k]);sv.appendChild(e);return e}
const pop=(e,t,o={})=>tl.fromTo(e,{scale:.6,autoAlpha:0,y:o.y??30},{scale:1,autoAlpha:1,y:0,duration:o.d??.42,ease:o.e??'back.out(1.7)'},Math.max(0,t));
const out=(e,t,o={})=>tl.to(e,{autoAlpha:0,scale:o.s??.9,y:o.y??-20,duration:o.d??.25,ease:'power2.in'},t);
const SF=[];const son=(n,t,v=.3)=>SF.push([{exito:'cristal',pop:'hueco'}[n]||n,+t.toFixed(3),v]);
// cable con enchufe: sale de (x0,y0) y se enchufa en (x1,y1)
function cable(sv,x0,y0,x1,y1,t,dur=.8,col='#e8202e',an=17){
 const c={x:x0,y:y0,k:0,a:0},g=sh(sv,'g',{});
 const so=sh(g,'path',{fill:'none',stroke:'rgba(20,0,0,.22)','stroke-width':an+4,'stroke-linecap':'round',transform:'translate(0,10)'});
 const p=sh(g,'path',{fill:'none',stroke:col,'stroke-width':an,'stroke-linecap':'round'}),b=sh(g,'path',{fill:'none',stroke:'rgba(255,255,255,.45)','stroke-width':an*.22,'stroke-linecap':'round',transform:'translate(-3,-2)'});
 const pl=sh(g,'g',{});pl.innerHTML=`<rect x="-24" y="-46" width="48" height="50" rx="12" fill="${col}"/><rect x="-24" y="-46" width="14" height="50" rx="7" fill="rgba(255,255,255,.28)"/><rect x="-15" y="4" width="8" height="24" rx="3" fill="#c9cfdb"/><rect x="7" y="4" width="8" height="24" rx="3" fill="#c9cfdb"/>`;
 g.style.opacity=0;
 const up=()=>{const dx=c.x-x0,dy=c.y-46-y0,d=`M${x0} ${y0} C ${x0+c.k} ${y0+dy*.55+60}, ${c.x+c.k*.6} ${c.y-46-Math.max(60,dy*.5)}, ${c.x} ${c.y-44}`;[so,p,b].forEach(q=>q.setAttribute('d',d));pl.setAttribute('transform',`translate(${c.x},${c.y}) rotate(${c.a})`)};up();
 tl.set(g,{opacity:1},t);
 tl.fromTo(c,{x:x0,y:y0+40,k:0,a:0},{x:x1-70,y:y1-95,k:130,a:-14,duration:dur*.62,ease:'power2.out',onUpdate:up},t);
 tl.to(c,{x:x1,y:y1-60,a:0,k:90,duration:dur*.2,ease:'power1.inOut',onUpdate:up},t+dur*.62);
 tl.to(c,{y:y1,k:110,duration:dur*.18,ease:'power4.in',onUpdate:up},t+dur*.82);
 tl.to(c,{k:70,duration:.5,ease:'elastic.out(1.2,.35)',onUpdate:up},t+dur);
 const f=[];for(let i=0;i<9;i++){const a=Math.PI*(1+i/8),r=sh(sv,'line',{x1:x1+Math.cos(a)*44,y1:y1+Math.sin(a)*34,x2:x1+Math.cos(a)*84,y2:y1+Math.sin(a)*68,stroke:'#ffc91f','stroke-width':9,'stroke-linecap':'round'});r.style.opacity=0;f.push(r)}
 tl.set(f,{opacity:1},t+dur);tl.to(f,{opacity:0,duration:.35,ease:'power2.in'},t+dur+.02);son('aire',t,.16);son('clic',t+dur,.55);
 return{p,pulso(t,d=.45){const q=sh(sv,'circle',{r:13,fill:'#fff',stroke:'#ffc91f','stroke-width':7});q.style.opacity=0;const o={v:0};tl.set(q,{opacity:1},t);tl.to(o,{v:1,duration:d,ease:'none',onUpdate(){const L=p.getTotalLength(),z=p.getPointAtLength(L*o.v);q.setAttribute('cx',z.x);q.setAttribute('cy',z.y)}},t);tl.set(q,{opacity:0},t+d)}}}
window.fin=()=>{tl.pause(0);window.SONIDOS=SF};window.irA=t=>{tl.time(0,true);tl.time(t)};
const OK=(s=52,c='#13a354')=>`<svg width="${s}" height="${s}" viewBox="0 0 52 52"><circle cx="26" cy="26" r="25" fill="${c}"/><path d="M15 27l8 8 15-17" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const NO=(s=52)=>`<svg width="${s}" height="${s}" viewBox="0 0 52 52"><circle cx="26" cy="26" r="25" fill="#e23b41"/><path d="M17 17l18 18M35 17L17 35" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>`;
const WA=(s=60)=>`<svg width="${s}" height="${s}" viewBox="0 0 24 24"><rect width="24" height="24" rx="6" fill="#25d366"/><path d="M12 5a7 7 0 0 0-6 10.500L5 19l3.600-1A7 7 0 1 0 12 5z" fill="none" stroke="#fff" stroke-width="1.600"/><path d="M9.300 8.800c-.8 2.300 3.300 6.300 5.600 5.500l.7-1.400-1.900-1-.8.8c-.9-.3-1.700-1.100-2-2l.8-.8-1-1.900z" fill="#fff"/></svg>`;
let PID=0;const desde=(e,t)=>{tl.set(e,{autoAlpha:0},0);tl.set(e,{autoAlpha:1},t)};
const persona=(c1,c2,piel='#f2c6a2')=>(PID++,`<svg width="100%" height="100%" viewBox="0 0 100 100"><circle cx="50" cy="50" r="50" fill="${c1}"/><clipPath id="PK"><circle cx="50" cy="50" r="50"/></clipPath><g clip-path="url(#PK)">${c1!="#cfe3ff"?`<path d="M27 46c-4-34 50-34 46 0l3 30q-26 10-52 0z" fill="#4a2c1c"/>`:""}<ellipse cx="50" cy="100" rx="38" ry="32" fill="${c2}"/><rect x="42" y="56" width="16" height="18" fill="${piel}"/><circle cx="50" cy="44" r="19" fill="${piel}"/><path d="M29 44c-2-24 44-26 42 0-3-9-9-12-15-12-9 3-20 1-27 12z" fill="#33241c"/></g></svg>`.replaceAll("PK","k"+PID));
