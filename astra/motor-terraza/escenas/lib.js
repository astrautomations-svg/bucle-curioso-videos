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
const Pz=(i)=>{const q=D.piezas.filter(p=>p[0]==i);return[q[0][1],q[q.length-1][2]]};
const capa=(a,b)=>{const g=box('abs','left:0;top:0;width:1080px;height:1920px');tl.set(g,{autoAlpha:0},0);tl.set(g,{autoAlpha:1},a);if(b)tl.set(g,{autoAlpha:0},b);return g};
let N8I=0;function N8(k,N,tit,css,cw,ch,c0,par=S){const id='cam'+(++N8I),w=box('win',css+`;width:${cw}px;height:${ch}px`,`<div class=bar style="height:62px;font-size:27px"><i></i><i></i><i></i>n8n · ${tit}</div><div class=abs style="left:0;top:62px;width:${cw}px;height:${ch-62}px;overflow:hidden;background:#fbfbfc"><div class=abs id=${id} style="left:0;top:0;width:1240px;height:900px;transform-origin:0 0"></div></div>`,par);
 const q=document.getElementById(id),F=[...Array(N).keys()].map(i=>el(`<img class=abs src=n8n_${k}_0${i}.png style="left:0;top:0;width:1240px;height:900px">`,'',q)),cam={...c0},up=()=>gsap.set(q,{x:cw/2-cam.x*cam.z,y:(ch-62)/2-cam.y*cam.z,scale:cam.z});up();F.forEach((f,i)=>tl.set(f,{autoAlpha:i?0:1},0));
 return{w,paso:(i,t)=>{tl.set(F[i],{autoAlpha:1,zIndex:i},t)},ir:(o,t,d=.8)=>tl.to(cam,{...o,duration:d,ease:'power2.inOut',onUpdate:up},t)}}
const movilG=(x,y,w,h,cab,par=S,fondo='#efe7dd')=>{const e=box('abs',`left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:#11151f;border-radius:${w*.13}px;padding:${w*.035}px;box-shadow:0 34px 80px rgba(0,0,0,.45)`,`<div class=pan style="width:100%;height:100%;background:${fondo};border-radius:${w*.1}px;overflow:hidden;position:relative">${cab||''}</div>`,par);e.p=e.querySelector('.pan');return e};
const cabWA=(n,h=112)=>`<div style="height:${h}px;background:#0b7a63;color:#fff;font-weight:800;font-size:36px;display:flex;align-items:center;gap:14px;padding:${h*.28}px 24px 0">${WA(50)}${n}</div>`;
const camisa=(c,d='rgba(0,0,0,.16)',s=300)=>`<svg width="${s}" height="${s}" viewBox="0 0 120 120"><path d="M42 14L14 28l-8 30 18 6 4-12v54q32 8 64 0V52l4 12 18-6-8-30-28-14q-18 16-36 0z" fill="${c}"/><path d="M42 14q18 22 36 0l-6 14-12 8-12-8z" fill="#fff" opacity=".85"/><path d="M60 36v72M28 52l6-14M92 52l-6-14" stroke="${d}" stroke-width="2.500" fill="none"/>${[46,60,74,88].map(y=>`<circle cx="60" cy="${y}" r="2.200" fill="${d}"/>`).join('')}</svg>`;
const PDF=(n,w=190,h=240)=>`<div style="position:relative;width:${w}px;height:${h}px;background:#fff;border-radius:16px;box-shadow:0 16px 36px rgba(8,20,60,.28);padding:22px 18px"><div style="width:${w*.42}px;height:40px;background:#e23b41;color:#fff;font-weight:900;font-size:23px;border-radius:8px;text-align:center;line-height:40px">PDF</div>${[1,.85,.95,.6].map(q=>`<div style="margin-top:15px;height:10px;border-radius:9px;background:#dfe5f0;width:${q*100}%"></div>`).join('')}<div style="position:absolute;left:0;right:0;bottom:14px;text-align:center;font-weight:800;font-size:21px">${n}</div></div>`;
const reloj=(s,h,m)=>`<svg width="${s}" height="${s}" viewBox="0 0 200 200"><circle cx=100 cy=100 r=96 fill="#fff"/><circle cx=100 cy=100 r=96 fill=none stroke="#11203f" stroke-width=9 />${[...Array(12).keys()].map(i=>`<path d="M100 16v${i%3?9:17}" stroke="#11203f" stroke-width="${i%3?4:7}" transform="rotate(${i*30} 100 100)"/>`).join('')}<g class=ho><path d="M100 104V56" stroke="#11203f" stroke-width=10 stroke-linecap=round /></g><g class=mi><path d="M100 104V32" stroke="#0b4dea" stroke-width=7 stroke-linecap=round /></g><circle cx=100 cy=100 r=8 fill="#e8202e"/></svg>`;
const candado=(s,ab)=>`<svg width="${s}" height="${s}" viewBox="0 0 100 100"><path class=arco d="M32 48V34a18 18 0 0 1 36 0v14" fill=none stroke="#ffc91f" stroke-width=10 stroke-linecap=round /><rect x=20 y=46 width=60 height=44 rx=10 fill="#ffc91f"/><circle cx=50 cy=64 r=6 fill="#4a3500"/><path d="M50 66v12" stroke="#4a3500" stroke-width=5 stroke-linecap=round /></svg>`;
const sello=(t,c,css,par)=>box('abs',`padding:14px 30px;border:10px solid ${c};border-radius:22px;color:${c};background:rgba(255,255,255,.94);font-weight:900;font-size:64px;letter-spacing:1px;white-space:nowrap;`+css,t,par);
const estampa=(e,t,r=-9)=>{tl.fromTo(e,{scale:2.5,autoAlpha:0,rotation:r+6},{scale:1,autoAlpha:1,rotation:r,duration:.2,ease:'power4.in'},t);son('golpe',t+.18,.3)};
const mal=(e,t)=>tl.fromTo(e,{x:-9},{x:9,duration:.045,yoyo:true,repeat:7,immediateRender:false},t);
