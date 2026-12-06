/* Prueba de comportamiento: Node ejecuta app.js; los elementos DOM son dobles. */
const fs=require("node:fs"), vm=require("node:vm"), path=require("node:path"), assert=require("node:assert/strict");
const root=path.join(__dirname,"../pico/www");
const source=name=>fs.readFileSync(path.join(root,name),"utf8");
class Element {
  constructor(tag="div"){this.tag=tag;this.children=[];this.style={};this.classList={toggle(){}};this.textContent="";}
  append(...els){this.children.push(...els);}
  replaceChildren(){this.children=[];}
  setAttribute(k,v){this[k]=v;}
  get firstChild(){return this.children[0];}
  get lastChild(){return this.children.at(-1);}
  set innerHTML(s){this.children=[...s.matchAll(/<(b|span|strong|canvas|p|h3)(?:\s[^>]*|)>/g)].map(m=>new Element(m[1]));}
  querySelector(k){return this.children.find(el=>el.tag===k);}
  querySelectorAll(k){return this.children.filter(el=>el.tag===k);}
  getContext(){return new Proxy({},{get:()=>()=>{}});}
  get valueAsNumber(){return Number(this.value);}
}
async function run(demo){
  const ids=new Map([...source("index.html").matchAll(/id="([^"]+)"/g)].map(m=>[m[1],new Element()]));
  const el=id=>{assert(ids.has(id),id);return ids.get(id);}, cache=new Map();
  let timer,now=0,seq=1,offline=false, calls=0;
  const s={seq,ms:900,boot:"test",imu:null,lux:12,luz:"baja luz",descenso:false,posible:false,eventos:[[1,300,"Iluminación · baja luz"]],
    canales:[{cm:20,modo:"continua",estado:"válida",pin:true},{cm:null,modo:"apagado",estado:"inválida",pin:false},{cm:270,modo:"apagado",estado:"fuera de rango",pin:false}]};
  const config=JSON.parse(require("node:child_process").execFileSync(process.env.PYTHON||"python",["-c","import json,logica;print(json.dumps(logica.DEFAULT))"],{cwd:path.join(root,"..")}));
  const ctx={document:{getElementById:el,createElement:t=>new Element(t),createElementNS:(_,t)=>new Element(t),body:new Element(),head:new Element()},
    location:{search:demo?"?demo=1":""},localStorage:{getItem:k=>cache.get(k),setItem:(k,v)=>cache.set(k,v)},
    URLSearchParams,AbortController,performance:{now:()=>now},devicePixelRatio:1,
    window:{addEventListener(){}},setTimeout:(fn,ms)=>{if(ms===600)timer=fn;},clearTimeout(){},
    fetch:async(p,o)=>{calls++;if(offline)throw Error();if(o.method==="POST")Object.assign(config,JSON.parse(o.body));
      return {ok:true,json:async()=>p==="/api/state"?{...s,seq}:config};}};
  vm.createContext(ctx);
  ctx.document.head.append=script=>{assert.equal(script.src,"demo.js");vm.runInContext(source("demo.js"),ctx);script.onload();};
  vm.runInContext(source("app.js"),ctx);
  await new Promise(setImmediate);
  if(demo){assert.equal(calls,0);assert.match(el("conn").textContent,/Demostración/);return;}
  assert.match(el("conn").textContent,/Conectado/);
  assert.deepEqual(el("ranges").children.map(c=>c.querySelector("strong").textContent),["20 cm","—","270 cm"]);
  assert.deepEqual(el("dots").children.map(d=>d.style.display),["","none","none"]);
  assert.equal(el("events").children.length,1);
  vm.runInContext("inputs.bajo.value=85",ctx);
  await el("form").onsubmit({preventDefault(){}});
  assert.equal(config.bajo,85);assert.match(el("feedback").textContent,/guardados/);
  now=4001;await timer();assert.match(el("conn").textContent,/detenidos/);
  assert.equal(el("ranges").children[0].querySelector("strong").textContent,"—");
  offline=true;await timer();assert.match(el("conn").textContent,/Sin conexión/);
  offline=false;seq++;await timer();assert.match(el("conn").textContent,/Conectado/);
  assert.equal(el("events").children.length,1);
}
(async()=>{await run(false);await run(true);console.log("Interfaz: datos, mapa, eventos, ajuste, caducidad, reconexión y demo aislada: OK");})().catch(e=>{console.error(e);process.exitCode=1;});
