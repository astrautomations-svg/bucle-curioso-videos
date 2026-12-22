const z=3.6,sv=svg();
const va=box('bub','left:300px;top:240px;width:480px;font-size:92px;font-weight:800;text-align:center;padding:26px 30px 58px;border-radius:40px','vale<small style="font-size:28px;right:30px;bottom:14px">10:14</small>');
pop(va,z-.02,{d:.4});son('aviso',z+.02,.3);
const card=(x,y,w,h,html)=>box('win',`left:${x}px;top:${y}px;width:${w}px;height:${h}px;padding:26px`,html);
const re=card(60,640,460,330,`<div style="display:flex;gap:14px;align-items:center;font-weight:800;font-size:30px">${WA(52)}Recordatorio</div><div style="margin-top:20px;font-size:30px;font-weight:600;line-height:1.28;background:#d5fbd0;border-radius:20px;padding:18px 20px">Tu cita es mañana jueves a las 10:00. ¿Nos confirmas?</div>`);
const ci=card(560,640,460,330,`<div style="position:absolute;left:0;right:0;top:0;height:84px;background:#d22f3b;color:#fff;font-weight:800;font-size:38px;text-align:center;line-height:84px" id=cab>JUEVES</div><div style="margin-top:78px;font-size:104px;font-weight:900;text-align:center;letter-spacing:-3px">10:00</div>`);
const pa=card(180,1050,720,250,`<div style="display:flex;align-items:center;gap:34px"><div style="width:190px;height:190px">${persona('#fde0ea','#db2777')}</div><div><div style="font-weight:900;font-size:56px">Ana M.</div><div style="font-weight:600;font-size:33px;color:#5a6785;margin-top:8px">Paciente · fisioterapia</div></div></div>`);
function hilo(d,t){const p=sh(sv,'path',{d,fill:'none',stroke:'#fff','stroke-width':18,'stroke-linecap':'round',opacity:.35}),q=sh(sv,'path',{d,fill:'none',stroke:'#ffc91f','stroke-width':9,'stroke-linecap':'round'});[p,q].forEach(e=>{const L=e.getTotalLength();e.style.strokeDasharray=L+' '+(L+20);tl.set(e,{strokeDashoffset:L+10},0);tl.to(e,{strokeDashoffset:0,duration:.35,ease:'power2.inOut'},t)});return[p,q]}
const a=W('recordatorio')-.1,b=W('cita',1,'b')-.1,c=W('paciente',1,'b')-.15;
const H=[...hilo('M430 440 C 400 540 290 530 290 640',a-.28),...hilo('M650 440 C 680 540 790 530 790 640',b-.28),...hilo('M540 440 C 540 700 540 800 540 1050',c-.28)];
[[re,a],[ci,b],[pa,c]].forEach(([e,t])=>{pop(e,t,{d:.45,y:60});son('toque',t,.3)});
S.appendChild(pa);
// confirmada
const m=W('marca')-.05;tl.to('#cab',{backgroundColor:'#13a354',duration:.15},m);
const se=box('abs','left:575px;top:785px;width:430px;padding:16px 0;text-align:center;border:10px solid #13a354;border-radius:22px;color:#13a354;background:rgba(255,255,255,.93);font-weight:900;font-size:50px;letter-spacing:1px','CONFIRMADA');
tl.fromTo(se,{scale:2.6,autoAlpha:0,rotation:-4},{scale:1,autoAlpha:1,rotation:-9,duration:.22,ease:'power4.in'},m);tl.to(ci,{x:7,duration:.04,yoyo:true,repeat:5},m+.22);son('golpe',m+.2,.28);son('exito',m+.26,.25);
// duda: no se la inventa
const d=W('duda',1,'b')-.35;tl.to([re,ci,pa,se,va,sv],{autoAlpha:0,scale:.85,duration:.22,stagger:.015},d-.1);
const du=box('bub','left:150px;top:380px;width:780px;max-width:780px;font-size:56px;font-weight:700;padding:34px 40px 64px;border-radius:40px','Uf, el jueves… ya te diré<small style="font-size:28px">10:15</small>');pop(du,d+.05);son('aviso',d+.08,.28);
const iq=box('abs','left:390px;top:720px;width:300px;height:300px;border-radius:50%;background:#ffc91f;color:#1b1300;font-weight:900;font-size:210px;text-align:center;line-height:300px;box-shadow:0 26px 60px rgba(150,110,0,.4)','?');pop(iq,W('duda',1,'b')-.05,{d:.5});tl.to(iq,{rotation:12,duration:.12,yoyo:true,repeat:5},W('duda',1,'b')+.35);
const ni=box('chip','left:0;top:1110px;width:760px;left:160px;text-align:center;font-size:54px;padding:24px 0;background:#0b3fd6','No se la inventa');pop(ni,W('inventa')-.4);son('toque',W('inventa')-.4,.3);
// no puedo ir -> n8n real
const e=W('paciente',2,'b')-.35;tl.to([du,iq,ni],{autoAlpha:0,y:-140,duration:.25},e-.05);
const np=box('bub','left:240px;top:250px;width:600px;font-size:66px;font-weight:800;text-align:center;padding:26px 30px 60px;border-radius:36px','No puedo ir<small style="font-size:26px">10:16</small>');pop(np,W('puedo',1,'b')-.25);son('aviso',W('puedo',1,'b')-.22,.3);
const nw=box('win','left:40px;top:500px;width:1000px;height:640px',`<div class=bar style="height:62px;font-size:27px"><i></i><i></i><i></i>n8n · respuestas a recordatorios</div><div class=abs style="left:0;top:62px;width:1000px;height:578px;overflow:hidden;background:#fbfbfc"><div class=abs id=cam style="left:0;top:0;width:1240px;height:900px;transform-origin:0 0"></div></div>`);
const F=[0,1,2,3,4,5].map(i=>el(`<img class=abs src=n8n_vale_0${i}.png style="left:0;top:0;width:1240px;height:900px">`,'',document.getElementById('cam')));
const cam={x:640,y:455,z:.88},up=()=>gsap.set('#cam',{x:500-cam.x*cam.z,y:289-cam.y*cam.z,scale:cam.z});up();
tl.fromTo(nw,{y:1500,rotation:4},{y:0,rotation:0,duration:.5,ease:'back.out(1.1)'},e+.05);son('aire',e+.05,.18);desde(nw,e+.05);
const y=W('avisa',1,'b'),Q=[e+.7,e+1.05,e+1.5,y-.55,y];F.forEach((f,i)=>{tl.set(f,{autoAlpha:i?0:1},0);if(i)tl.set(f,{autoAlpha:1},Q[i-1])});
tl.to(cam,{x:985,y:440,z:1.72,duration:1,ease:'power2.inOut',onUpdate:up},e+1.15);son('exito',y,.2);
const hu=box('win','left:90px;top:1180px;width:900px;height:220px;padding:28px',`<div style="display:flex;align-items:center;gap:28px"><div style="width:164px;height:164px">${persona('#ffe3b0','#13a354')}</div><div style="flex:1"><div style="font-weight:900;font-size:46px">Laura · Recepción</div><div style="font-weight:600;font-size:34px;color:#5a6785;margin-top:10px">Lo ve una persona, ahora</div></div>${OK(86)}</div>`);
pop(hu,W('vea')-.15,{y:120});son('aviso',W('vea')-.1,.3);
