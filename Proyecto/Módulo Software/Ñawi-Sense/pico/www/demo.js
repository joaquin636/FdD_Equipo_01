/* Solo se carga con ?demo=1. Nunca solicita datos ni escribe en la Pico. */
window.SmartDemo=(()=>{
  const start=Date.now(), log=[];
  let cfg={dist:[20,50,100,150,250],oscuro:10,bajo:60,margen:5,descenso:55,luz_ms:2000,
    roll_base:0,pitch_base:0,impacto:2.5,inclinacion:55,postura_ms:700,ventana_ms:2500,pausa_ms:15000};
  let ejemploHasta=0, eventId=0;
  function registrar(ms,msg){log.push([++eventId,ms,msg]);if(log.length>24)log.shift();}
  function ejemplo(){const ms=Date.now()-start;if(ms<ejemploHasta)return;ejemploHasta=ms+cfg.pausa_ms;registrar(ms,"Ejemplo · posible caída");}
  let seq=0,last="normal",candidate="",since=0;
  const modes=["continua","muy rápida","rápida","moderada","lenta","apagado"];
  function request(path,next){
    if(path==="/api/config"){if(next)cfg=next;return cfg;}
    const ms=Date.now()-start,t=ms/1000;
    const lux=Math.round(90+87*Math.cos(t/5));
    const target=lux<=cfg.oscuro||(last==="oscuro"&&lux<cfg.oscuro+cfg.margen)?"oscuro":
      lux<=cfg.bajo||(last!=="normal"&&lux<cfg.bajo+cfg.margen)?"baja luz":"normal";
    if(target!==candidate){candidate=target;since=ms;}
    if(target!==last&&ms-since>=cfg.luz_ms){last=target;registrar(ms,"Ejemplo · iluminación "+last);}
    return {boot:"demo",seq:++seq,ms,lux,luz:last,descenso:false,posible:ms<ejemploHasta,eventos:log,
      canales:[0,2,4].map(f=>{
        const cm=Math.round(145+135*Math.sin(t/4+f));
        let b=cfg.dist.findIndex(x=>cm<=x);if(b<0)b=5;
        const p=[0,140,260,500,900,0][b];
        return {cm,estado:b===5?"fuera de rango":"válida",modo:modes[b],pin:b===0||Boolean(p&&ms%p<p/2)};
      }),imu:{a:[0,+(0.1*Math.sin(t)).toFixed(2),1],w:[0,Math.round(6*Math.cos(t)),0],
        g:+Math.hypot(1,0.1*Math.sin(t)).toFixed(3),roll:Math.round(5.7*Math.sin(t)),pitch:0}};
  }
  return {request,ejemplo};
})();
