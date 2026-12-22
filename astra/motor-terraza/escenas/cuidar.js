const z=9.73;
const ph=box('win','left:80px;top:230px;width:920px;height:360px;background:#efe7dd',`<div class=bar style="background:#0b7a63;color:#fff;height:74px;font-size:30px">${WA(46)}Clínica de fisioterapia</div>`);
const bb=box('bub','left:28px;top:104px;max-width:820px;font-size:43px;padding:24px 30px 44px','El <b class=k style="position:relative">martes</b> me <b class=k>operan</b> de la <b class=k>rodilla</b><small>18:40</small>',ph);
tl.fromTo(ph,{y:-560,rotation:-3},{y:0,rotation:0,duration:.5,ease:'back.out(1.3)'},z);pop(bb,z+.35);son('aviso',z+.38,.3);
document.querySelectorAll('.k').forEach(e=>e.style.cssText+=';padding:0 6px;border-radius:9px;display:inline-block');
// el sistema lee
const ts=W('sistema',1,'b');const lz=box('abs','left:0;top:80px;width:12px;height:280px;background:#ffc91f;box-shadow:0 0 40px 18px rgba(255,201,31,.65)','',ph);
tl.fromTo(lz,{x:-40,autoAlpha:1},{x:940,duration:.75,ease:'power1.inOut'},ts-.1);son('aire',ts-.05,.16);
document.querySelectorAll('.k').forEach((e,i)=>tl.to(e,{backgroundColor:'#ffe07a',color:'#0a3fd0',duration:.12},ts+[.02,.17,.42][i]));
const lg=el('<img src=logo.png class=abs style="left:858px;top:520px;width:130px;height:130px;border-radius:32px;background:#fff;padding:14px;box-shadow:0 16px 40px rgba(0,0,0,.35)">');pop(lg,ts-.15);
// calendario
const cal=box('win','left:80px;top:690px;width:920px;height:640px',`<div class=bar style="height:78px;font-size:33px;background:#0b3fd6;color:#fff">Agenda de la clínica</div>`);
tl.fromTo(cal,{y:1300},{y:0,duration:.55,ease:'back.out(1.15)'},W('tenemos')-.2);son('aire',W('tenemos')-.15,.14);desde(cal,W('tenemos')-.2);
['Lun','Mar','Mié','Jue','Vie'].forEach((d,i)=>{box('abs',`left:${i*184}px;top:98px;width:184px;text-align:center;font-weight:800;font-size:32px;color:#5a6785`,d,cal);if(i)box('abs',`left:${i*184}px;top:78px;width:2px;height:562px;background:#e5e9f2`,'',cal)});
const op=box('abs','left:98px;top:0;width:0;height:0');
const ficha=box('abs','left:272px;top:856px;width:168px;height:166px;border-radius:20px;background:#ffd6d9;border-left:9px solid #d22f3b;padding:18px 14px;font-weight:800;font-size:27px;line-height:1.15;color:#a3222c;box-shadow:0 14px 34px rgba(160,30,40,.3)','Opera-<br>ción<br><span style="font-size:23px;font-weight:700">rodilla</span>');
const ta=W('apunta',1,'b')-.1;tl.fromTo(ficha,{x:30,y:-470,scale:.45,rotation:-16,autoAlpha:0},{autoAlpha:1,duration:.1},ta);tl.to(ficha,{x:0,duration:.6,ease:'power1.inOut'},ta);tl.to(ficha,{y:0,scale:1,rotation:0,duration:.6,ease:'bounce.out'},ta);son('toque',ta+.28,.35);
// tres saltos
const sv=svg(),X=[356,540,724,908],t3=W('programa',1,'b');const bola=sh(sv,'circle',{r:19,fill:'#ffc91f',stroke:'#fff','stroke-width':6});bola.style.opacity=0;tl.set(bola,{opacity:1},t3-.1);
const T3=[t3-.1,t3+.24,t3+.58];
for(let i=0;i<3;i++){const d=`M${X[i]} 1056 C ${X[i]+30} 900, ${X[i+1]-30} 900, ${X[i+1]} 1056`,p=sh(sv,'path',{d,fill:'none',stroke:'#0b4dea','stroke-width':9,'stroke-linecap':'round'});const L=p.getTotalLength();p.style.strokeDasharray=L;const o={v:0};tl.set(p,{strokeDashoffset:L},0);tl.to(p,{strokeDashoffset:0,duration:.36,ease:'power1.inOut'},T3[i]);
 tl.to(o,{v:1,duration:.36,ease:'power1.inOut',onUpdate(){const q=p.getPointAtLength(L*o.v);bola.setAttribute('cx',q.x);bola.setAttribute('cy',q.y)}},T3[i]);
 const n=box('abs',`left:${X[i+1]-48}px;top:1078px;width:96px;height:70px;border-radius:99px;background:#0b3fd6;color:#fff;font-weight:900;font-size:40px;text-align:center;line-height:70px`,'+'+(i+1));pop(n,T3[i]+.32,{d:.3});son('toque',T3[i]+.34,.22)}
const fin2=box('abs','left:640px;top:1168px;width:352px;height:176px;border-radius:24px;background:#d3f5dc;border-left:10px solid #13a354;padding:20px 20px;font-weight:800;font-size:31px;color:#0d6a35;box-shadow:0 18px 44px rgba(10,90,45,.4)',`Viernes 09:00<div style="display:flex;gap:12px;align-items:center;margin-top:14px;font-size:27px">${WA(50)}¿Qué tal fue?</div>`);
pop(fin2,t3+.98,{d:.4});son('exito',t3+1.02,.3);
