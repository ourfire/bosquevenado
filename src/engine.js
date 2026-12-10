/* Motor del plano de la etapa 3 de Bosque Venado.
   Trazado de diciembre de 2026: anillo de las 7 ha (barrera de árboles y pista), locales junto a la carretera
   dentro del anillo, una sola entrada con avenida de terracería y dados para esculturas, portón, centro comunitario,
   circuito de un sentido con esquinas redondeadas, lotes corridos de 200 m² con frente a la calle y cuatro zonas
   de comida en el monte con patios de carga. La misma función layout() vive en el trazador paramétrico.
   Lo usa src/build.py con: node src/engine.js */
"use strict";
const SN=(285.709928-268.306107)/88.431197, SS=26.299639/88.431197;
// Franja que ya existe por fuera de las 7 ha, en el lindero que se comparte con la calle y los vecinos
const PER=4;
const OFF=[0,0];
const YN0=268.306107;
const fmt=(n,d=0)=>Number(n).toLocaleString("es-MX",{minimumFractionDigits:d,maximumFractionDigits:d});
// Diseño elegido (ajuste "Equilibrada" del trazador)
const CONFIG={r:6,w:5.5,av:20,lote:200,nl:10,fl:6,dc:18,rc:8};
// Tablaje completo en el mismo sistema (para el plano general)
const TABLAJE=[[0,0],[0,268.306107],[184.852186,304.686824],[275.080424,322.443762],[275.080831,81.809663]].map(p=>[p[0]-OFF[0],p[1]-OFF[1]]);
// polígono convexo desplazado d metros hacia adentro
function adentro(poly,d){
  const n=poly.length, cx=poly.reduce((a,p)=>a+p[0],0)/n, cy=poly.reduce((a,p)=>a+p[1],0)/n;
  const L=poly.map((p,i)=>{ const q=poly[(i+1)%n], ux=q[0]-p[0], uy=q[1]-p[1], l=Math.hypot(ux,uy); let nx=-uy/l, ny=ux/l;
    if((cx-p[0])*nx+(cy-p[1])*ny<0){nx=-nx;ny=-ny;} return {p:[p[0]+nx*d,p[1]+ny*d],u:[ux/l,uy/l],nx,ny}; });
  return poly.map((v,i)=>{ const a=L[(i+n-1)%n], b=L[i], cr=a.u[0]*b.u[1]-a.u[1]*b.u[0];
    if(Math.abs(cr)<1e-6) return [v[0]+b.nx*d,v[1]+b.ny*d];
    const t=((b.p[0]-a.p[0])*b.u[1]-(b.p[1]-a.p[1])*b.u[0])/cr; return [a.p[0]+a.u[0]*t,a.p[1]+a.u[1]*t]; });
}
const INTERIOR=TABLAJE, EXTERIOR=adentro(TABLAJE,-PER);
const areaPol=pp=>Math.abs(pp.reduce((a,p,i)=>{const q=pp[(i+1)%pp.length]; return a+p[0]*q[1]-q[0]*p[1];},0))/2;
const X1=114.260006205633; // ancho de la etapa 3 para 30,000 m²
const P=[[0,0],[0,YN0],[X1,YN0+SN*X1],[X1,SS*X1]];
const FUERA=PER;
const area=pp=>Math.abs(pp.reduce((a,p,i)=>{const q=pp[(i+1)%pp.length];return a+p[0]*q[1]-q[0]*p[1];},0))/2;
const perim=pp=>pp.reduce((a,p,i)=>{const q=pp[(i+1)%pp.length];return a+Math.hypot(q[0]-p[0],q[1]-p[1]);},0);
function inset(poly,ds){
  const n=poly.length, cx=poly.reduce((a,p)=>a+p[0],0)/n, cy=poly.reduce((a,p)=>a+p[1],0)/n;
  const L=poly.map((p,i)=>{const q=poly[(i+1)%n], ux=q[0]-p[0], uy=q[1]-p[1], l=Math.hypot(ux,uy); let nx=-uy/l, ny=ux/l;
    if((cx-p[0])*nx+(cy-p[1])*ny<0){nx=-nx;ny=-ny;} const d=typeof ds==="number"?ds:ds[i]; return {p:[p[0]+nx*d,p[1]+ny*d],u:[ux/l,uy/l]};});
  return poly.map((v,i)=>{const a=L[(i+n-1)%n], b=L[i], cr=a.u[0]*b.u[1]-a.u[1]*b.u[0];
    const t=((b.p[0]-a.p[0])*b.u[1]-(b.p[1]-a.p[1])*b.u[0])/cr; return [a.p[0]+a.u[0]*t,a.p[1]+a.u[1]*t];});
}
const lineY=(p,q,x)=>p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0]);
const add=(p,v,k=1)=>[p[0]+v[0]*k,p[1]+v[1]*k];
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1];
// ángulo interior en cada vértice de un polígono convexo
const angInt=pts=>pts.map((v,i)=>{const a=pts[(i+pts.length-1)%pts.length], b=pts[(i+1)%pts.length];
  const u=[a[0]-v[0],a[1]-v[1]], w=[b[0]-v[0],b[1]-v[1]]; return Math.acos(Math.max(-1,Math.min(1,dot(u,w)/Math.hypot(...u)/Math.hypot(...w))));});
// esquinas redondeadas con radio r; devuelve el polígono y, por vértice, la distancia de tangencia y el pedazo que se corta
function redondear(pts,r,seg=10){const th=angInt(pts), out=[], cortes=[], tan=[];
  pts.forEach((v,i)=>{const a=pts[(i+pts.length-1)%pts.length], b=pts[(i+1)%pts.length], t=r>0?r/Math.tan(th[i]/2):0; tan.push(t);
    if(r<=0){out.push(v); cortes.push(null); return;}
    const ua=[(a[0]-v[0])/Math.hypot(a[0]-v[0],a[1]-v[1]),(a[1]-v[1])/Math.hypot(a[0]-v[0],a[1]-v[1])], ub=[(b[0]-v[0])/Math.hypot(b[0]-v[0],b[1]-v[1]),(b[1]-v[1])/Math.hypot(b[0]-v[0],b[1]-v[1])];
    const p1=add(v,ua,t), p2=add(v,ub,t), bis=[ua[0]+ub[0],ua[1]+ub[1]], bl=Math.hypot(...bis), c=add(v,[bis[0]/bl,bis[1]/bl],r/Math.sin(th[i]/2));
    const a1=Math.atan2(p1[1]-c[1],p1[0]-c[0]); let a2=Math.atan2(p2[1]-c[1],p2[0]-c[0]); let da=a2-a1; while(da>Math.PI) da-=2*Math.PI; while(da<-Math.PI) da+=2*Math.PI;
    const arco=[]; for(let k=0;k<=seg;k++){const an=a1+da*k/seg; arco.push([c[0]+r*Math.cos(an),c[1]+r*Math.sin(an)]);}
    out.push(...arco); cortes.push([v].concat(arco.slice().reverse()));});
  return {pts:out,tan,cortes,th};}

function layout(o){
  // o: r (anillo dentro en poniente y norte), w (calles), av (avenida), lote, nl (locales), fl (frente del local), dc (fondo comercial dentro del predio)
  const r=o.r, w=o.w, LOTE=o.lote, T=FUERA+r;
  const Q=inset(P,[r,r,0,r+o.dc]);           // al sur: el anillo junto a la carretera y los locales por dentro
  const QW=X1-r, d=(QW-2*w)/4, f=LOTE/d;
  const I1=inset(Q,d), I2=inset(Q,d+w);
  const Rc=o.rc||0, Ro=Rc>0?Rc+w/2:0, Ri=Math.max(0,Rc-w/2);
  const RO=redondear(I1,Ro), RI=redondear(I2,Ri);
  const cen=[X1/2,140];
  const mkBand=(a,b)=>{const L=Math.hypot(b[0]-a[0],b[1]-a[1]), u=[(b[0]-a[0])/L,(b[1]-a[1])/L];
    let n=[u[1],-u[0]]; const m=[(a[0]+b[0])/2,(a[1]+b[1])/2]; if((m[0]-cen[0])*n[0]+(m[1]-cen[1])*n[1]<0) n=[-n[0],-n[1]]; return {a,u,n,L};};
  const bands=[0,1,2,3].map(i=>mkBand(I1[i],I1[(i+1)%4]));
  const rect=(B,t0,t1,s0=0,s1=d)=>{const p=(t,s)=>[B.a[0]+B.u[0]*t+B.n[0]*s,B.a[1]+B.u[1]*t+B.n[1]*s]; return [p(t0,s0),p(t1,s0),p(t1,s1),p(t0,s1)];};
  const kite=i=>{const B=bands[i], pv=bands[(i+3)%4]; return {pts:[Q[i],add(I1[i],pv.n,d),I1[i],add(I1[i],B.n,d)],a:pv.n,b:B.n,c:I1[i]};};
  const lots=[], comida=[], centro=[], plazaEsc=[], patios=[];
  function corrido(B,t0,t1,resto,ban){
    const n=Math.floor((t1-t0)/f+1e-9), sob=(t1-t0)-n*f; let t=t0+sob/2;
    if(sob/2>0.05) resto.push(rect(B,t0,t));
    for(let j=0;j<n;j++){lots.push({pts:rect(B,t,t+f),o:add(B.a,B.u,t),u:B.u,n:B.n,fr:f,fo:d,banda:ban}); t+=f;}
    if(t1-t>0.05) resto.push(rect(B,t,t1));
  }
  // zonas de comida en el monte: esquinas NW, NE y SE, y la punta norte de la manzana central
  const kNW=kite(1), kNE=kite(2), kSE=kite(3), kSW=kite(0);
  const zonas=[{nom:"Comida 1",pts:[kNW.pts]},{nom:"Comida 2",pts:[kNE.pts]},{nom:"Comida 3",pts:[kSE.pts]},{nom:"Comida 4",pts:[]}];
  const resto=[];
  [0,1,2].forEach(i=>{const t0=Math.max(0,RO.tan[i]-0.5*f), t1=bands[i].L-Math.max(0,RO.tan[(i+1)%4]-0.5*f); if(t0>0.05) resto.push(rect(bands[i],0,t0)); corrido(bands[i],t0,t1,resto,["poniente","norte","oriente"][i]); if(bands[i].L-t1>0.05) resto.push(rect(bands[i],t1,bands[i].L));});
  // patios de carga: en la esquina de cada zona que toca el circuito
  [kNW,kNE,kSE].forEach(k=>{const s=Math.min(9,d*0.45); patios.push([k.c,add(k.c,k.a,s),add(add(k.c,k.a,s),k.b,s),add(k.c,k.b,s)]);});
  [1,2,3].forEach((i,k)=>{if(RO.cortes[i]){patios.push(RO.cortes[i]); zonas[[0,1,2][k]].pts.push(RO.cortes[i]);}});
  // eje de la avenida: perpendicular al lindero sur, al centro de la banda sur del loteo
  const BS=bands[3], uS=BS.u, sAxis=dot(BS.a,uS)+BS.L/2, tc=BS.L/2, a0=tc-o.av/2, a1=tc+o.av/2;
  {const t0=Math.max(0,RO.tan[3]-0.5*f); if(t0>0.05) resto.push(rect(BS,0,t0)); corrido(BS,t0,a0,resto,"sur");}
  centro.push(rect(BS,a1,BS.L)); centro.push(kSW.pts); if(RO.cortes[0]) centro.push(RO.cortes[0]);
  // los sobrantes de las bandas se suman a la zona de comida más cercana
  resto.forEach(p=>{const c=[p.reduce((s,q)=>s+q[0],0)/4,p.reduce((s,q)=>s+q[1],0)/4];
    const zs=[kNW,kNE,kSE].map((k,i)=>[i,Math.hypot(k.c[0]-c[0],k.c[1]-c[1])]).sort((x,y)=>x[1]-y[1]);
    if(zs[0][1]<d*2.2) zonas[zs[0][0]].pts.push(p); else comida.push(p);});
  // manzana central: plaza de la escultura al sur, lotes corridos, comida 4 en la punta norte
  const xs0=I2[0][0], xs1=I2[3][0], xm=(xs0+xs1)/2, hw=(xs1-xs0)/2, fb=LOTE/hw;
  const y0=Math.max(I2[0][1]+RI.tan[0],I2[3][1]+RI.tan[3]), y1=Math.min(I2[1][1]-RI.tan[1],I2[2][1]-RI.tan[2]);
  plazaEsc.push([I2[0],[xs0,y0],[xs1,y0],I2[3]]);
  const nC=Math.floor((y1-y0)/fb+1e-9); let y=y0;
  for(let j=0;j<nC;j++){lots.push({pts:[[xs0,y],[xs0,y+fb],[xm,y+fb],[xm,y]],o:[xs0,y],u:[0,1],n:[1,0],fr:fb,fo:hw,banda:"centro"}); y+=fb;}
  y=y0; for(let j=0;j<nC;j++){lots.push({pts:[[xm,y],[xm,y+fb],[xs1,y+fb],[xs1,y]],o:[xs1,y],u:[0,1],n:[-1,0],fr:fb,fo:hw,banda:"centro"}); y+=fb;}
  const yE=y0+nC*fb;
  zonas[3].pts.push([[xs0,yE],I2[1],I2[2],[xs1,yE]]);
  { const yt=lineY(I2[1],I2[2],xm); if(yt-yE>4) patios.push([[xm-5,yt-Math.min(8,yt-yE)],[xm-5,yt],[xm+5,yt],[xm+5,yt-Math.min(8,yt-yE)]]); }
  // franja comercial sobre la carretera: entre el lindero sur y el anillo
  const A0=inset(P,[r,r,0,r]), A1=inset(P,[r,r,0,r+o.dc]);
  const C=[A0[3],A0[0],A1[0],A1[3]];
  const BC=mkBand(A0[3],A0[0]); BC.n=[-BC.n[0],-BC.n[1]]; // n hacia adentro del predio
  const tcC=sAxis-dot(BC.a,BC.u);
  const rc=(t0,t1,s0,s1)=>{const p=(t,s)=>[BC.a[0]+BC.u[0]*t+BC.n[0]*s,BC.a[1]+BC.u[1]*t+BC.n[1]*s]; return [p(t0,s0),p(t1,s0),p(t1,s1),p(t0,s1)];};
  const pk=6, fondoL=Math.max(4,o.dc-pk-2), locales=[], estac=[];
  // locales a los dos lados de la avenida; si de un lado no caben, pasan al otro
  const gap=3, capE=Math.max(0,Math.floor((tcC-o.av/2-gap-1)/o.fl)), capW=Math.max(0,Math.floor((BC.L-1-(tcC+o.av/2+gap))/o.fl));
  let kE=Math.min(capE,Math.ceil(o.nl/2)), kW=Math.min(capW,o.nl-kE); kE=Math.min(capE,o.nl-kW);
  [[-1,kE],[1,kW]].forEach(([sg,k])=>{ if(!k) return;
    for(let j=0;j<k;j++){const t0=sg<0?tcC-o.av/2-gap-(j+1)*o.fl:tcC+o.av/2+gap+j*o.fl; locales.push({pts:rc(t0,t0+o.fl,pk,pk+fondoL),fr:o.fl,fo:fondoL});}
    const lo=sg<0?tcC-o.av/2-gap-k*o.fl:tcC+o.av/2+gap, hi=sg<0?tcC-o.av/2-gap:tcC+o.av/2+gap+k*o.fl;
    estac.push({pts:rc(lo,hi,0,pk),t0:lo,t1:hi});
  });
  // avenida: de la carretera al circuito, cruza la franja comercial y el anillo
  const aven=rect(BS,a0,a1,0,d+T+o.dc+FUERA);
  const dados=[]; for(let s=3;s<d+T+o.dc+FUERA-2;s+=6){ [a0+0.9,a1-0.9].forEach(t=>dados.push(rect(BS,t-0.6,t+0.6,s-0.6,s+0.6))); }
  const lanes=o.av, camellon=0; // terracería limpia, sin camellón
  // anillo de las 7 ha
  const pista=Math.min(4,T), barrera=T-pista;
  const anillo7={largo:perim(inset(TABLAJE,r-pista/2)), dentro:area(TABLAJE)-area(inset(TABLAJE,r)), total:T, pista, barrera};
  const zonaA=zonas.map(z=>z.pts.reduce((s,p)=>s+area(p),0));
  const A={total:area(P), comercio:area(C), lotes:lots.length*LOTE, calles:area(RO.pts)-area(RI.pts), avenida:area(rect(BS,a0,a1)),
    centro:centro.reduce((s,p)=>s+area(p),0), plazaEsc:plazaEsc.reduce((s,p)=>s+area(p),0), comida:zonaA.reduce((s,v)=>s+v,0)+comida.reduce((s,p)=>s+area(p),0)};
  const cutA=c=>c?area(c):0;
  A.plazaEsc-= cutA(RI.cortes[0])+cutA(RI.cortes[3]);  // la curva interior del sur entra en la plaza
  A.comida-= cutA(RI.cortes[1])+cutA(RI.cortes[2]);    // y la del norte en la punta de comida 4
  A.anillo=A.total-area(Q)-A.comercio;
  A.resto=A.total-A.lotes-A.comercio-A.anillo-A.calles-A.avenida-A.centro-A.plazaEsc-A.comida;
  return {RO,RI,rc,tcC,Q,d,f,fb,hw,I1,I2,lots,zonas,zonaA,comida,centro,plazaEsc,patios,aven,dados,lanes,camellon,C,locales,estac,BC,A,anillo7,bands,xs0,xs1,tc,a0,a1,T,pk,fondoL};
}


const r2=v=>Math.round(v*100)/100;
const rp=pts=>pts.map(p=>[r2(p[0]),r2(p[1])]);
function simplifica(pts,tol){ // quita puntos casi colineales
  if(pts.length<4) return pts;
  const out=[pts[0]];
  for(let i=1;i<pts.length-1;i++){
    const a=out[out.length-1], b=pts[i], c=pts[i+1];
    const area=Math.abs((b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]));
    if(area>tol) out.push(b);
  }
  out.push(pts[pts.length-1]);
  return out;
}

// ---------- geometría lista para dibujar ----------
function geometria(){
  const R=layout(CONFIG), BS=R.bands[3], d=R.d, T=R.T, sMax=d+T+CONFIG.dc+PER;
  const FB=(t,s)=>[BS.a[0]+BS.u[0]*t+BS.n[0]*s,BS.a[1]+BS.u[1]*t+BS.n[1]*s];
  const box=(t0,t1,s0,s1)=>[FB(t0,s0),FB(t1,s0),FB(t1,s1),FB(t0,s1)];
  const enCentro=pp=>pp.every(q=>R.centro.some(c=>pip(q,c)));
  const a1=R.a1, L=BS.L;
  const edif=[], paneles=[];
  const pon=(arr,pp,k)=>{ if(enCentro(pp)) arr.push({k,pts:rp(pp)}); };
  pon(edif,box(a1+2,a1+14,8,18),"salon"); pon(edif,box(a1+15.5,a1+21.5,8,14.5),"banos"); pon(edif,box(a1+15.5,a1+21.5,15.5,18.5),"bodega"); pon(edif,box(a1+1,a1+6,d-6,d-1.5),"residuos");
  for(let i=0;i<4;i++) pon(paneles,box(L+1+i*3.2,L+3+i*3.2,5,15),"panel");
  const tq=FB(L+16,11), tanque=R.centro.some(c=>pip(tq,c))?{c:[r2(tq[0]),r2(tq[1])],r:2.8}:null;
  const sG=d+0.6, porton={muros:[rp([FB(R.a0-7,sG),FB(R.a0-0.4,sG)]),rp([FB(R.a1+0.4,sG),FB(R.a1+7,sG)])],hojas:rp([FB(R.a0,sG),FB(R.a1,sG)])};
  const banda=l=>l.banda;
  const lots=R.lots.map((l,i)=>({n:i+1,banda:banda(l),acceso:"calle",frente:r2(l.fr),fondo:r2(l.fo),pts:rp(l.pts),
    centro:[r2(l.pts.reduce((s,p)=>s+p[0],0)/4),r2(l.pts.reduce((s,p)=>s+p[1],0)/4)],o:l.o,u:l.u,n2:l.n}));
  const zonas=R.zonas.map(z=>z.pts.map(rp));
  const info=[];
  { const y=150, x=R.Q[0][0]+d+CONFIG.w/2; info.push({k:"calle",x,y}); }
  { const q=FB(R.tc,d*0.45); info.push({k:"avenida",x:q[0],y:q[1]}); }
  if(R.locales.length){ const l=R.locales[R.locales.length-1].pts, c=[l.reduce((s,p)=>s+p[0],0)/4,l.reduce((s,p)=>s+p[1],0)/4]; info.push({k:"locales",x:c[0],y:c[1]}); }
  { const c=FB(a1+10,3); info.push({k:"centro",x:c[0],y:c[1]}); }
  { const z=R.zonas[1].pts[0], c=[z.reduce((s,p)=>s+p[0],0)/z.length,z.reduce((s,p)=>s+p[1],0)/z.length]; info.push({k:"comida",x:c[0],y:c[1]}); }
  info.push({k:"anillo",x:CONFIG.r-R.anillo7.pista/2,y:200});
  return {R,G:{X1,YS1:SS*X1,YN1:YN0+SN*X1,area:R.A.total},etapa:rp(P),lots,zonas,edif,paneles,tanque,porton,info,acc:R.A,
    calle:{ext:rp(R.RO.pts),int:rp(R.RI.pts)},aven:rp(R.aven),dados:R.dados.map(rp),plaza:rp(R.plazaEsc[0]),centro:R.centro.map(rp),
    comercio:rp(R.C),locales:R.locales.map(l=>rp(l.pts)),estac:R.estac.map(e=>rp(e.pts)),patios:R.patios.map(rp)};
}

// ---------- SVG ----------
const LBL={
  es:{calle:"Circuito",avenida:"Avenida y portón",locales:"Locales",centro:"Centro comunitario",comida:"Zona de comida",anillo:"Anillo: pista y árboles",
      calleSur:"Calle pública",etapa2:"Etapa 2: Bitsapiens Rural, lab de land art y tecnología rural",e1:"Etapa 1",e2:"Etapa 2",e1s:"Árbol Celta",e2s:"Bitsapiens Rural",e2t:"Lab de land art y tecnología rural",casas:"Construcciones existentes",etapa3:"Etapa 3",lote:"Lote",info:"más información"},
  en:{calle:"Loop street",avenida:"Avenue and gate",locales:"Shops",centro:"Community center",comida:"Food area",anillo:"Ring: trail and trees",
      calleSur:"Public road",etapa2:"Phase 2: Bitsapiens Rural, land art and rural technology lab",e1:"Phase 1",e2:"Phase 2",e1s:"Árbol Celta",e2s:"Bitsapiens Rural",e2t:"Land art and rural technology lab",casas:"Existing buildings",etapa3:"Phase 3",lote:"Lot",info:"more information"}
};
// Estilo de dibujo a mano: papel, tinta negra, tramas a línea y árboles de plumón olivo con sombra.
function rng(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
function pip(pt,poly){let c=false;for(let i=0,j=poly.length-1;i<poly.length;j=i++){const a=poly[i],b=poly[j];if(((a[1]>pt[1])!==(b[1]>pt[1]))&&(pt[0]<(b[0]-a[0])*(pt[1]-a[1])/(b[1]-a[1])+a[0]))c=!c;}return c;}
function blobD(q,r,R){ // contorno irregular suavizado alrededor de q (coordenadas de pantalla)
  const n=11, pts=[]; for(let i=0;i<n;i++){const a=i/n*Math.PI*2, rr=r*(0.74+R()*0.42); pts.push([q[0]+Math.cos(a)*rr,q[1]+Math.sin(a)*rr]);}
  const mid=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2], f=v=>v.toFixed(2);
  let d=`M${f(mid(pts[n-1],pts[0])[0])},${f(mid(pts[n-1],pts[0])[1])}`;
  for(let i=0;i<n;i++){const m=mid(pts[i],pts[(i+1)%n]); d+=`Q${f(pts[i][0])},${f(pts[i][1])} ${f(m[0])},${f(m[1])}`;}
  return d+"Z";
}
// especies con su color de plumón; los pesos dan la mezcla del monte
const ESPECIES=[["claro",34],["medio",24],["oscuro",12],["oro",8],["maculis",12],["flamboyan",6],["olivo",4]];
const PESO=ESPECIES.reduce((a,e)=>a+e[1],0);
function especie(R){ let x=R()*PESO; for(const [k,w] of ESPECIES){ if((x-=w)<0) return k; } return "claro"; }
function arbol(q,r,R,sh,sp){
  const f=v=>v.toFixed(2), som=`<circle class="b-som" cx="${f(q[0]+sh)}" cy="${f(q[1]+sh)}" r="${f(r*.86)}"/>`;
  if(sp==="oscuro"||sp==="oro"){ // copa vista desde arriba con ramas radiales
    let d=""; const n=9; for(let i=0;i<n;i++){const a=i/n*Math.PI*2+R()*.3; d+=`M${f(q[0])},${f(q[1])}L${f(q[0]+Math.cos(a)*r*.82)},${f(q[1]+Math.sin(a)*r*.82)}`;}
    return som+`<circle class="t-${sp}" cx="${f(q[0])}" cy="${f(q[1])}" r="${f(r*.86)}"/><path class="t-ramas" d="${d}"/>`;
  }
  if(sp==="maculis"){ // racimo de flores rosas
    let o=som; const n=4+Math.floor(R()*3);
    for(let i=0;i<n;i++){const a=i/n*Math.PI*2+R(), d=r*.42; o+=`<circle class="t-maculis" cx="${f(q[0]+Math.cos(a)*d)}" cy="${f(q[1]+Math.sin(a)*d)}" r="${f(r*.38)}"/>`;}
    return o;
  }
  return `<path class="b-som" d="${blobD([q[0]+sh,q[1]+sh],r,rng(Math.floor(q[0]*91+q[1]*37)))}"/><path class="t-${sp}" d="${blobD(q,r,rng(Math.floor(q[0]*91+q[1]*37)))}"/>`;
}
function aguada(a,M,R,id){ // cuerpo de agua: contorno irregular, piedras en la orilla y destellos
  const n=16, pts=[];
  for(let i=0;i<n;i++){const t=i/n*Math.PI*2, k=0.82+R()*0.3; pts.push([a.c[0]+Math.cos(t)*a.rx*k,a.c[1]+Math.sin(t)*a.ry*k]);}
  const q=pts.map(p=>M(p[0],p[1])), f=v=>v.toFixed(2), mid=(u,v)=>[(u[0]+v[0])/2,(u[1]+v[1])/2];
  let d=`M${f(mid(q[n-1],q[0])[0])},${f(mid(q[n-1],q[0])[1])}`;
  for(let i=0;i<n;i++){const m=mid(q[i],q[(i+1)%n]); d+=`Q${f(q[i][0])},${f(q[i][1])} ${f(m[0])},${f(m[1])}`;}
  const c=M(a.c[0],a.c[1]); let o=`<path class="b-agua" fill="url(#agua-${id})" d="${d}"/>`;
  for(let i=0;i<18;i++){ const t=R()*Math.PI*2, k=.6+R()*.3; const p=M(a.c[0]+Math.cos(t)*a.rx*k,a.c[1]+Math.sin(t)*a.ry*k); o+=`<circle class="b-brillo" cx="${f(p[0])}" cy="${f(p[1])}" r="${f(.15+R()*.2)}"/>`; }
  pts.forEach((p,i)=>{ if(i%2) return; const t=i/n*Math.PI*2; const s=M(p[0]+Math.cos(t)*.9,p[1]+Math.sin(t)*.9); o+=`<ellipse class="b-piedra" cx="${f(s[0])}" cy="${f(s[1])}" rx="${f(.6+R()*.4)}" ry="${f(.45+R()*.3)}"/>`; });
  return o;
}
function chapo(q,R,id){ // chapoteadero en el cruce de los lotes del cluster; sirve de botón
  const f=v=>v.toFixed(2); let o="";
  for(let i=0;i<7;i++){ const t=i/7*Math.PI*2+R()*.4, d=3.25+R()*.3; o+=`<ellipse class="b-piedra" cx="${f(q[0]+Math.cos(t)*d)}" cy="${f(q[1]+Math.sin(t)*d)}" rx="${f(.55+R()*.3)}" ry="${f(.42+R()*.2)}"/>`; }
  o+=`<path class="b-chapo" fill="url(#agua-${id})" d="${blobD(q,3,R)}"/>`;
  for(let i=0;i<5;i++){ const t=R()*Math.PI*2, d=1.6+R()*.9; o+=`<circle class="b-brillo" cx="${f(q[0]+Math.cos(t)*d)}" cy="${f(q[1]+Math.sin(t)*d)}" r="${f(.12+R()*.12)}"/>`; }
  return o;
}
function arboles(poly,M,R,o){ // árboles dentro de un polígono (coordenadas locales)
  const xs=poly.map(p=>p[0]), ys=poly.map(p=>p[1]), out=[];
  const sp=o.sp||4.2, rmin=o.rmin||1.5, rmax=o.rmax||2.6, sh=o.sh||0.9;
  for(let y=Math.min(...ys)+sp/2;y<Math.max(...ys);y+=sp*0.86){
    for(let x=Math.min(...xs)+sp/2+((Math.round(y/sp)%2)?sp/2:0);x<Math.max(...xs);x+=sp){
      const px=x+(R()-.5)*sp*.5, py=y+(R()-.5)*sp*.5, r=rmin+R()*(rmax-rmin);
      const m=Math.min(r*.6,1.2); if(![[px,py],[px+m,py],[px-m,py],[px,py+m],[px,py-m]].every(p=>pip(p,poly))) continue;
      out.push(arbol(M(px,py),r,R,sh,o.sps?o.sps[Math.floor(R()*o.sps.length)]:especie(R)));
    }
  }
  return out.join("");
}
function defs(id,esc){ // tramas y filtro de tinta; esc ajusta al tamaño del plano
  return `<defs>`+
  `<pattern id="tr-calle-${id}" width="${.9*esc}" height="${.9*esc}" patternUnits="userSpaceOnUse" patternTransform="rotate(62)"><line class="b-tl" x1="0" y1="0" x2="0" y2="${.9*esc}" stroke-width="${.09*esc}"/></pattern>`+
  `<pattern id="tr-densa-${id}" width="${.4*esc}" height="${.4*esc}" patternUnits="userSpaceOnUse" patternTransform="rotate(90)"><line class="b-tl" x1="0" y1="0" x2="0" y2="${.4*esc}" stroke-width="${.08*esc}"/></pattern>`+
  `<pattern id="tr-panel-${id}" width="${.42*esc}" height="${.42*esc}" patternUnits="userSpaceOnUse"><line class="b-tl" x1="0" y1="0" x2="0" y2="${.42*esc}" stroke-width="${.07*esc}"/></pattern>`+
  `<pattern id="tr-vend-${id}" width="${2.2*esc}" height="${2.2*esc}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line class="b-tl b-tl-suave" x1="0" y1="0" x2="0" y2="${2.2*esc}" stroke-width="${.12*esc}"/></pattern>`+
  `<radialGradient id="agua-${id}" cx="50%" cy="50%" r="55%"><stop offset="0" stop-color="#5E8FD6"/><stop offset=".65" stop-color="#93BCEB"/><stop offset="1" stop-color="#D3E6F7"/></radialGradient>`+
  `<filter id="tinta-${id}" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency="${(.32/esc).toFixed(3)}" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="${(.55*esc).toFixed(2)}"/></filter>`+
  `</defs>`;
}
function infoIcons(g,M,L){
  return g.info.map(i=>{
    const t=L[i.k]; const w=5+t.length*1.62; const q=M(i.x,i.y);
    return `<g class="b-info" data-info="${i.k}" tabindex="0" role="button" aria-label="${t}: ${L.info}" transform="translate(${q[0].toFixed(2)},${q[1].toFixed(2)})">`+
      `<rect class="b-info-bg" x="${(-w/2).toFixed(2)}" y="-2.3" width="${w.toFixed(2)}" height="4.6"/>`+
      `<circle class="b-info-c" cx="${(-w/2+2.3).toFixed(2)}" cy="0" r="1.5"/><text class="b-info-i" x="${(-w/2+2.3).toFixed(2)}" y=".15">i</text>`+
      `<text class="b-info-t" x="${(-w/2+4.3).toFixed(2)}" y=".2">${t}</text></g>`;
  }).join("");
}
// anillo de las 7 ha: barrera de árboles por fuera y pista de terracería por dentro
function anillo(g,M,id,o2){
  const f=v=>v.toFixed(2), P2=p=>{const q=M(p[0],p[1]); return f(q[0])+","+f(q[1]);};
  const ring=pp=>"M"+pp.map(P2).join("L")+"Z";
  const r=CONFIG.r, ps=g.R.anillo7.pista, e=o2.esc||1;
  const ext=adentro(TABLAJE,-PER), mid=adentro(TABLAJE,r-ps), inn=adentro(TABLAJE,r), eje=adentro(TABLAJE,r-ps/2);
  const o=[`<path class="b-per" fill-rule="evenodd" d="${ring(ext)}${ring(mid)}"/>`,
    `<path class="b-sendero" fill-rule="evenodd" d="${ring(mid)}${ring(inn)}"/>`,
    `<g filter="url(#tinta-${id})"><path class="b-sendero-borde" d="${ring(mid)}${ring(inn)}"/><path class="b-sendero-eje" d="${ring(eje)}"/></g>`];
  const bw=r-ps+PER, filas=bw>=5?2:1, R=rng(11);
  for(let k=0;k<filas;k++){ const lin=adentro(TABLAJE,-PER+bw*(k+0.5)/filas);
    lin.forEach((p,i)=>{ const q=lin[(i+1)%lin.length], Ln=Math.hypot(q[0]-p[0],q[1]-p[1]);
      for(let t=(k?1.7:0)*e;t<Ln;t+=3.4*e){ const x=p[0]+(q[0]-p[0])*t/Ln, y=p[1]+(q[1]-p[1])*t/Ln;
        if(o2.clip&&!o2.clip(x,y)) continue; if(pip([x,y],g.aven)) continue;
        o.push(arbol(M(x,y),Math.min(1.6,bw/filas/2)*e,R,.5*e,k?"medio":"oscuro")); } }); }
  return o.join("");
}
// calle pública: corre por fuera del lindero sur y, en el plano general, sube por el lindero oriente
function callePublica(M,id,o2){
  const w=7, n=Math.hypot(1,SS), XE=TABLAJE[4][0];
  // dd: distancia desde el lindero real (la franja perimetral queda por dentro)
  const sur=(x,dd)=>[x,SS*x-(PER+dd)*n];
  const off=dd=>o2.ytop!=null?[sur(o2.xini,dd),[XE+PER+dd,SS*(XE+PER+dd)-(PER+dd)*n],[XE+PER+dd,o2.ytop]]:[sur(o2.xini,dd),sur(o2.xfin,dd)];
  const P=p=>{const q=M(p[0],p[1]); return q[0].toFixed(2)+","+q[1].toFixed(2);};
  const lin=pp=>"M"+pp.map(P).join("L");
  const a=off(1), b=off(1+w), c=off(1+w/2);
  const o=[];
  o.push(`<path class="b-pub" d="${lin(a.concat(b.slice().reverse()))}Z"/>`);
  o.push(`<g filter="url(#tinta-${id})"><path class="b-pub-borde" d="${lin(a)}"/><path class="b-pub-borde" d="${lin(b)}"/><path class="b-pub-eje" d="${lin(c)}"/></g>`);
  const ang=(p,q)=>{const A=M(p[0],p[1]),B=M(q[0],q[1]); let t=Math.atan2(B[1]-A[1],B[0]-A[0])*180/Math.PI; if(t>90) t-=180; if(t<-90) t+=180; return t;};
  const d=o2.fuera?1+w+o2.fuera:1+w/2, cls=o2.cls||"b-pub-t";
  o2.lbl.forEach(([lado,t,txt])=>{
    const p=lado==="e"?[XE+PER+d,t]:sur(t,d), q=lado==="e"?[XE+PER+d,t+10]:sur(t+10,d), A=M(p[0],p[1]);
    o.push(`<text class="${cls}" transform="translate(${A[0].toFixed(1)},${A[1].toFixed(1)}) rotate(${ang(p,q).toFixed(2)})">${txt}</text>`);
  });
  return o.join("");
}
function capas(g,M,o){
  const P2=p=>{const q=M(p[0],p[1]); return q[0].toFixed(2)+","+q[1].toFixed(2);};
  const path=pts=>"M"+pts.map(P2).join("L")+"Z";
  const id=o.id, sh=o.sombra, R=rng(o.det?11:23), out=[];
  out.push(`<path class="b-base" d="${path(g.etapa)}"/>`);
  // franja comercial: piso, estacionamiento y locales
  out.push(`<path class="b-com" d="${path(g.comercio)}"/>`);
  g.estac.forEach(pp=>out.push(`<path class="b-estac" d="${path(pp)}"/>`));
  g.locales.forEach(pp=>out.push(`<path class="b-casa b-local" fill="url(#tr-panel-${id})" d="${path(pp)}"/>`));
  // zonas de comida en el monte
  g.zonas.flat().forEach(pp=>out.push(`<path class="b-pasto" d="${path(pp)}"/>`));
  g.zonas.flat().forEach(pp=>out.push(arboles(pp,M,R,o.det?{sp:4.2,rmin:1.4,rmax:2.3,sh}:{sp:6,rmin:2,rmax:3,sh})));
  g.patios.forEach(pp=>out.push(`<path class="b-patio" d="${path(pp)}"/>`));
  // centro comunitario y plaza
  g.centro.forEach(pp=>out.push(`<path class="b-pasto" d="${path(pp)}"/>`));
  out.push(`<path class="b-pasto" d="${path(g.plaza)}"/>`);
  g.paneles.forEach(p=>{ const q=p.pts.map(v=>M(v[0],v[1])); out.push(`<path class="b-som" d="M${q.map(v=>(v[0]+sh*.8).toFixed(2)+","+(v[1]+sh*.8).toFixed(2)).join("L")}Z"/><path class="b-panel" fill="url(#tr-panel-${id})" d="${path(p.pts)}"/>`); });
  if(g.tanque){ const c=M(g.tanque.c[0],g.tanque.c[1]); out.push(`<circle class="b-agua" fill="url(#agua-${id})" cx="${c[0].toFixed(2)}" cy="${c[1].toFixed(2)}" r="${g.tanque.r}"/>`); }
  // tinta: calles, edificios, lotes y contorno con trazo de mano
  const tinta=[];
  tinta.push(`<path class="b-calle" fill="url(#tr-calle-${id})" fill-rule="evenodd" d="${path(g.calle.ext)}${path(g.calle.int)}"/>`);
  tinta.push(`<path class="b-calle b-aven" d="${path(g.aven)}"/>`);
  g.edif.forEach(e=>tinta.push(`<path class="b-casa b-edif-${e.k}" fill="url(#tr-panel-${id})" d="${path(e.pts)}"/>`));
  tinta.push(`<path class="b-energia" d="${g.centro.map(path).join("")}"/>`);
  g.lots.forEach(l=>tinta.push(o.det?`<path class="b-lote lt" data-l="${l.n}" tabindex="0" role="button" aria-label="${o.L.lote} ${l.n}" d="${path(l.pts)}"/>`:`<path class="b-lote lt" data-l="${l.n}" d="${path(l.pts)}"/>`));
  g.porton.muros.forEach(m=>tinta.push(`<path class="b-muro" d="M${P2(m[0])}L${P2(m[1])}"/>`));
  tinta.push(`<path class="b-hoja" d="M${P2(g.porton.hojas[0])}L${P2(g.porton.hojas[1])}"/>`);
  tinta.push(`<path class="b-contorno" d="${path(g.etapa)}"/>`);
  out.push(`<g filter="url(#tinta-${id})">${tinta.join("")}</g>`);
  g.dados.forEach(pp=>out.push(`<path class="b-dado" d="${path(pp)}"/>`));
  { const pl=g.plaza, c=pl.reduce((a,p)=>[a[0]+p[0]/pl.length,a[1]+p[1]/pl.length],[0,0]), q=M(c[0],c[1]); out.push(`<circle class="b-dado" cx="${q[0].toFixed(2)}" cy="${q[1].toFixed(2)}" r="${o.det?2:3}"/>`); }
  if(o.det) g.lots.forEach(l=>{ const q=M(l.centro[0],l.centro[1]); out.push(`<text class="b-ln" x="${q[0].toFixed(2)}" y="${(q[1]+.1).toFixed(2)}">${l.n}</text>`); });
  return out.join("");
}
function svgDetalle(g,lang,titulo){
  const L=LBL[lang]; const {X1,YS1,YN1}=g.G;
  // girado 90°: el norte apunta a la derecha y la etapa 2 queda abajo
  const M=(x,y)=>[y,x]; const id="d"+lang;
  const vb=[-22,-14,YN1+40,X1+29];
  const o=[];
  o.push(`<svg class="plano-e3" viewBox="${vb.join(" ")}" xmlns="http://www.w3.org/2000/svg" role="group" aria-label="${titulo}">`);
  o.push(defs(id,1));
  o.push(callePublica(M,id,{xini:-40,xfin:X1+60,lbl:[["s",X1*0.86,L.calleSur]]}));
  o.push(capas(g,M,{det:true,L,id,sombra:.9}));
  o.push(anillo(g,M,id,{clip:(x,y)=>x<X1+16}));
  // el anillo pasa por debajo de la avenida: se vuelve a dibujar el cruce
  { const P2=p=>{const q=M(p[0],p[1]); return q[0].toFixed(2)+","+q[1].toFixed(2);}; o.push(`<g filter="url(#tinta-${id})"><path class="b-calle b-aven" d="M${g.aven.map(P2).join("L")}Z"/></g>`);
    g.dados.forEach(pp=>o.push(`<path class="b-dado" d="M${pp.map(P2).join("L")}Z"/>`)); }
  // lindero con la etapa 2: monte natural
  const vec=[[X1,YS1],[X1,YN1],[X1+7,YN1+SN*7],[X1+7,YS1+SS*7]];
  o.push(arboles(vec,M,rng(5),{sp:5.2,rmin:1.7,rmax:2.6,sh:.9,sps:["claro","medio","oscuro"]}));
  o.push(`<text class="b-rot" x="${(YN1*0.62).toFixed(1)}" y="${(X1+12).toFixed(1)}">${L.etapa2}</text>`);
  o.push(infoIcons(g,M,L));
  const nx=YN1+12, ny=6;
  o.push(`<g class="b-norte"><path d="M${nx+4},${ny} L${nx-1.5},${ny-2} L${nx-.3},${ny} L${nx-1.5},${ny+2}Z"/><text x="${nx+7}" y="${ny+0.3}">N</text></g>`);
  const sx=YN1-22, sy=-9;
  o.push(`<g class="b-escala"><line x1="${sx}" y1="${sy}" x2="${sx+20}" y2="${sy}"/><line x1="${sx}" y1="${sy-1}" x2="${sx}" y2="${sy+1}"/><line x1="${sx+10}" y1="${sy-.7}" x2="${sx+10}" y2="${sy+.7}"/><line x1="${sx+20}" y1="${sy-1}" x2="${sx+20}" y2="${sy+1}"/><text x="${sx+24}" y="${sy+.3}">20 m</text></g>`);
  o.push(`</svg>`);
  return o.join("");
}
function svgGeneral(g,lang,titulo,desc){
  const L=LBL[lang]; const {X1,YS1,YN1}=g.G; const id="g"+lang;
  const M=(x,y)=>[x,-y];
  const P2=p=>{const q=M(p[0],p[1]); return q[0].toFixed(2)+","+q[1].toFixed(2);};
  // etapas 1 y 2 se reparten por mitades lo que queda; el corte es ilustrativo
  const k=(SS-SN)/2, mitad=(areaPol(TABLAJE)-g.G.area)/2, C=(YN0-Math.sqrt(YN0*YN0-4*k*(g.G.area+mitad)))/(2*k);
  const dentro=adentro(TABLAJE,CONFIG.r);
  const e2=[[X1,YS1],[X1,YN1],[C,YN0+SN*C],[C,SS*C]];
  const e1=[[C,SS*C],[C,YN0+SN*C]].concat(TABLAJE.slice(2));
  const recorta=pp=>pp; // el anillo se dibuja encima
  const casas=[[206,172,10,7],[229,190,13,9],[217,211,8,6]].map(([x,y,w,h])=>[x-OFF[0],y-OFF[1],w,h]);
  const o=[];
  o.push(`<svg class="plano-gral" viewBox="-14 -340 320 376" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="pg-t-${lang} pg-d-${lang}"><title id="pg-t-${lang}">${titulo}</title><desc id="pg-d-${lang}">${desc}</desc>`);
  o.push(defs(id,2.2));
  o.push(callePublica(M,id,{xini:-40,ytop:345,lbl:[["s",140,L.calleSur],["e",150,L.calleSur]],fuera:7,cls:"b-gs"}));
  o.push(`<path class="b-base" d="M${recorta(e2).map(P2).join("L")}Z"/><path class="b-base" d="M${recorta(e1).map(P2).join("L")}Z"/>`);
  const R=rng(3);
  [e2,e1].forEach(pp=>o.push(arboles(pp.map(p=>p),M,R,{sp:14,rmin:3.4,rmax:5.6,sh:1.8})));
  casas.forEach(([x,y,w,h])=>{ const pp=[[x-w/2,y-h/2],[x+w/2,y-h/2],[x+w/2,y+h/2],[x-w/2,y+h/2]]; const q=pp.map(p=>M(p[0],p[1]));
    o.push(`<path class="b-som" d="M${q.map(v=>(v[0]+2.2).toFixed(1)+","+(v[1]+2.2).toFixed(1)).join("L")}Z"/><path class="b-casa" fill="url(#tr-panel-${id})" d="M${pp.map(P2).join("L")}Z"/>`); });
  o.push(capas(g,M,{det:false,L,id,sombra:1.6}));
  o.push(anillo(g,M,id,{esc:1.7}));
  o.push(`<path class="b-calle b-aven" d="M${g.aven.map(P2).join("L")}Z"/>`);
  o.push(`<g filter="url(#tinta-${id})"><path class="b-corte" d="M${P2([C,SS*C])}L${P2([C,YN0+SN*C])}"/><path class="b-tablaje" d="M${TABLAJE.map(P2).join("L")}Z"/></g>`);
  o.push(`<text class="b-gs" x="${(222-OFF[0]).toFixed(1)}" y="${(-150+OFF[1]).toFixed(1)}">${L.casas}</text>`);
  // Bitsapiens Rural: piezas de land art y una pista para juegos y tareas a distancia, ilustrativas
  { const cx=(X1+C)/2, cy=118, q=M(cx,cy), f=v=>v.toFixed(1); let d="";
    for(let k=0;k<=120;k++){ const t=k/120*Math.PI*6, r=1.5+k*0.11; d+=(k?"L":"M")+f(q[0]+Math.cos(t)*r)+","+f(q[1]+Math.sin(t)*r); }
    o.push(`<circle class="b-lab" cx="${f(q[0])}" cy="${f(q[1])}" r="17"/><path class="b-lab-esp" d="${d}"/>`);
    for(let k=0;k<12;k++){ const t=k/12*Math.PI*2; o.push(`<circle class="b-piedra" cx="${f(q[0]+Math.cos(t)*21)}" cy="${f(q[1]+Math.sin(t)*21)}" r="1.6"/>`); }
    const a=M(cx-16,cy+52); o.push(`<rect class="b-lab" x="${f(a[0])}" y="${f(a[1])}" width="32" height="20" rx="2"/><path class="b-lab-esp" d="M${f(a[0]+4)},${f(a[1]+10)}h24M${f(a[0]+16)},${f(a[1]+3)}v14"/>`); }
  o.push(`<text class="b-gt" x="${((X1+C)/2).toFixed(1)}" y="-206">${L.e2}</text><text class="b-gs" x="${((X1+C)/2).toFixed(1)}" y="-194">${L.e2s}</text><text class="b-gs b-gs-sm" x="${((X1+C)/2).toFixed(1)}" y="-184">${L.e2t}</text>`);
  o.push(`<text class="b-gt" x="${((C+TABLAJE[3][0])/2).toFixed(1)}" y="-262">${L.e1}</text><text class="b-gs" x="${((C+TABLAJE[3][0])/2).toFixed(1)}" y="-250">${L.e1s}</text>`);
  o.push(`<text class="b-gt b-gt-on" x="${(X1/2).toFixed(1)}" y="${-(YN1+9)}">${L.etapa3}</text>`);
  o.push(`<g class="b-norte"><path d="M16,-334 L11,-320 L16,-323 L21,-320Z"/></g>`);
  o.push(`<g class="b-escala"><line x1="225" y1="12" x2="275" y2="12"/><line x1="225" y1="9" x2="225" y2="15"/><line x1="275" y1="9" x2="275" y2="15"/><text x="250" y="23">50 m</text></g>`);
  o.push(`</svg>`);
  return o.join("");
}

// Mapa conceptual de la zona: posiciones reales (lat/lng) en unidades de 100 m, dibujo simplificado
const ZL={
  es:{merida:"Mérida",aero:"Aeropuerto",kanasin:"Kanasín",acanceh:"Acanceh",seye:"Seyé",tecoh:"Tecoh",cuzama:"Cuzamá",homun:"Homún",mayapan:"Mayapán",bv:"Bosque Venado",yabucu:"Hacienda Yabucú",cuxtal:"Reserva Cuxtal",cenotes:"Cenotes",anillo:"Reserva Anillo de Cenotes (aprox.)",izamal:"Izamal →",mani:"Maní ↓",nota:"Dibujo conceptual",km:"km"},
  en:{merida:"Mérida",aero:"Airport",kanasin:"Kanasín",acanceh:"Acanceh",seye:"Seyé",tecoh:"Tecoh",cuzama:"Cuzamá",homun:"Homún",mayapan:"Mayapán",bv:"Bosque Venado",yabucu:"Hacienda Yabucú",cuxtal:"Cuxtal Reserve",cenotes:"Cenotes",anillo:"Ring of Cenotes reserve (approx.)",izamal:"Izamal →",mani:"Maní ↓",nota:"Conceptual drawing",km:"km"}
};
function svgZona(lang,titulo,desc){
  const Z=ZL[lang], id="z"+lang, f=v=>v.toFixed(1);
  const G=(lat,lng)=>[(lng+89.68)*1042,(20.99-lat)*1112];
  const pos={merida:G(20.9674,-89.6237),aero:G(20.937,-89.658),kanasin:G(20.9322,-89.5545),acanceh:G(20.8133,-89.4524),
    seye:G(20.8370,-89.3731),tecoh:G(20.7420,-89.4748),cuzama:G(20.7410,-89.3170),homun:G(20.7416,-89.2884),
    mayapan:G(20.6296,-89.4605),bv:G(20.8187,-89.4320),yabucu:G(20.8107,-89.4133),cuxtal:G(20.856,-89.61)};
  const W=470,H=440, M=(x,y)=>[x,y], R=rng(19), o=[];
  o.push(`<svg class="plano-zona" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="pz-t-${lang} pz-d-${lang}"><title id="pz-t-${lang}">${titulo}</title><desc id="pz-d-${lang}">${desc}</desc>`);
  o.push(defs(id,2.6));
  o.push(`<rect width="${W}" height="${H}" class="z-fondo"/>`);
  // Mérida y Kanasín: mancha urbana
  const blob=(cx,cy,rx,ry,n,sd)=>{const r=rng(sd);let d="";for(let i=0;i<n;i++){const a=i/n*Math.PI*2, k=.86+r()*.28; d+=(i?"L":"M")+f(cx+Math.cos(a)*rx*k)+","+f(cy+Math.sin(a)*ry*k);} return d+"Z";};
  const ciudad=blob(pos.merida[0]-14,pos.merida[1]-26,92,62,22,5), kan=blob(pos.kanasin[0]+4,pos.kanasin[1]+2,16,12,12,8);
  const enCiudad=(x,y)=>Math.hypot((x-(pos.merida[0]-14))/100,(y-(pos.merida[1]-26))/70)<1||Math.hypot((x-pos.kanasin[0])/22,(y-pos.kanasin[1])/18)<1;
  // reserva Cuxtal
  const cux=blob(pos.cuxtal[0],pos.cuxtal[1],34,26,14,11);
  // monte: árboles dispersos, lejos de pueblos y etiquetas
  const libres=Object.values(pos);
  for(let y=8;y<H-6;y+=17){ for(let x=6+((y/17)%2?8:0);x<W-4;x+=17){
    const px=x+(R()-.5)*9, py=y+(R()-.5)*9;
    if(enCiudad(px,py)) continue;
    if(libres.some(p=>Math.hypot(p[0]-px,p[1]-py)<15)) continue;
    if(R()<.38) continue;
    o.push(arbol([px,py],2.2+R()*2.2,R,.9,["claro","medio","oscuro","claro"][Math.floor(R()*4)]));
  }}
  o.push(`<path class="z-reserva" d="${cux}"/>`);
  o.push(`<path class="z-ciudad" fill="url(#tr-calle-${id})" d="${ciudad}"/><path class="z-ciudad" fill="url(#tr-calle-${id})" d="${kan}"/>`);
  // anillo de cenotes (centro aproximado del cráter de Chicxulub)
  const ac=G(21.40,-89.52), ar=760; let ad="";
  for(let x=0;x<=W;x+=6){ const dy=Math.sqrt(ar*ar-(x-ac[0])**2); ad+=(x?"L":"M")+f(x)+","+f(ac[1]+dy); }
  o.push(`<path class="z-anillo-zona" d="${ad}"/><path class="z-anillo" d="${ad}"/>`);
  // carreteras
  const via=pts=>{let d="M"+f(pts[0][0])+","+f(pts[0][1]); for(let i=1;i<pts.length;i++){const a=pts[i-1],b=pts[i],mx=(a[0]+b[0])/2+(R()-.5)*8,my=(a[1]+b[1])/2+(R()-.5)*8; d+=`Q${f(mx)},${f(my)} ${f(b[0])},${f(b[1])}`;} return d;};
  o.push(`<g filter="url(#tinta-${id})"><path class="z-ruta-b" d="${via([pos.merida,pos.kanasin,pos.acanceh,pos.tecoh,pos.mayapan])}"/><path class="z-ruta-b" d="${via([pos.acanceh,pos.cuzama,pos.homun])}"/></g>`);
  o.push(`<path class="z-ruta" d="${via([pos.merida,pos.kanasin,pos.acanceh,pos.tecoh,pos.mayapan])}"/><path class="z-ruta" d="${via([pos.acanceh,pos.cuzama,pos.homun])}"/>`);
  // cenotes
  const cen=[[pos.cuzama[0]-6,pos.cuzama[1]+14],[pos.cuzama[0]+8,pos.cuzama[1]+20],[pos.cuzama[0]-2,pos.cuzama[1]+28],[pos.homun[0]-4,pos.homun[1]+10],[pos.homun[0]+10,pos.homun[1]+4],[pos.homun[0]+6,pos.homun[1]+18],[pos.mayapan[0]+14,pos.mayapan[1]-6]];
  cen.forEach((c,i)=>o.push(`<ellipse class="z-cenote" fill="url(#agua-${id})" cx="${f(c[0])}" cy="${f(c[1])}" rx="${f(3.4+(i%3))}" ry="${f(2.6+(i%2))}"/>`));
  // pirámides y hacienda
  const pira=(c,s)=>{const [x,y]=c; let d=""; for(let k=0;k<3;k++){const w=s*(1-k*.3), h=s*.28; d+=`M${f(x-w)},${f(y-k*h)}L${f(x+w)},${f(y-k*h)}L${f(x+w*.85)},${f(y-(k+1)*h)}L${f(x-w*.85)},${f(y-(k+1)*h)}Z`;} return `<path class="z-pira" d="${d}"/>`;};
  o.push(pira([pos.acanceh[0],pos.acanceh[1]+1],6), pira([pos.mayapan[0],pos.mayapan[1]+1],7));
  const [hx,hy]=pos.yabucu; o.push(`<path class="z-casa" d="M${f(hx-4)},${f(hy+3)}L${f(hx-4)},${f(hy-2)}L${f(hx)},${f(hy-5.5)}L${f(hx+4)},${f(hy-2)}L${f(hx+4)},${f(hy+3)}Z"/>`);
  // avión
  const [px,py]=pos.aero; o.push(`<path class="z-avion" d="M${f(px-7)},${f(py)}L${f(px+7)},${f(py)}M${f(px+2)},${f(py)}L${f(px-3)},${f(py-6)}M${f(px+2)},${f(py)}L${f(px-3)},${f(py+6)}M${f(px-6)},${f(py)}L${f(px-8)},${f(py-3)}M${f(px-6)},${f(py)}L${f(px-8)},${f(py+3)}"/>`);
  // pueblos
  ["kanasin","acanceh","seye","tecoh","cuzama","homun"].forEach(k=>{const [x,y]=pos[k]; o.push(`<circle class="z-pueblo" cx="${f(x)}" cy="${f(y)}" r="3"/>`);});
  // distancias desde Bosque Venado
  const bv=pos.bv, dist=(lat,lng)=>{const dl=(lat-20.8187)*111.2, dg=(lng+89.4320)*104.2; return Math.round(Math.hypot(dl,dg));};
  [[pos.merida,dist(20.9674,-89.6237)],[[pos.cuzama[0]-2,pos.cuzama[1]+18],dist(20.7232,-89.3195)],[pos.mayapan,dist(20.6296,-89.4605)]].forEach(([q,km])=>{
    o.push(`<path class="z-dist" d="M${f(bv[0])},${f(bv[1])}L${f(q[0])},${f(q[1])}"/>`);
    const mx=bv[0]+(q[0]-bv[0])*.55, my=bv[1]+(q[1]-bv[1])*.55; o.push(`<text class="z-km" x="${f(mx)}" y="${f(my)}">${km} ${Z.km}</text>`);
  });
  // Bosque Venado
  o.push(`<circle class="z-bv-halo" cx="${f(bv[0])}" cy="${f(bv[1])}" r="13"/><circle class="z-bv" cx="${f(bv[0])}" cy="${f(bv[1])}" r="5.5"/>`);
  // rótulos
  const t=(cls,x,y,txt,anc)=>o.push(`<text class="${cls}"${anc?` style="text-anchor:${anc}"`:""} x="${f(x)}" y="${f(y)}">${txt}</text>`);
  t("z-bvt",bv[0]+4,bv[1]-20,Z.bv);
  t("z-t",pos.merida[0]+10,pos.merida[1]+4,Z.merida,"start");
  t("z-s",pos.aero[0]-6,pos.aero[1]+16,Z.aero,"start");
  t("z-s",pos.kanasin[0]+12,pos.kanasin[1]+4,Z.kanasin,"start");
  t("z-t",pos.acanceh[0]-10,pos.acanceh[1]+4,Z.acanceh,"end");
  t("z-s",pos.seye[0]+7,pos.seye[1]+4,Z.seye,"start");
  t("z-s",pos.tecoh[0]-8,pos.tecoh[1]+3,Z.tecoh,"end");
  t("z-s",pos.cuzama[0]-6,pos.cuzama[1]-7,Z.cuzama,"end");
  t("z-s",pos.homun[0]+4,pos.homun[1]-8,Z.homun,"start");
  t("z-t",pos.mayapan[0]+12,pos.mayapan[1]+4,Z.mayapan,"start");
  t("z-s",hx+7,hy+12,Z.yabucu,"start");
  t("z-s z-verde",pos.cuxtal[0],pos.cuxtal[1]+3,Z.cuxtal);
  t("z-s z-azul",pos.homun[0]-8,pos.homun[1]+40,Z.cenotes);
  t("z-s z-azul",14,ac[1]+Math.sqrt(ar*ar-(14-ac[0])**2)+14,Z.anillo,"start");
  // norte, escala y nota
  o.push(`<g class="z-norte"><path d="M${W-22},14 L${W-27},28 L${W-22},25 L${W-17},28Z"/></g>`);
  o.push(`<g class="z-escala"><line x1="${W-80}" y1="${H-18}" x2="${W-30}" y2="${H-18}"/><line x1="${W-80}" y1="${H-21}" x2="${W-80}" y2="${H-15}"/><line x1="${W-30}" y1="${H-21}" x2="${W-30}" y2="${H-15}"/><text x="${W-55}" y="${H-7}">5 ${Z.km}</text></g>`);
  // pueblos mágicos fuera del encuadre
  t("z-t z-magico",W-8,G(20.9311,-89.0179)[1]+4,Z.izamal,"end");
  t("z-t z-magico",G(20.3866,-89.3925)[0],H-24,Z.mani);
  t("z-s z-nota",8,H-8,Z.nota,"start");
  o.push(`</svg>`);
  return o.join("");
}

if(typeof module!=="undefined") module.exports={layout,CONFIG,geometria,TABLAJE,areaPol,OFF};
if(typeof module!=="undefined"&&require.main===module){
  const g=geometria();
  const T=JSON.parse(process.argv[2]||"{}");
  const A=g.acc, simp=pp=>pp.filter((_,i,a)=>i%2===0||i===a.length-1);
  const out={datos:{G:g.G,acc:A,comun:A.total-A.lotes-A.comercio,lote:CONFIG.lote,config:CONFIG,locales:g.locales.length,
    etapa:g.etapa,calles:[simp(g.calle.ext),g.aven],huecos:[simp(g.calle.int)],energia:g.centro,
    lotes:g.lots.map(l=>({n:l.n,banda:l.banda,acceso:l.acceso,frente:l.frente,fondo:l.fondo,pts:l.pts}))}};
  ["es","en"].forEach(l=>{ const t=T[l]||{}; out[l]={detalle:svgDetalle(g,l,t.detalle||""),general:svgGeneral(g,l,t.general||"",t.general_desc||""),zona:svgZona(l,t.zona||"",t.zona_desc||"")}; });
  process.stdout.write(JSON.stringify(out));
}
