const g0=W('clínica',1,'c')-.15;
// programa de citas genérico
const crm=box('win','left:70px;top:220px;width:940px;height:530px',`<div class=bar><i></i><i></i><i></i>Programa de citas</div><div class=abs style="left:0;top:58px;bottom:0;width:86px;background:#24304d"></div>`);
['M4 6h16v14H4zM4 10h16','M12 4a4 4 0 1 1 0 8 4 4 0 0 1 0-8M4 21c0-9 16-9 16 0','M5 4h14v16H5zM8 9h8M8 13h8','M5 20V9M12 20V4M19 20v-7'].forEach((d,i)=>el(`<svg class=abs width=44 height=44 viewBox="0 0 24 24" fill=none stroke="${i?'#8fa0c8':'#fff'}" stroke-width=2 style="left:21px;top:${92+i*76}px"><path d="${d}"/></svg>`,'',crm));
const C=['#ffd6d9','#cfe3ff','#d3f5dc','#ffe9bd','#e6dbff'],T2=['#a3222c','#0a49b8','#0d7439','#8a5a00','#5a35b0'];
function rejilla(par,x0,y0,cw,rh,rows){['Lun','Mar','Mié','Jue','Vie'].forEach((d,i)=>box('abs',`left:${x0+i*cw}px;top:${y0}px;width:${cw}px;text-align:center;font-weight:800;font-size:25px;color:#63708f`,d,par));for(let i=0;i<=rows;i++)box('abs',`left:${x0}px;top:${y0+42+i*rh}px;width:${cw*5}px;height:2px;background:#e8ecf4`,'',par)}
const cita=(par,x0,y0,cw,rh,d,f,n,c,h=1)=>box('abs',`left:${x0+d*cw+6}px;top:${y0+46+f*rh}px;width:${cw-12}px;height:${rh*h-8}px;border-radius:12px;background:${C[c]};color:${T2[c]};font-weight:800;font-size:21.5px;letter-spacing:-.3px;padding:10px 8px;border-left:7px solid ${T2[c]};overflow:hidden;white-space:nowrap`,n,par);
const L=[[0,0,'09:00 Ana',1],[1,1,'10:00 Luis',2],[2,0,'09:00 Eva',3],[3,2,'11:00 Raúl',0],[4,1,'10:00 Marta',4],[0,3,'12:00 Iván',4],[2,3,'12:00 Sara',1],[1,3,'12:00 Leo',3],[4,3,'12:00 Nuria',2]],N1=[3,0,'09:00 Paula',2],N2=[2,2,'11:00 Hugo',0];
rejilla(crm,100,74,166,98,4);const a=L.map(q=>cita(crm,100,74,166,98,...q));const a1=cita(crm,100,74,166,98,...N1),a2=cita(crm,100,74,166,98,...N2);
tl.fromTo(crm,{y:-700,rotation:-3},{y:0,rotation:0,duration:.6,ease:'back.out(1.25)'},g0-.1);son('aire',g0-.05,.2);
const cur=el('<svg class=abs width=58 height=58 viewBox="0 0 24 24" style="left:800px;top:640px"><path d="M4 2l15 11-7 1-4 7z" fill="#111" stroke="#fff" stroke-width="1.6"/></svg>');
tl.set(a1,{autoAlpha:0},0).set(a2,{autoAlpha:0},0);
tl.fromTo(cur,{autoAlpha:0},{autoAlpha:1,duration:.2},g0+.5).to(cur,{x:-65,y:-265,duration:.5,ease:'power2.inOut'},g0+.55).to(cur,{scale:.8,duration:.08,yoyo:true,repeat:1},g0+1.1);
pop(a1,g0+1.15,{d:.3});son('clic',g0+1.12,.45);tl.to(cur,{autoAlpha:0,duration:.2},g0+1.75);
// copia
const cp=box('win','left:70px;top:1000px;width:940px;height:440px;border:5px solid #0b4dea',`<div class=bar style="background:#0b3fd6;color:#fff;height:64px;font-size:29px"><img src=logo.png style="width:42px;height:42px;border-radius:9px;background:#fff">Copia de la agenda</div>`);
const live=box('abs','right:24px;top:13px;background:rgba(255,255,255,.18);border-radius:99px;padding:5px 18px;font-weight:800;font-size:23px;color:#fff','solo lectura',cp);
rejilla(cp,24,72,177,78,4);const b=L.map(q=>cita(cp,24,72,177,78,...q)),b1=cita(cp,24,72,177,78,...N1),b2=cita(cp,24,72,177,78,...N2);
const zoc=box('abs','left:500px;top:972px;width:80px;height:44px;border-radius:14px 14px 0 0;background:#0b3fd6');
const tn=W('nosotros');desde([cp,zoc],tn-.25);tl.fromTo([cp,zoc],{y:900},{y:0,duration:.55,ease:'back.out(1.1)'},tn-.25);
const sv=svg();const tc=W('copiamos')-.42;const cb=cable(sv,540,748,540,966,tc,.62);
box('abs','left:505px;top:738px;width:70px;height:22px;border-radius:0 0 12px 12px;background:#24304d');const st=S.lastElementChild;tl.fromTo(st,{autoAlpha:0},{autoAlpha:1,duration:.1},tc);
tl.fromTo(cp,{x:0},{x:9,duration:.05,yoyo:true,repeat:5},tc+.62);
const t1=tc+.8;tl.set([...b,b1,b2],{autoAlpha:0},0);
[...a,a1].forEach((x,i)=>{const t=t1+i*.13;cb.pulso(t,.3);tl.to(x,{scale:1.09,duration:.1,yoyo:true,repeat:1},t-.05);pop(i<9?b[i]:b1,t+.26,{d:.25,y:-20});if(i%2==0)son('toque',t+.26,.1)});
// otra cita: se copia sola
const te=W('segundos')+.1;pop(a2,te,{d:.3});son('toque',te,.25);cb.pulso(te+.25,.32);cb.pulso(te+.33,.32);pop(b2,te+.55,{d:.4});son('exito',te+.55,.22);
tl.to(b2,{boxShadow:'0 0 0 7px #ffc91f',duration:.15,yoyo:true,repeat:3},te+.75);
// no tocamos nada
const tt=W('tocamos');const ve=box('abs','left:70px;top:220px;width:940px;height:530px;border-radius:26px;border:9px solid #13a354;background:rgba(19,163,84,.16);box-shadow:0 0 0 14px rgba(19,163,84,.2)');
const can=box('abs','left:405px;top:345px;width:270px;height:270px;border-radius:50%;background:#13a354;box-shadow:0 20px 50px rgba(5,60,30,.45)','<svg width=270 height=270 viewBox="0 0 100 100"><path id=ar d="M36 46V34a14 14 0 0 1 28 0v12" fill=none stroke=#fff stroke-width=8 stroke-linecap=round /><rect x=28 y=45 width=44 height=33 rx=7 fill=#fff /><circle cx=50 cy=59 r=4.500 fill=#13a354 /><path d="M50 60v9" stroke=#13a354 stroke-width=4 stroke-linecap=round /></svg>');
tl.fromTo(ve,{autoAlpha:0},{autoAlpha:1,duration:.2},tt-.1);pop(can,tt-.05,{d:.4});tl.fromTo('#ar',{y:-12},{y:0,duration:.18,ease:'power4.in'},tt+.3);son('golpe',tt+.42,.22);
// n8n de verdad
const tx=W('solo',1,'c')-.05;tl.to([crm,ve,can,sv,st],{y:-1000,duration:.5,ease:'power3.in'},tx);tl.to([cp,zoc],{y:1100,duration:.42,ease:'power3.in'},tx);son('aire',tx+.1,.22);
const nw=box('win','left:40px;top:300px;width:1000px;height:1090px',`<div class=bar style="height:66px;font-size:28px"><i></i><i></i><i></i>n8n · Clínica · agenda y WhatsApp</div><div class=abs id=vis style="left:0;top:66px;width:1000px;height:1024px;overflow:hidden;background:#fbfbfc"><div class=abs id=cam style="left:0;top:0;width:1240px;height:900px;transform-origin:0 0"></div></div>`);
const F=[0,1,2,3,4,5,6].map(i=>el(`<img class=abs src=n8n_programa_0${i}.png style="left:0;top:0;width:1240px;height:900px">`,'',document.getElementById('cam')));
const cam={x:620,y:467,z:.86};const upc=()=>gsap.set('#cam',{x:500-cam.x*cam.z,y:512-cam.y*cam.z,scale:cam.z});upc();
tl.fromTo(nw,{y:1300,rotation:4},{y:0,rotation:0,duration:.55,ease:'back.out(1.1)'},tx+.4);desde(nw,tx+.4);
const q=[W('añadimos')-.05,W('añadimos')+.15,W('faltaba'),W('contestar',1,'c')-.05,W('recordar')-.05,W('avisar')-.2];
F.forEach((f,i)=>{tl.set(f,{autoAlpha:i?0:1},0);if(i)tl.set(f,{autoAlpha:1},q[i-1])});
tl.to(cam,{x:985,y:467,z:1.92,duration:.95,ease:'power2.inOut',onUpdate:upc},W('añadimos')+.35);
[3,4,5].forEach(i=>son('exito',q[i],.18));
tl.fromTo(nw,{boxShadow:'0 30px 70px rgba(8,20,60,.28)'},{boxShadow:'0 30px 90px rgba(19,163,84,.65)',duration:.3},q[5]);
