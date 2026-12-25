// Interacción de todas las páginas: calculadora, filtros y fotos.
function iniciar(){
  const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
  const cop=n=>'$'+Math.round(n).toLocaleString('es-CO');
  const caja=$('.calc');
  if(caja){
    const d=JSON.parse(caja.dataset.plan), cant=new Map(); let item;
    const hoy=new Date(), iso=new Date(hoy-hoy.getTimezoneOffset()*6e4).toISOString().slice(0,10);
    const fecha=$('#fecha',caja); fecha.min=iso;
    const calcular=()=>{
      const ad=cant.get('ad')||0, op=$('#opcion',caja), hora=$('#hora',caja), nin=d.kids.map((k,i)=>[k[0],k[1],cant.get('k'+i)||0]).filter(k=>k[2]);
      const base=op&&d.opcp?d.opcp[op.selectedIndex][1]:d.p;
      let total=0, pagan=ad, duda=false;
      if(d.par) total=Math.floor(ad/2)*d.par+(ad%2)*base; else total=ad*base;
      for(const [,v,n] of nin){ if(v===null) duda=true; else if(v){ total+=n*(v<1?Math.round(base*v):v); pagan+=n; } }
      const caj=$('.tot',caja);
      if(!d.grupo){
        $('b',caj).textContent=cop(total);
        const ab=d.c==='sai'?30000*pagan:total/2;
        $('span',caj).textContent=`Separas con ${cop(ab)} y pagas ${cop(total-ab)} el día del plan.`+(duda?' El valor de los menores marcados te lo confirmamos por WhatsApp.':'');
      }
      const f=fecha.value?fecha.value.split('-').reverse().join('/'):'por definir';
      let m=`Hola, quiero ${d.grupo?'cotizar':'reservar'} ${d.n} (${d.ciudad}).\nFecha: ${f}`;
      if(op) m+=`\nOpción: ${op.value}`; if(hora) m+=`\nHora: ${hora.value}`;
      m+=`\n${d.grupo?'Personas':'Adultos'}: ${ad}`; for(const [k,,n] of nin) m+=`\nNiños de ${k}: ${n}`.replace('Niños de Menores','Menores');
      if(!d.grupo) m+=`\nTotal en la página: ${cop(total)}${duda?' + menores por confirmar':''}`;
      item={id:d.id,n:d.n,c:d.c,u:d.u,f:d.f,fecha:fecha.value,hora:hora?hora.value:'',opcion:op?op.value:'',adultos:ad,ninos:nin.map(([k,,n])=>({k,n})),total:d.grupo?0:total,abono:d.grupo?0:(d.c==='sai'?30000*pagan:total/2),confirmar:!!(duda||d.grupo)};
      $('.btn',caja).href='https://wa.me/573222123751?text='+encodeURIComponent(m);
    };
    $$('.paso',caja).forEach(p=>{const k=p.dataset.k,min=+p.dataset.min,o=$('output',p);cant.set(k,+o.textContent);
      $$('button',p).forEach(b=>b.onclick=()=>{const v=Math.min(40,Math.max(min,cant.get(k)+ +b.value));cant.set(k,v);o.textContent=v;calcular();});});
    $$('input,select',caja).forEach(e=>e.onchange=calcular); calcular();
    const mas=$('.sumar',caja);
    if(mas&&window.Carrito){ mas.hidden=false; mas.onclick=()=>{Carrito.agregar(item);mas.textContent='Agregado al carrito';setTimeout(()=>mas.textContent='Agregar al carrito',2500);}; }
  }
  const filtro=$('.filtro');
  if(filtro){
    const lista=$('#lista'), cs=$$('.card',lista);
    filtro.onclick=e=>{const b=e.target.closest('button');if(!b)return;$$('button',filtro).forEach(x=>x.setAttribute('aria-pressed',x===b));cs.forEach(c=>c.hidden=b.value&&!c.dataset.tag.split(' ').includes(b.value));};
    $('select',filtro).onchange=e=>{const v=e.target.value;[...cs].sort((a,b)=>v==='p'?a.dataset.p-b.dataset.p:v==='m'?b.dataset.p-a.dataset.p:a.dataset.i-b.dataset.i).forEach(c=>lista.append(c));};
  }
  const vis=$('.vis');
  if(vis){ $$('.tira button').forEach(b=>b.onclick=()=>{const i=$('img',b),g=$('img',vis);g.src=i.dataset.g;g.alt=i.alt;$('p',vis).textContent=$('span',b).textContent;vis.showModal();});
    vis.onclick=e=>{if(e.target===vis||e.target.closest('button'))vis.close();}; }
}
if(!window.MUESTRA) iniciar();
/* carga en celular */
document.querySelectorAll('video[data-auto]').forEach(v=>{if(matchMedia('(prefers-reduced-motion:reduce)').matches||!('IntersectionObserver'in window))return;new IntersectionObserver(e=>e[0].isIntersecting?v.play().catch(()=>{}):v.pause(),{threshold:.25}).observe(v)});
