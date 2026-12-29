{
const $=id=>document.getElementById(id),sv=document.documentElement.lang==='sv';
const num=(v,d)=>v.toLocaleString(sv?'sv-SE':'en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
const NS='http://www.w3.org/2000/svg',PA=Math.PI/9,inv=a=>Math.tan(a)-a;

/* Outline of a spur gear, module 1, 20° involute, tooth 0 pointing along +x. */
const gear=(z,bore)=>{
  const rp=z/2,rb=rp*Math.cos(PA),ra=rp+1,rf=rp-1.25,half=Math.PI/2/z-.04/rp+inv(PA),pts=[];
  const at=r=>half-(r>rb?inv(Math.acos(rb/r)):0),r0=Math.max(rb,rf);
  for(let i=0;i<z;i++){
    const c=i*2*Math.PI/z,put=(r,a)=>pts.push((r*Math.cos(c+a)).toFixed(3)+' '+(r*Math.sin(c+a)).toFixed(3));
    put(rf,-at(r0));
    for(let k=0;k<=7;k++){const r=r0+(ra-r0)*k/7;put(r,-at(r))}
    for(let k=7;k>=0;k--){const r=r0+(ra-r0)*k/7;put(r,at(r))}
    put(rf,at(r0));
  }
  return 'M'+pts.join('L')+'Z M'+bore+' 0A'+bore+' '+bore+' 0 1 0 '+-bore+' 0A'+bore+' '+bore+' 0 1 0 '+bore+' 0Z';
};
const svg=$('rig');
if(svg){
  const el=(n,c)=>{const e=document.createElementNS(NS,n);e.setAttribute('class',c);svg.append(e);return e};
  svg.replaceChildren();
  const g1=el('path','g g1'),g2=el('path','g g2'),p1=el('circle','pc'),p2=el('circle','pc'),d=el('path','dim');
  d.setAttribute('fill','none');
  let z1,z2,a,turn=0,last=0,seen=true;
  const still=matchMedia('(prefers-reduced-motion: reduce)');
  const pose=()=>{
    const deg=180/Math.PI;
    g1.setAttribute('transform','rotate('+turn*deg+')');
    g2.setAttribute('transform','translate('+a+' 0) rotate('+(180+180/z2-turn*deg*z1/z2)+')');
  };
  const draw=()=>{
    z1=+$('z1').value;z2=+$('z2').value;a=(z1+z2)/2;
    $('o1').textContent=z1;$('o2').textContent=z2;
    g1.setAttribute('d',gear(z1,Math.min(3,z1*.16)));g2.setAttribute('d',gear(z2,Math.min(3,z2*.16)));
    p1.setAttribute('r',z1/2);p2.setAttribute('r',z2/2);p2.setAttribute('cx',a);
    const r=Math.max(z1,z2)/2+1,w0=z1/2+1+a+z2/2+1,s=Math.max(w0*1.1,r*2*1.12*1.6),h=s/1.6,t=s/70;
    svg.setAttribute('viewBox',[(a+z2/2-z1/2)/2-s/2,-h/2,s,h].join(' '));
    d.setAttribute('d','M0 '+-t+'V'+t+'M'+a+' '+-t+'V'+t+'M0 0H'+a);
    $('ratio').textContent=num(z2/z1,2)+' : 1';
    $('dist').textContent=num(a,1)+' mm';
    $('od').textContent=num(z1+2,0)+' / '+num(z2+2,0)+' mm';
    pose();
  };
  const step=t=>{
    if(seen&&!still.matches&&!document.hidden){turn=(turn+Math.min(t-last,50)*.00035*24/z1)%(2*Math.PI*z2);pose()}
    last=t;requestAnimationFrame(step);
  };
  $('z1').addEventListener('input',draw);$('z2').addEventListener('input',draw);
  const io=new IntersectionObserver(e=>{seen=e[0].isIntersecting});io.observe(svg);
  draw();requestAnimationFrame(step);
}

/* Module of an old gear: m = OD / (z + 2), nearest DIN 780 module. */
const STD=[.2,.25,.3,.4,.5,.6,.8,1,1.25,1.5,2,2.5,3,4,5,6,8,10,12,
  .22,.28,.35,.45,.55,.7,.9,1.125,1.375,1.75,2.25,2.75,3.5,4.5,5.5,7,9,11].sort((x,y)=>x-y);
const T=sv?{
  big:m=>'Modul '+m,near:(s,p)=>'Närmaste standardmodul är '+s+' ('+p+' % ifrån).',
  ok:'Det stämmer bra. Använd standardmodulen.',mid:'Ganska nära. Mät en gång till innan du skriver ut.',
  bad:'Ingen standardmodul passar. Räkna kuggarna igen, eller så är hjulet gjort med tummått eller ändrad kuggform.',
  odd:o=>'Udda kuggantal: skjutmåttet når inte riktigt över två toppar, så ytterdiametern räknas som '+o+' mm.',
  dp:n=>'Måttet passar också tumstorleken DP '+n+', som är vanlig på amerikanska kugghjul.',
  err:'Fyll i en diameter i millimeter och minst 5 kuggar.'
}:{
  big:m=>'Module '+m,near:(s,p)=>'The nearest standard module is '+s+' ('+p+'% off).',
  ok:'That is a good match. Use the standard module.',mid:'Fairly close. Measure once more before you print.',
  bad:'No standard module fits. Count the teeth again, or the gear may use inch sizes or a modified tooth shape.',
  odd:o=>'Odd tooth count: calipers cannot span two opposite tips, so the outer diameter is corrected to '+o+' mm.',
  dp:n=>'It also fits the inch size DP '+n+', common on American gears.',
  err:'Enter a diameter in millimetres and at least 5 teeth.'
};
const out=$('out');
if(out){
  const run=()=>{
    const m0=parseFloat($('d').value.replace(',','.')),z=Number($('z').value),lines=[];
    if(!(m0>0&&m0<5000&&Number.isInteger(z)&&z>=5&&z<=1000)){lines.push(T.err)}
    else{
      const od=z%2?m0/Math.cos(Math.PI/2/z):m0,m=od/(z+2);
      const s=STD.reduce((b,x)=>Math.abs(x-m)<Math.abs(b-m)-1e-9?x:b),p=Math.abs(m-s)/s*100;
      lines.push(T.big(num(m,3)),T.near(s.toLocaleString(sv?'sv-SE':'en-US',{maximumFractionDigits:3}),num(p,1)),p<=1.5?T.ok:p<=4?T.mid:T.bad);
      const dp=[8,10,12,16,20,24,32,48,64].find(n=>Math.abs(25.4/m-n)/n<.006);
      if(dp&&p>.6)lines.push(T.dp(dp));
      if(z%2)lines.push(T.odd(num(od,2)));
    }
    out.replaceChildren(...lines.map((t,i)=>{const e=document.createElement('p');e.textContent=t;if(!i&&lines.length>1)e.className='big';return e}));
  };
  $('d').addEventListener('input',run);$('z').addEventListener('input',run);run();
}
}
