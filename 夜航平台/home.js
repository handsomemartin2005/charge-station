// Static geography and station relief are cached separately from the moving currents.
;(()=>{
const sky=$('#sky'),base=$('#terrain'),fx=$('#current'),p=base.getContext('2d'),c=fx.getContext('2d'),tau=2*Math.PI;
const k=111*Math.cos(40*Math.PI/180),pts=dShapes.flat(2),xs=pts.map(v=>v[0]*k),ys=pts.map(v=>v[1]*111);
const mx=(Math.min(...xs)+Math.max(...xs))/2,my=(Math.min(...ys)+Math.max(...ys))/2;
const models=$('#chargers'),g=models.getContext('2d');
const hubs=[[116.35,40.00],[115.95,40.45],[116.81,40.39],[117.09,40.13],[116.66,39.68],[115.89,39.82]].map(([lon,lat])=>{
 const d=a=>(a[0]-lon*k)**2+(a[1]-lat*111)**2;return homeCells.reduce((u,v)=>d(u)<d(v)?u:v)
});
const edges=[[1,0],[0,2],[2,3],[3,0],[0,4],[4,5],[5,1]];
let w,h,s,cx,cy,tilt,flat=false,nodes=[],routes=[],frame=0,focus=-1,phase=640,last=0;
const project=(x,y)=>[cx+(x-mx)*s,cy+(my-y)*s*tilt];
function line(g,a,b,color,width=1){g.beginPath();g.moveTo(...a);g.lineTo(...b);g.strokeStyle=color;g.lineWidth=width;g.stroke()}
function oval(g,x,y,r,color,ratio=1,stroke=0){g.beginPath();g.ellipse(x,y,r,r*ratio,0,0,tau);if(stroke){g.lineWidth=stroke;g.strokeStyle=color;g.stroke()}else{g.fillStyle=color;g.fill()}}
// Axonometric solid model. The origin is the centre of the charging pad.
function station([x,y,scale],central){
 g.save();g.translate(x,y);g.scale(scale,scale);g.lineJoin='round';g.lineCap='round';
 const accent=central?'#ffbe56':'#36fada',light=central?'#fff0a2':'#bafffc';
 const pt=(u,v,z)=>[.88*u-.62*v,.29*u+.42*v-z];
 function face(points,color){g.beginPath();for(const q of points)g.lineTo(...pt(...q));g.closePath();g.fillStyle=color;g.fill()}
 function block(u,v,z,a,b,h,front,side,top){
  const U=u+a,V=v+b,Z=z+h;
  face([[u,V,z],[U,V,z],[U,V,Z],[u,V,Z]],front);
  face([[U,V,z],[U,v,z],[U,v,Z],[U,V,Z]],side);
  face([[u,v,Z],[U,v,Z],[U,V,Z],[u,V,Z]],top)
 }
 function metal(from,to){const grad=g.createLinearGradient(-20,0,19,0);grad.addColorStop(0,from);grad.addColorStop(1,to);return grad}
 oval(g,0,5,36,'#00193396',.46);oval(g,0,3,38,accent+'78',.47,1);
 block(-22,-17,0,44,34,4,'#135584','#0b355b','#2a6998');
 block(-22,-17,4,44,34,1.5,accent,accent,light);
 block(-22,-17,5.5,44,34,2,'#1a6a99','#115377',metal('#497dac','#14395c'));
 for(const i of [-17,17])line(g,pt(i,3,7.6),pt(i,14,7.6),'#9ecfed',1.4);
 block(-13,-11,7.5,26,19,5,'#132944','#091d38','#5685a0');
 block(-12,-10,12.5,24,17,41,metal('#faffff','#82c4e3'),'#4387ad','#eaffff');
 block(-12,-10,53.5,24,17,2,accent,accent,light);
 block(-12,-10,55.5,24,17,3,'#d5f4ff','#76b2d1','#f3ffff');
 block(-10,7,32,20,1,19,'#061e36','#12405d','#235579');
 block(-7,8,40,14,.4,8,'#156184','#156184','#437490');
 for(let i=0;i<4;i++)block(-5.5+i*3,8.5,41.5,2,.2,5,i<3?accent:'#4897af',accent,light);
 line(g,pt(-6,8.2,36),pt(1,8.2,36),'#b8eaff',1.3);oval(g,...pt(6,8.2,36),1.35,accent);
 face([[2,7.2,31],[-5,7.2,22],[0,7.2,22],[-2,7.2,15],[6,7.2,25],[1,7.2,25]],'#085481');
 for(let i=0;i<3;i++)line(g,pt(12.1,-7,16+i*2),pt(12.1,2,16+i*2),'#144064',1);
 const cable=new Path2D('M 14 -24 C 20 -21 13 -5 23 -5 C 33 -5 30 -30 25 -34 L 21 -39');
 g.strokeStyle='#041528';g.lineWidth=4.5;g.stroke(cable);g.strokeStyle='#679cb9';g.lineWidth=1;g.stroke(cable);
 line(g,[13,-40],[21,-39],'#07172b',6);line(g,[20,-39],[25,-31],'#0b1d36',7);line(g,[20,-40],[25,-33],accent,3.5);
 g.restore()
}
function glow(g,x,y,r,col){const grad=g.createRadialGradient(x,y,0,x,y,r);grad.addColorStop(0,col);grad.addColorStop(1,'transparent');g.fillStyle=grad;g.fillRect(x-r,y-r,r*2,r*2)}
function build(){
 if(view!=='home')return;
 w=sky.clientWidth;h=sky.clientHeight;if(!w||!h)return;
 const mobile=sky.offsetHeight<$('#home').clientHeight-50,dpr=Math.min(devicePixelRatio,2);
 for(const a of [base,fx,models]){a.width=w*dpr;a.height=h*dpr;a.getContext('2d').scale(dpr,dpr)}
 tilt=flat?1:.69;cx=w*(mobile?.5:.671);cy=h*(mobile?.52:.492);s=Math.min(w*(mobile?.93:.593)/185,h*.83/(181*tilt));
 const radius=103*s;
 for(let i=-50;i<=50;i++){for(const sign of [-1,1])line(p,[cx+(i*9-220)*s,cy-sign*110*s*tilt],[cx+(i*9+220)*s,cy+sign*110*s*tilt],i%5?'#227ec426':'#227ec444',.8)}
 for(const r of [1,1.04,1.23,1.55])oval(p,cx,cy+8,radius*r,'#31bdf343',tilt,1);
 for(let i=0;i<240;i++){let a=i*tau/240;const at=r=>[cx+Math.cos(a)*r,cy+8+Math.sin(a)*r*tilt];line(p,at(radius),at(radius+(i%10?3:10)),i%10?'#478ed588':'#68effbcc',1.3)}
 const paths=dShapes.map(rings=>{const path=new Path2D();for(const ring of rings){ring.forEach(([x,y],i)=>path[i?'lineTo':'moveTo'](...project(x*k,y*111)));path.closePath()}return path});
 const all=new Path2D();paths.forEach(r=>all.addPath(r));const depth=flat?0:Math.round(4*s);
 p.lineJoin='round';for(let i=depth+5;i>0&&!flat;i--){p.save();p.translate(0,i);p.fillStyle=i>depth?'#021c3b':'#075a93';p.fill(all);p.strokeStyle=i===depth+5?'#1ce6ff':i===depth?'#33abfb':'#063d7b';p.lineWidth=1.4;p.stroke(all);p.restore()}
 p.save();p.shadowBlur=15;p.shadowColor='#00cdff';p.strokeStyle='#5befff';p.lineWidth=2.1;p.stroke(all);p.restore();
 paths.forEach((r,i)=>{p.fillStyle=['#063963','#084570','#05375e','#05335b'][i%4];p.fill(r);p.strokeStyle='#43d8ffb0';p.lineWidth=1.1;p.stroke(r)});
 p.save();p.clip(all);
 glow(p,...project(116.4*k,39.95*111),s*59,'#0ba7fd77');p.restore();
 nodes=hubs.map(([u,v],i)=>[...project(u,v),s*(i===0?.365:.295)]);
 // Sample by distance so the light moves smoothly over the crown of each arc.
 routes=edges.map(([i,j],m)=>{
  const [x,y]=nodes[i],[X,Y]=nodes[j],lift=(flat?.1:.24)*Math.hypot(X-x,Y-y);
  const arc=new Path2D();arc.moveTo(x,y);arc.quadraticCurveTo((x+X)/2,(y+Y)/2-2*lift,X,Y);
  const curve=[[x,y,0]];let len=0;
  for(let k=1;k<=96;k++){
   const t=k/96,u=x+(X-x)*t,v=y+(Y-y)*t-4*lift*t*(1-t),prev=curve[k-1];
   len+=Math.hypot(u-prev[0],v-prev[1]);curve.push([u,v,len]);
  }
  p.strokeStyle='#001b41a6';p.lineWidth=2.9;p.stroke(arc);
  p.strokeStyle='#71dbefc0';p.lineWidth=1.35;p.stroke(arc);
  const ribbon=clamp(len*.58,30,145),speed=clamp(s*24,48,160)*(1+.06*(m%4));
  return {i,j,curve,len,ribbon,period:1000*(len+ribbon)/speed+800+m%3*320};
 });
 nodes.forEach((node,i)=>station(node,i===0));start()
}
function draw(t){
 frame=0;if(view!=='home'||document.hidden)return;
 if(motion&&last)phase+=clamp(t-last,0,50);last=t;c.clearRect(0,0,w,h);c.lineCap='round';c.lineJoin='round';
 routes.forEach(({i,j,curve,len,ribbon,period},m)=>{
  const active=focus===i||focus===j,elapsed=(phase+period*((m*.618)%1))%period;
  const head=elapsed/(period-800-m%3*320)*(len+ribbon),tail=head-ribbon;
  if(tail>=len)return;
  const alpha=focus<0?.94:active?1:.12;
  // A tapered ribbon fades at both ends. Each slice follows the curve's tangent.
  for(let k=1;k<curve.length;k++){
   const [x,y,d]=curve[k],u=(d-tail)/ribbon;if(u<=0)continue;if(u>=1)break;
   const energy=Math.pow(u,1.65)*Math.min(1,(1-u)*6.5),[px,py]=curve[k-1];
   c.globalAlpha=alpha*energy*.24;line(c,[px,py],[x,y],'#1ddddd',energy*4.5);
   c.globalAlpha=alpha*energy;line(c,[px,py],[x,y],active?'#ffdc9d':'#bcfff9',.55+energy*(active?2.3:1.55));
  }
 });c.globalAlpha=1;
 if(focus>=0){const [x,y,r]=nodes[focus];oval(c,x,y+3*r,41*r,'#ffdc9d',.47,1.6)}
 if(motion)frame=requestAnimationFrame(draw)
}
function start(){cancelAnimationFrame(frame);last=0;draw(performance.now())}
fx.onpointermove=e=>{focus=nodes.findIndex(([x,y,r])=>Math.abs(e.offsetX-x)<34*r&&e.offsetY>y-65*r&&e.offsetY<y+20*r);fx.style.cursor=focus<0?'default':'pointer';if(!motion)start()};fx.onpointerleave=()=>{focus=-1;if(!motion)start()};fx.onclick=()=>{if(focus>=0)navigate('mapview')};
$('#switchTilt').onclick=e=>{flat=!flat;e.currentTarget.textContent=flat?'切换立体图':'切换俯视图';e.currentTarget.setAttribute('aria-pressed',flat);build();if(motion)sky.animate([{opacity:.45,transform:'scale(.97)'},{opacity:1,transform:'none'}],{duration:420})};
new ResizeObserver(build).observe(sky);document.addEventListener('visibilitychange',start);$('#motion').addEventListener('click',start);
const go=navigate;navigate=function(v){cancelAnimationFrame(frame);document.body.classList.toggle('landing',v==='home');go(v);if(v==='home'){focus=-1;build()}};
$('#launchHome').onclick=()=>{if(location.hash||location.pathname.endsWith('/demo.html')){location.href='index.html';return}navigate('home')};$('#explore').onclick=()=>navigate('mapview');$('#playCase').onclick=()=>$('#showStory').click();
if(!document.body.hasAttribute('data-demo')&&!['#lab','#stations','#stationAtlas','#demo'].includes(location.hash))navigate('home');
})();


