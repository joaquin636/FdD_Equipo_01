"use strict";
const $ = id => document.getElementById(id);
const demo = new URLSearchParams(location.search).get("demo") === "1";
const names = ["Izquierdo", "Frontal", "Derecho"];
const groups = [
  ["Distancia · límite superior (cm)", [["d0","Continua",2.1,400],["d1","Muy rápida",2.1,400],["d2","Rápida",2.1,400],["d3","Moderada",2.1,400],["d4","Lenta",2.1,400]]],
  ["Luminosidad", [["oscuro","Ambiente oscuro (lx)",1,5000],["bajo","Baja luz (lx)",2,20000],["margen","Histéresis (lx)",1,2000],["descenso","Descenso (%)",10,90],["luz_ms","Persistencia (ms)",300,10000]]],
  ["Posible caída · experimental", [["roll_base","Roll erguido (°)",-180,180],["pitch_base","Pitch erguido (°)",-90,90],["impacto","Impacto (g)",1.1,7],["inclinacion","Inclinación (°)",10,85],["postura_ms","Postura (ms)",100,5000],["ventana_ms","Ventana (ms)",500,10000],["pausa_ms","Rearme (ms)",1000,120000]]]
];
const channels = names.map(name => {
  const row = document.createElement("div");
  row.className = "row";
  row.innerHTML = '<div><b></b><span></span></div><div><strong>—</strong><span></span></div>';
  row.querySelector("b").textContent = name;
  $("ranges").append(row);
  return row;
});
const dots = names.map(() => {
  const dot = document.createElementNS("http://www.w3.org/2000/svg","circle");
  dot.setAttribute("r","6"); dot.style.display="none"; $("dots").append(dot); return dot;
});
const inputs = {};
for (const [title, fields] of groups) {
  const fs = document.createElement("fieldset"), legend = document.createElement("legend");
  legend.textContent = title; fs.append(legend);
  for (const [key, label, min, max] of fields) {
    const el = document.createElement("input"), box = document.createElement("label");
    Object.assign(el,{type:"number",min,max,step:"any",required:true});
    box.append(label,el); fs.append(box); inputs[key]=el;
  }
  $("fields").append(fs);
}
function restore(key, fallback) {
  try {return JSON.parse(localStorage.getItem(key)) ?? fallback;} catch {return fallback;}
}
function store(key, value) {try {localStorage.setItem(key,JSON.stringify(value));} catch {}}
$("contrast").checked = restore("vest-contrast",false);
function contrast(){document.body.classList.toggle("high",$("contrast").checked);}
contrast();
$("contrast").onchange = () => {contrast();store("vest-contrast",$("contrast").checked);drawPlots();};
let cfg=null, online=false, saving=false, boot=null, sequence=null, lastNew=0, interrupted=false;
let history = demo ? [] : restore("vest-events",[]);
const samples=[];
const plots=[
  ["Distancias","cm",["Izq","Frente","Der"],s=>s.canales.map(c=>c.cm)],
  ["Luminosidad","lx",["Luz"],s=>[s.lux]],
  ["Movimiento","g",["Aceleración total"],s=>[s.imu?.g ?? null]]
].map(([name,unit,keys,read])=>{
  const card=document.createElement("article");
  card.innerHTML="<h3></h3><canvas aria-hidden='true'></canvas><p></p><p></p>";
  card.firstChild.textContent=name; $("plots").append(card);
  card.children[2].textContent=keys.join(" / ")+" · "+unit;
  return {canvas:card.children[1],info:card.lastChild,unit,keys,read};
});
function drawPlots(){
  for(const p of plots){
    const cv=p.canvas, w=cv.clientWidth||260, h=90, scale=devicePixelRatio||1;
    cv.width=w*scale; cv.height=h*scale;
    const ctx=cv.getContext("2d"); ctx.scale(scale,scale);
    const rows=samples.map(s=>s?p.read(s):p.keys.map(()=>null));
    const nums=rows.flat().filter(Number.isFinite), hi=Math.max(1,...nums);
    ctx.strokeStyle="#536a6a";ctx.beginPath();ctx.moveTo(2,86);ctx.lineTo(w,86);ctx.stroke();
    p.keys.forEach((_,k)=>{
      ctx.strokeStyle=["#91edd0","#ffca85","#a6bdff"][k];
      ctx.setLineDash([[],[6,3],[2,3]][k]);ctx.lineWidth=2;ctx.beginPath();let gap=true;
      rows.forEach((v,i)=>{if(v[k]==null){gap=true;return;}
        const x=2+i*(w-4)/Math.max(1,rows.length-1), y=84-v[k]/hi*79;
        if(gap)ctx.moveTo(x,y);else ctx.lineTo(x,y);gap=false;
      });ctx.stroke();
    });
    p.info.textContent=nums.length?"Mín. "+Math.min(...nums)+" · Máx. "+Math.max(...nums)+" "+p.unit:"Sin muestras válidas";
  }
}
window.addEventListener("resize",drawPlots);
function events(s){
  const known=new Set(history.map(x=>x.key));
  let changed=false;
  for(const [id,t,msg] of s.eventos){
    const key=s.boot+"/"+id;
    if(known.has(key))continue;
    history.unshift({key,msg,time:Date.now()-(s.ms-t)});changed=true;
  }
  history=history.slice(0,80);
  if(changed&&!demo)store("vest-events",history);
  $("events").replaceChildren();
  for(const e of history){
    const li=document.createElement("li"), time=document.createElement("time");
    time.textContent=new Date(e.time).toLocaleString("es-PE"); li.append(time,e.msg);$("events").append(li);
  }
  if(!history.length)$("events").textContent="Sin alertas registradas.";
}
function render(s){
  const warn=[];
  channels.forEach((row,i)=>{
    const c=s?.canales[i], cm=c?.cm, spans=row.querySelectorAll("span");
    row.querySelector("strong").textContent=cm==null?"—":cm+" cm";
    spans[0].textContent=c?.estado??"sin datos";
    spans[1].textContent=c?c.modo+" · "+(c.pin?"pulso ON":"pulso OFF"):"orden desconocida";
    const show=cm!=null && c.estado==="válida", dot=dots[i];
    dot.style.display=show?"":"none";
    if(show){
      const r=34+Math.min(1,cm/(cfg?.dist[4]??250))*100, angle=[-1.04,0,1.04][i];
      dot.setAttribute("cx",170+Math.sin(angle)*r); dot.setAttribute("cy",155-Math.cos(angle)*r);
    }
  });
  $("lux").textContent=s?.lux??"—"; $("light").textContent=s?.luz??"Sin datos actuales";
  const m=s?.imu;
  $("angles").textContent=m?"Roll "+m.roll+"°　 Pitch "+m.pitch+"°":"Roll —　 Pitch —";
  $("axes").textContent=m?"Aceleración (g)　"+m.a.join(" / ")+"　 ·　 Giro (°/s)　"+m.w.join(" / "):"Sin lectura del MPU6050";
  if(s?.posible)warn.push("⚠ Posible caída · detección experimental");
  if(["oscuro","baja luz"].includes(s?.luz))warn.push("⚠ "+s.luz);
  if(s?.descenso)warn.push("↓ Disminución significativa de luz");
  if(s?.canales.some(c=>c.estado==="inválida"))warn.push("Canal sin eco válido · distancia desconocida");
  $("warning").textContent=warn.join("　·　");
}
async function request(path, cfg){
  if(demo)return window.SmartDemo.request(path,cfg);
  const abort=new AbortController(), timer=setTimeout(()=>abort.abort(),2500);
  try{
    const options={cache:"no-store",signal:abort.signal};
    if(cfg)Object.assign(options,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(cfg)});
    const r=await fetch(path,options);
    if(!r.ok)throw Error("HTTP "+r.status);
    return await r.json();
  }finally{clearTimeout(timer);}
}
function fill(c){
  cfg=c;
  Object.entries(inputs).forEach(([k,input])=>input.value=k[0]==="d"&&k.length===2?c.dist[+k[1]]:c[k]);
}
$("form").onsubmit=async e=>{
  e.preventDefault(); if(saving||!online)return;
  const next={dist:[]};
  for(const [k,el] of Object.entries(inputs)){
    if(/^d\d$/.test(k))next.dist.push(el.valueAsNumber);else next[k]=el.valueAsNumber;
  }
  if(next.dist.some((x,i)=>x<=(i?next.dist[i-1]:2))||next.oscuro+next.margen>=next.bajo||next.postura_ms>=next.ventana_ms){
    $("feedback").textContent="Revisa el orden de distancias, oscuro + margen < baja luz y postura < ventana.";return;
  }
  saving=true;$("save").disabled=true;
  try{fill(await request("/api/config",next));$("feedback").textContent=demo?"Aplicado a la demostración.":"Ajustes guardados en la Pico W.";}
  catch{$("feedback").textContent="No se confirmó el guardado. Comprueba la conexión y vuelve a consultar.";}
  finally{saving=false;$("save").disabled=!online;}
};
function stale(label){
  online=false;$("conn").textContent=label;$("save").disabled=true;render(null);
  if(!interrupted){samples.push(null);if(samples.length>120)samples.shift();interrupted=true;drawPlots();}
}
async function poll(){
  try{
    const s=await request("/api/state");
    if(!Array.isArray(s.canales)||s.canales.length!==3||!Number.isInteger(s.seq))throw Error("Formato");
    if(boot!==s.boot){cfg=null;samples.length=0;sequence=null;boot=s.boot;}
    if(sequence!==s.seq){
      sequence=s.seq;lastNew=performance.now();online=true;interrupted=false;
      render(s);events(s);samples.push(s);if(samples.length>120)samples.shift();drawPlots();
      $("conn").textContent=demo?"◈ Demostración":"● Conectado";
      $("stamp").textContent="Última lectura · "+new Date().toLocaleTimeString("es-PE");
    }else if(performance.now()-lastNew>3000)stale("Ⅱ Datos detenidos");
    if(!cfg)fill(await request("/api/config"));
    $("save").disabled=!online||saving;
  }catch{stale("○ Sin conexión");}
  setTimeout(poll,600);
}
if(demo){
  $("demoBanner").hidden=false;$("demoLink").hidden=true;
  const script=document.createElement("script");script.src="demo.js";script.onload=()=>{$("example").onclick=window.SmartDemo.ejemplo;poll();};
  script.onerror=()=>stale("Demostración no disponible");document.head.append(script);
}else {events({eventos:[]});poll();}
drawPlots();
