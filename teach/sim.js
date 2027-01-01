/* 示意影像：全部由程式計算，不是病人影像。
   每種組織給 T1、T2、T2*、ADC、脂肪比例、顯影程度，再用訊號公式算出各序列的灰階。數值是教學用的近似值。 */
const SIM=(()=>{
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const cl=(v,a,b)=>v<a?a:v>b?b:v,ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)},H2=Math.hypot,E=Math.exp;
function field(seed,n=24){const r=rng(seed),g=[];for(let i=0;i<n*n;i++)g.push(r());return(x,y)=>{x=((x%n)+n)%n;y=((y%n)+n)%n;const i=x|0,j=y|0,fx=ss(0,1,x-i),fy=ss(0,1,y-j),i2=(i+1)%n,j2=(j+1)%n;return(g[j*n+i]*(1-fx)+g[j*n+i2]*fx)*(1-fy)+(g[j2*n+i]*(1-fx)+g[j2*n+i2]*fx)*fy}}
const N1=field(11),N2=field(29,32);
/* 組織：t1、t2、t2s（ms）、pd、adc（×10⁻³ mm²/s）、f 脂肪比例、e 顯影、c 相對血量 */
const K=(pd,t1,t2,t2s,adc,o)=>Object.assign({pd,t1,t2,t2s,adc,f:0,e:0,c:0},o);
const B={air:K(0,1000,1,1,0),bone:K(.06,1000,2,2,0),wm:K(.7,850,70,50,.75,{c:1}),gm:K(.82,1350,95,58,.85,{c:2.1}),csf:K(1,4200,1800,500,3),
 fat:K(1,1000,40,30,.1,{f:1}),mus:K(.8,1400,40,28,1.4,{e:.12,c:.5}),vein:K(.8,1500,60,9,1,{e:1.2,c:4}),flow:K(.02,1500,10,10,0,{e:0}),muc:K(.85,1500,120,60,1.5,{e:.8}),
 ten:K(.7,900,4,3,.5),cart:K(.75,1200,42,20,1.3),fluid:K(1,3500,900,300,2.6),edema:K(.86,1600,170,90,1.6,{c:.9}),mar:K(.8,1000,50,16,.45,{f:.55,e:.12}),par:K(.8,1000,70,40,1,{f:.35,e:.35})};
const mix=(t,o)=>Object.assign({},t,o);
/* 訊號公式 */
function sig(t,o){const f=t.f,t1=o.gd&&t.e?1/(1/t.t1+t.e*.0035):t.t1,seq=o.seq,fs=o.fs?.09:1;let w,l;
 const ft1=370,ft2=130;
 if(seq==="adc")return(1-f)*t.adc;if(seq==="cbv")return t.c;
 if(seq==="t1"||seq==="ip"||seq==="op"){const TR=o.TR||600,TE=o.TE||10;w=(1-E(-TR/t1))*E(-TE/t.t2);l=(1-E(-TR/ft1))*E(-TE/ft2);if(seq==="op")return Math.abs((1-f)*w-f*l)*t.pd;return t.pd*((1-f)*w+f*l*fs)}
 if(seq==="t2"||seq==="pd"){const TR=seq==="pd"?3000:4000,TE=o.TE||(seq==="pd"?30:90);w=(1-E(-TR/t1))*E(-TE/t.t2);l=(1-E(-TR/ft1))*E(-TE/ft2);return t.pd*((1-f)*w+f*l*fs)}
 if(seq==="flair"){const TI=2445,TR=9000,TE=110;w=Math.abs(1-2*E(-TI/t1)+E(-TR/t1))*E(-TE/t.t2);l=E(-TE/ft2)*.9;return t.pd*((1-f)*w+f*l*fs)}
 if(seq==="stir"){const TI=o.TI||252,TE=50;w=Math.abs(1-2*E(-TI/t1)+E(-4000/t1))*E(-TE/t.t2);l=Math.abs(1-2*E(-TI/ft1))*E(-TE/ft2);return t.pd*((1-f)*w+f*l)}
 if(seq==="dwi"){const b=(o.b??1000)/1000,TE=o.TE||75;return t.pd*(1-f)*E(-TE/t.t2)*E(-b*t.adc)}
 if(seq==="swi")return t.pd*((1-f)+f*.35)*E(-22/t.t2s);return 0}
/* 視窗：[下限, 倍率] */
const WIN={brain:{t1:[.1,720],t2:[.05,420],flair:[.02,700],dwi:[.02,620],adc:[0,78],cbv:[0,46],swi:[0,270]},
 body:{t1:[.02,315],ip:[.02,315],op:[.01,420],t2:[.01,400],pd:[.01,330],stir:[.01,560],dwi:[.01,900],adc:[0,95],swi:[0,300]}};
function paint(cv,o,at,reg,post){const W=o.W||300,H=o.H||260,g=cv.getContext("2d");cv.width=W;cv.height=H;const im=g.createImageData(W,H),A=new Float32Array(W*H),C=new Map(),Z=o.zoom,w=(o.win||WIN[reg][o.seq]).slice(),R=rng((o.seed||5)*97+1);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const t=Z?at(Z[0]+x/Z[2],Z[1]+y/Z[2]):at(x,y);let s=C.get(t);if(s===undefined){s=sig(t,o);C.set(t,s)}A[y*W+x]=(s-w[0])*w[1]}
 if(reg==="body"&&o.fs&&!o.win){const m=o.seq==="t2"?1.8:o.seq==="pd"?1.25+Math.max(0,(o.TE||30)-30)/60:o.seq==="t1"?1.3:1;for(let i=0;i<A.length;i++)A[i]*=m}
 if(o.seq!=="adc"&&o.seq!=="cbv")for(let y=0;y<H;y++)for(let x=0;x<W;x++)A[y*W+x]*=1+(TX(x*.13,y*.13)+TX(x*.37+5,y*.37)-1)*.13;
 if(post)post(A,W,H);const nz=o.noise??(o.seq==="adc"||o.seq==="cbv"?15:o.seq==="dwi"?12:9);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x,l=x?i-1:i,r=x<W-1?i+1:i,u=y?i-W:i,d=y<H-1?i+W:i;let v=Math.min(290,A[i])*.44+(Math.min(290,A[l])+Math.min(290,A[r])+Math.min(290,A[u])+Math.min(290,A[d]))*.14;v=cl(v+(R()+R()-1)*nz,0,255);const p=i*4;im.data[p]=im.data[p+1]=im.data[p+2]=v;im.data[p+3]=255}
 g.putImageData(im,0,0);return g}
/* 肌肉：帶脂肪細紋 */
const TX=field(41,32),musf=(x,y,c=.3,s=.95)=>Math.abs(Math.sin((x*c+y*s)*.17+4.5*N1(x*.022,y*.022)))<.07&&N2(x*.06,y*.06)>.42?B.fat:B.mus;
/* ---------- 腦：軸狀切面，前方朝上，影像左側是病人右側 ---------- */
const STAGE={hyper:K(.9,1450,170,45,.6,{rim:K(.9,1450,60,6,.8)}),acute:K(.85,1400,26,7,.6),early:K(.9,330,28,9,.6),late:K(.95,330,230,40,1.4,{rim:K(.8,1300,20,5,.9)}),chronic:K(.9,1900,18,4,1.5)};
const INF=K(.86,1450,135,70,.42,{c:.3});
function brain(cv,o){
 o=Object.assign({seq:"t2",les:"none",cx:195,cy:98,r:20},o);if(o.seq==="t1c")o=Object.assign({},o,{seq:"t1",gd:1});if(o.seq==="dwi"||o.seq==="adc")o.fs=1;
 const inf=mix(INF,{adc:o.ladc??INF.adc,t2:o.lt2??INF.t2}),L=o.les,ed=B.edema,
 R={abscess:{w:.16,core:K(.95,1900,210,120,.55),wall:K(.8,1100,55,25,.9,{e:1,c:.9})},
  gbm:{w:.36,core:K(.97,2900,500,250,2.5),wall:K(.85,1500,120,45,.85,{e:1,c:5}),irr:1},
  tbc:{w:.24,core:K(.8,1300,48,35,1,{e:0}),wall:K(.8,1250,60,35,.95,{e:1,c:2.2})},
  met:{w:.5,core:K(.97,2700,400,200,2.3),wall:K(.85,1500,110,45,.9,{e:1,c:4})},
  lym:{w:1.1,core:B.wm,wall:K(.8,1350,85,55,.52,{e:1,c:1.1})}}[L];
 const bl=STAGE[o.stage],ms=[[128,92,8,4,-.5],[176,90,9,4,.5],[120,118,8,3.6,.1],[184,124,7,3.6,-.1],[112,76,5,4,0],[196,170,5,5,0]],msT=K(.88,1700,190,70,1.3),msE=mix(msT,{e:.9}),msR=K(.86,1600,170,12,1.2),msV=mix(msT,{t2s:10}),menT=K(.82,1200,95,55,.8,{e:1.1,c:6}),dmi=K(.86,1450,140,70,.5),sah=K(.96,1700,500,300,2.8);
 const mb=[[104,70],[118,188],[200,64],[214,110],[90,120],[188,200],[140,54],[222,148],[98,160]],hb=mix(B.wm,{t2s:4}),pons=L==="sub";
 return paint(cv,o,(x,y)=>{const u=(x-150)/104,v=(y-130)/122,t=Math.atan2(v,u),d=H2(u,v)*(1+.02*Math.cos(2*t));
  if(d>1.045)return B.air;if(d>.965)return B.fat;if(d>.905)return B.bone;
  if(L==="mening"){const q=H2((x-o.cx)/o.r,(y-o.cy)/(o.r*1.05));if(q<1)return menT;if(q<1.1)return B.csf}
  const n=N1(x*.05,y*.05),n2=N2(x*.11,y*.11),sul=Math.abs(Math.sin(t*13+5*n+2*Math.sin(t*3))),dep=.9-d;
  /* 半球間裂與側裂 */
  const ih=Math.abs(x-150-1.2*Math.sin(y*.08))<1.5&&(y<78||y>182),sy=y-(128-.16*Math.abs(Math.abs(x-150)-66)),syl=Math.abs(x-150)>46&&Math.abs(x-150)<92&&Math.abs(sy)<2.3+.03*(Math.abs(x-150)-46);
  let T;const sc=(L==="sub"&&x>150?sah:B.csf);
  if(dep<.018||ih||syl||(sul<.07+.05*(n2-.3)&&dep<.15+.07*n))T=sc;
  else if(dep<.062+.012*n2||(sul<.24&&dep<.19+.07*n)||(Math.abs(x-150)<5.5&&(y<78||y>182))||(Math.abs(x-150)>42&&Math.abs(x-150)<92&&Math.abs(sy)<7.5))T=B.gm;
  else T=B.wm;
  const X=Math.abs(x-150);
  /* 腦室、基底核、視丘 */
  const vs=o.vent||1,fh=H2((X-(13+.28*(118-y)))/(6.5*vs),(y-102)/(17*vs)),th=H2((X-14)/12,(y-140)/15),cd=H2((X-23)/6,(y-104)/13),pu=H2((X-38+.12*(y-120))/8,(y-123)/20),tr=H2((X-27-.3*(y-170))/(6*vs),(y-172)/(14*vs)),v3=X<1.8*vs&&y>124&&y<154;
  if(fh<1||tr<1||v3)T=B.csf;else if(th<1||cd<1||pu<1)T=B.gm;
  if(L==="infarct"&&x>150&&T!==B.csf){const a=Math.atan2(y-128,x-172);if(x>184&&Math.abs(a)<1.02+.16*(n-.5)&&d<.9)T=inf;else if(pu<1&&y>112)T=inf}
  if(L==="lacune"&&H2(x-182,y-120)<(o.r2||5)&&T!==B.csf)T=inf;
  if(L==="hse"&&x>150&&T!==B.csf){if(T===B.gm&&x>188&&y>108&&y<178&&pu>=1)T=dmi}
  if(L==="cjd"&&T===B.gm&&(pu<1||cd<1||(x<120&&y<120&&dep<.19)))T=mix2;
  if(L==="ms"){for(let i=0;i<ms.length;i++){const[a,b,p,q,g]=ms[i],c=Math.cos(g),s=Math.sin(g),X1=(x-a)*c+(y-b)*s,Y1=-(x-a)*s+(y-b)*c,e=H2(X1/p,Y1/q);if(e<1&&T!==B.csf){T=msT;if(i===1&&e>.68)T=msE;if(i===2&&e>.66)T=msR;if(i!==1&&Math.abs(Y1)<1)T=msV}}}
  if(L==="caa"){for(const[a,b]of mb)if(H2(x-a,y-b)<2.6)T=hb}
  if(L==="bleed"){const e=H2((x-o.cx)/o.r,(y-o.cy)/(o.r*.85))*(1+.06*Math.sin(3*t*2));if(e<1)T=bl.rim&&e>.84?bl.rim:bl;else if(e<1.35&&o.stage!=="chronic"&&T!==B.csf)T=ed}
  if(R){const a=Math.atan2(y-o.cy,x-o.cx),e=H2(x-o.cx,y-o.cy)/o.r/(R.irr?1+.1*Math.sin(3*a+1)+.07*Math.sin(5*a):1);if(e<1)T=e>1-R.w*(R.irr?1+.35*Math.sin(4*a+2):1)?R.wall:R.core;else if(T!==B.csf&&T!==B.gm&&e<1.75+.5*(N2(x*.07,y*.07)-.5))T=ed}
  if(L==="idh"){const e=H2((x-o.cx)/o.r,(y-o.cy)/(o.r*.85));if(e<1&&T!==B.csf)T=e>.84?K1:K2}
  return T},"brain",o.seq==="swi"?(A,W)=>{/* 正常靜脈 */for(const[a,b,c,e]of[[136,96,122,80],[164,96,178,80],[128,172,110,186],[172,172,190,186]])for(let q=0;q<1;q+=.02){const i=Math.round(b+(e-b)*q)*W+Math.round(a+(c-a)*q);A[i]*=.25}}:null)}
const mix2=K(.84,1380,112,60,.42,{c:1.8}),K1=K(.86,1500,170,90,1.3,{c:1}),K2=K(.95,2500,260,150,1.9,{c:.9});
/* ---------- 脊椎：矢狀切面，前方在左 ---------- */
function spine(cv,o){
 o=Object.assign({seq:"t1",les:"none",fat:.55},o);const fsq=o.seq;if(fsq==="t1c")o=Object.assign({},o,{seq:"t1",gd:1,fs:1});
 const mar=mix(B.mar,{f:o.fat}),disc=K(.85,1500,75,30,1.3),nuc=K(.9,1600,115,40,1.7),deg=K(.7,1200,26,15,.9),ann=B.ten,inf=K(.88,1700,150,80,1.25,{e:.9}),infd=K(.95,2200,300,150,1.1,{e:.3}),mo1=K(.85,1500,125,70,1.2,{f:.12,e:.5}),mo2=mix(B.mar,{f:.85}),mo3=K(.35,1000,12,6,.4),met=K(.85,1350,85,60,.95,{e:.8}),fx=K(.85,1600,150,80,1.7,{f:.12,e:.5}),hem=K(.92,1500,170,70,1.5,{f:.5,e:.7}),abs=K(.96,2000,260,150,.7,{e:0}),wall=K(.85,1400,110,60,1.2,{e:1}),les=o.lf!=null?mix(met,{f:o.lf}):met,cord=mix(B.wm,{t1:900}),col=mix(mar,{});
 return paint(cv,o,(x,y)=>{const bx=118+10*Math.cos((y-130)/95),hh=52,k=Math.floor((y+6)/hh),yy=(y+6)-k*hh,L=o.les;let wed=0;if(L==="ofx"&&k===2)wed=cl((bx+38-x)/76,0,1)*11;
  if(x<20)return B.air;
  const ant=bx-38,pos=bx+38+2.5*Math.cos((yy-26)/hh*6.28);
  if(x<ant-7){if(L==="tb"&&k>=1&&k<=3&&x>ant-24+6*Math.abs(y-130)/60)return x<ant-20||x>ant-10?wall:abs;return x<ant-30?(x<58?musf(x,y,1,.1):B.fat):B.fat}
  if(x<ant-1)return(L==="disc"&&Math.abs(y-149)<26)?inf:L==="tb"&&k>=1&&k<=3?wall:B.ten;
  if(x<=pos){const dsc=yy<11,end=yy<13||yy>hh-1.5;
   if(dsc){const c=k===3;if(c&&L==="disc")return infd;if(c&&(L==="m1"||L==="m2"||L==="m3"))return deg;if(c&&L==="tb")return disc;const q=(x-ant)/(pos-ant);return q<.14||q>.87?ann:Math.abs(yy-5.5)<1&&q>.3&&q<.7?disc:nuc}
   if(L==="ofx"&&k===2&&yy<13+wed)return wed>3&&yy<11+wed*.3?disc:B.bone;
   if(end&&!((L==="disc")&&(Math.abs(y-149)<12)))return B.bone;
   const near=Math.abs(y-149.5);
   if(L==="disc"&&near<40+6*N1(y*.1,x*.1))return inf;if(L==="tb"&&(k===2&&yy>24||k===3))return inf;
   if(L==="m1"&&near<17)return mo1;if(L==="m2"&&near<17)return mo2;if(L==="m3"&&near<14)return mo3;
   if(L==="ofx"&&k===2)return yy<13+wed+4?B.bone:yy<13+wed+17?fx:mar;
   if(L==="met"){if(k===2&&x>ant+12)return les;if(k===1&&H2(x-bx+10,yy-32)<11)return les;if(k===3&&H2(x-bx-14,yy-34)<8)return les;}
   if(L==="focal"&&k===2){const e=H2(x-bx+2,yy-32)/14;if(e<1){if(o.halo&&e>.78)return fx;if(o.bull&&e<.42)return mo2;return les}}
   if(L==="hem"&&k===2&&H2(x-bx,yy-32)<17)return(x%6)<1.6?B.bone:hem;
   return mar}
  const cn=pos+5;if(x<cn)return L==="disc"&&Math.abs(y-149)<30?(x>cn-2?wall:abs):B.ten;
  if(x<cn+26){const s=Math.sin(x*1.9+.25*Math.sin(y*.05)*6);return y<92&&x>cn+7&&x<cn+18?cord:y>=92&&x>cn+12&&s>.35?cord:B.csf}
  if(x<cn+29)return B.ten;const sp=(y+30)%hh;if(sp>12&&sp<34&&x<cn+76&&x>cn+34)return sp<15||sp>31||x>cn+73?B.bone:mar;return x>cn+86&&x<cn+92?B.ten:x>282?B.air:B.fat},"body")}
/* ---------- 頸部：下頜枝高度軸狀切面 ---------- */
const NL={parotid:[213,150],mast:[199,92],carotid:[186,142],pms:[163,100],pps:[179,118]};
const PL={pa:K(.92,1700,230,90,1.8,{e:.8}),warthin:K(.82,1250,70,35,.8,{e:.7}),malig:K(.84,1450,80,45,1,{e:.9}),sch:K(.9,1550,170,70,1.5,{e:.9}),abs:K(.95,2000,220,120,.6,{e:0})};
function neck(cv,o){
 o=Object.assign({seq:"t1",les:"none",r:17,kindL:"malig"},o);if(o.seq==="t1c")o=Object.assign({},o,{seq:"t1",gd:1});
 const lt=PL[o.kindL]||PL.malig,den=K(.86,1550,o.den==="old"?45:120,40,1.3,{f:o.den==="old"?.7:0,e:o.den==="old"?.1:.6}),cap=B.ten,cystT=K(.95,600,300,100,1.4),pos=NL[o.les]||[o.cx,o.cy],[mx,my]=pos,r=o.r,nerve=K(.85,1300,70,30,1.1,{e:1});
 const base=(x,y)=>{const X=Math.abs(x-150),u=(x-150)/136,v=(y-128)/124,d=H2(u,v);if(d>1)return B.air;if(d>.985)return B.mus;
  if(X<17&&Math.abs(y-98)<9&&!(X>11&&Math.abs(y-98)>6))return B.air;if(H2(X/27,(y-99)/18)<1)return B.muc;
  /* 鼻腔／上頜 */
  if(y<74&&X<46){if(X<2)return B.bone;if(y>70)return B.bone;if(X<30&&y>26)return X%15<4||y%17<4?B.muc:B.air;return y<30?B.fat:X<33?B.bone:y>34&&X<44?B.air:B.bone}
  if(H2((X-27)/9,(y-126)/10)<1||H2(X/24,(y-123)/7)<1)return B.mus; /* 椎前肌 */
  if(H2(X/21,(y-145)/14)<1)return H2(X/18.5,(y-145)/11.5)<1?B.mar:B.bone;
  if(H2(X/14,(y-168)/10)<1)return H2(X/7,(y-168)/5.5)<1?B.wm:B.csf;
  /* 下頜枝、咬肌、翼內肌、顳肌 */
  const rx=(X-64-.06*(y-95))/5.5,ry=(y-94)/29,rr=H2(rx,ry);if(rr<1)return rr<.72?B.mar:B.bone;
  if(H2((X-80)/10,(y-84)/27)<1)return B.mus;if(H2((X-47-.1*(y-90))/8.5,(y-88)/21)<1)return B.mus;
  /* 腮腺 */
  const p=H2((X-77)/23,(y-138)/22),pd=H2((X-62)/12,(y-134)/12);if(p<1||pd<1){if(H2(X-66,y-136)<3.2)return B.flow;return B.par}
  if(H2(X-37,y-140)<4.2)return B.flow;if(H2((X-47)/5.5,(y-145)/5)<1)return B.flow;if(H2(X-50,y-131)<2.6)return B.bone;
  if(H2((X-88)/8,(y-170)/20)<1)return B.mus;if(y>152&&X<82&&d<.9)return X<2||N1(X*.09,y*.16)<.2?B.fat:B.mus;
  return B.fat};
 return paint(cv,o,(x,y)=>{let d=1e3,a=0;if(o.les!=="none"&&o.les!=="pns"){const dx=x-mx,dy=y-my;a=Math.atan2(dy,dx);d=H2(dx,dy);const irr=o.irr?1+.12*Math.sin(3*a)+.1*Math.sin(5*a+1)+.06*Math.sin(9*a):1;
   if(d<r*irr){if(o.cap&&d>r*irr-1.8)return cap;if(o.cysts&&(H2(dx+5,dy-3)<4.5||H2(dx-6,dy+5)<3.5))return cystT;if(o.target&&d<r*.45)return mix3;return lt}
   if(d<r*4){const q=Math.sqrt(Math.max(0,d*d-r*r*.92));x=mx+dx/d*q;y=my+dy/d*q}}
  const T=base(x,y),R=x>150,X=Math.abs(x-150);
  if(o.pns&&R){if(H2((X-47)/4.5,(y-62)/3.2)<1||(Math.abs(X-52+.1*(y-62))<2.2&&y>60&&y<116))return nerve}
  else if(H2(X-52,y-112)<1.3)return B.ten;
  if(o.den&&R&&T===B.mus&&X>36&&X<92&&y<118)return den;
  return T},"body",o.fsbad?(A,W,H)=>{for(let y=0;y<H;y++)for(let x=0;x<W;x++){const q=H2((x-236)/62,(y-62)/56);if(q<1&&A[y*W+x]>-3){const t=base(x,y);if(t===B.fat)A[y*W+x]+=190*(1-ss(.5,1,q))}}}:null)}
const mix3=K(.8,1300,45,20,1,{e:1.1});
/* ---------- 顳骨：冠狀切面示意，膽脂瘤與 DWI ---------- */
function tbone(cv,o){
 o=Object.assign({seq:"dwi",r:7,epi:false,les:"chol"},o);const ch=K(.9,1700,130,60,.72),gr=K(.88,1600,140,70,1.7,{e:1}),fl=B.csf,wax=K(.8,500,110,60,.9);o.fs=1;
 return paint(cv,Object.assign({win:{dwi:[.02,660],t2:[.05,420],adc:[0,78],t1:[.05,480]}[o.seq]},o),(x,y)=>{const X=Math.abs(x-150),d=H2(X/132,(y-120)/122);if(d>1)return B.air;if(d>.95)return B.fat;
  const fl0=108+12*Math.cos(X*.05)-.08*X;if(y<fl0){if(d>.9)return B.bone;const s=Math.abs(Math.sin(x*.13+3*N1(x*.05,y*.05)+y*.05));return d>.87||s<.06?B.csf:s<.25||d>.82?B.gm:B.wm}
  if(y<fl0+4)return B.csf;if(X<26&&y<196)return H2(X/19,(y-150)/34)<1?B.wm:B.csf;
  if(x>150&&o.les!=="none"&&H2(x-218,y-141)<o.r)return o.les==="gran"?gr:o.les==="wax"?wax:ch;
  if(H2((X-52)/7,(y-136)/6)<1||Math.abs(H2(X-60,y-130)-7)<1)return fl;if(H2((X-68)/13,(y-142)/9)<1)return B.air;
  if(y<176)return N2(x*.3,y*.3)>.62?B.air:B.bone;return X>100?B.fat:B.mus},"brain",o.seq==="dwi"&&o.epi?(A,W,H)=>{const C=A.slice();for(let y=2;y<H-6;y++)for(let x=3;x<W-3;x++){const X=Math.abs(x-150),f=E(-Math.pow((y-116+.08*X-10*Math.cos(X*.05))/9,2))*ss(22,50,X)*(1-ss(104,126,X));let s=0;for(let k=-3;k<=3;k++)for(let m=-2;m<=2;m+=2)s+=C[cl(y+k+Math.round(5*f),0,H-1)*W+x+m];A[y*W+x]=s/21+f*150*(.55+.45*Math.sin(x*.11))}}:null)}
/* ---------- 肩：冠狀斜切面。肌腱訊號依走向與主磁場（直向）的夾角計算 ---------- */
function shoulder(cv,o){
 o=Object.assign({seq:"pd",fs:1,TE:30,rot:0,les:"none"},o);const TN=new Map(),S=o.les,cx=168,cy=150,R0=62,tT=K(.9,1500,48,30,1.3),eT=B.fluid;
 const ten=a=>{const q=Math.round(a);let t=TN.get(q);if(!t){const th=(q+o.rot)*Math.PI/180,c=Math.sin(th),k=Math.pow(3*c*c-1,2)/4,r2=1/24+Math.min(1,k*1.6)*(1/3.2-1/24);t=K(.78,900,1/r2,3,.5);TN.set(q,t)}return t};
 return paint(cv,o,(x,y)=>{const dx=x-cx,dy=y-cy,r=H2(dx,dy),a=Math.atan2(-dy,dx)*57.296;/* a：90=正上方、0=外側 */
  if(x>262-.0009*(y-150)*(y-150))return B.air;
  if(r<R0-4){return B.mar}if(r<R0-2.2)return B.bone;
  if(r<R0+2&&a>62&&a<205)return B.cart;if(r<R0+3.4&&a>60&&a<170)return S==="art"||S==="full"?B.fluid:B.cart;
  if(y>cy+28&&x>cx-34&&x<cx+46)return x<cx-31||x>cx+43?B.bone:B.mar;
  const tin=r>=R0+(a>60?3.4:-2.2),ro=R0+17-.02*Math.abs(a-60);
  if(a>18&&a<132&&tin&&r<ro){const m=(r-R0-3)/14;if(S==="full"&&a>34&&a<62)return B.fluid;if(S==="art"&&a>40&&a<60&&m<.5)return B.fluid;if(S==="tend"&&a>38&&a<72)return tT;return ten(a)}
  if(a>=132&&a<175&&r>R0+3&&r<R0+26&&x<cx-38)return B.mus;
  if(a>=112&&r<R0+30&&y<cy-40&&x<cx-20)return B.mus;
  if(a>10&&a<128&&r>=ro&&r<ro+2.2)return S==="full"?B.fluid:B.fat;
  if(a>52&&a<118&&r>ro+8&&r<ro+23)return r<ro+10||r>ro+21||a<54?B.bone:B.mar;
  if(x<cx-R0-3&&x>cx-R0-44&&y>cy-34&&y<cy+46)return x>cx-R0-5||y<cy-31||y>cy+43?B.bone:B.mar;if(x<cx-R0-2&&y>cy-34)return musf(x,y,.3,.95);
  if(a<52&&a>-60&&r>ro+2&&r<ro+24)return B.mus;return y<cy-40?B.fat:musf(x,y,.9,.3)},"body")}
/* ---------- 膝：矢狀切面，前方在左 ---------- */
function knee(cv,o){
 o=Object.assign({seq:"pd",fs:1,les:"none",TE:30},o);const S=o.les,tr=K(.95,2400,400,90,2),mu=K(.75,1000,26,10,.8),bm=K(.86,1600,150,70,1.6,{f:.15}),nod=K(.8,1100,22,6,1,{e:.8}),hof=K(.86,1600,150,70,1.6,{f:.3});
 return paint(cv,o,(x,y)=>{const fx=x-154,fc=H2(fx,y-50),front=26+.0011*(y-60)*(y-60),back=284;if(x<front||x>back)return B.air;if(x<front+5||x>back-9)return B.fat;
  const ty=137+.0009*fx*fx,sh=Math.abs(fx)<44-.3*Math.min(0,y-20)*0&&y<30;
  if(fc<80||sh){if(S==="bme"&&H2(fx+14,y-104)<24)return bm;if(S==="ocd"&&H2(fx-6,y-127)<15)return H2(fx-6,y-127)>12.6?tr:mu;return fc>78&&!sh?B.bone:sh&&fc>=80&&Math.abs(fx)>42?B.bone:B.mar}
  if(fc<84.5&&y>34&&Math.abs(fx)<82){if(S==="chd"&&fx>-16&&fx<6&&fc<84.5)return tr;return B.cart}
  const tw=78-.22*Math.max(0,y-165);if(y>=ty+4.5&&Math.abs(fx)<tw)return y<ty+6.5||Math.abs(fx)>tw-2?B.bone:S==="bme"&&H2(fx-30,y-166)<22?bm:B.mar;
  if(y>=ty&&Math.abs(fx)<74)return B.cart;
  const top=50+84.5*Math.sqrt(Math.max(0,1-fx*fx/7140.25));
  if(y>=top&&y<ty&&Math.abs(fx)<67){const po=fx>26,an=fx<-30,h=(y-top)/(ty-top+.01);if(po||an){
    if(po){if(S==="horiz"&&Math.abs(h-.62+.004*(fx-46))<.06&&fx<56)return tr;if(S==="horizin"&&Math.abs(h-.5)<.055&&fx>44&&fx<58)return tr;if(S==="vert"&&Math.abs(fx-52)<1.5)return tr;if(S==="ghost")return fx<62?tr:B.ten;if(S==="bucket"&&fx<50)return tr}
    return B.ten}if(S==="bucket"&&fx>-14&&fx<12&&h>.15)return B.ten;return B.fluid}
  if(Math.abs(fx)>=67&&Math.abs(fx)<69.5&&y>86&&y<ty+2)return B.ten;
  if(fx<0){const px=front+15;if(H2((x-px-11)/12,(y-36)/25)<1)return H2((x-px-11)/10,(y-36)/23)<1?B.mar:B.bone;if(y>=58&&y<206&&Math.abs(x-px-5-.1*(y-58))<4.2)return B.ten;if(y<14&&Math.abs(x-px-10)<5)return B.ten;
   if(x>px+20&&x<px+29&&y>14&&y<66)return S==="eff"?B.fluid:x<px+24?B.cart:B.fluid;if(S==="tgct"&&H2((x-px-34)/14,(y-112)/12)<1)return nod;if(S==="hoffa"&&x>px+9&&y>62&&y<92)return hof;return B.fat}
  if(S==="baker"&&H2((x-252)/17,(y-122)/38)<1)return B.fluid;return x>244?musf(x,y,1,.12):B.fat},"body")}
/* ---------- 金屬假影：人工髖關節冠狀切面 ---------- */
function hip(cv,o){
 o=Object.assign({seq:"t1",bw:1,fsm:"none",ms:false,les:"none"},o);if(o.fsm==="stir")o.seq="stir";if(o.fsm==="spec"){o.seq="t2";o.fs=1}
 const s=(o.ms?.4:1)*(1.55-1.05*o.bw),ly=B.fluid,cap=(x,y,a,b,c,d,r1,r2)=>{const ux=c-a,uy=d-b,t=cl(((x-a)*ux+(y-b)*uy)/(ux*ux+uy*uy),0,1);return H2(x-a-ux*t,y-b-uy*t)-(r1+(r2-r1)*t)};
 const mD=(x,y)=>Math.min(H2(x-132,y-92)-22,cap(x,y,136,94,176,126,7,8),cap(x,y,176,122,182,206,10,5));
 return paint(cv,o,(x,y)=>{if(mD(x,y)<0)return B.flow;const sk=278-.0016*(y-150)*(y-150);if(x>sk)return B.air;if(x>sk-22)return B.fat;
  const fw=24-.06*Math.max(0,y-130),fxc=180+.03*(y-120),fe=(y>112&&Math.abs(x-fxc)<fw)||H2((x-194)/17,(y-112)/17)<1;
  if(fe){const e=y>128&&Math.abs(x-fxc)>fw-(y>165?5:2.5);if(o.les==="lys"&&H2((x-198)/8,(y-146)/22)<1)return ly;return e?B.bone:B.mar}
  const r=H2(x-132,y-92);if(r<25)return B.flow;if(r<50&&(y<100||x<118)&&y<130)return r>48?B.bone:B.mar;if(x<108+.0*(y)&&y<150&&y>20)return x>105||y<23?B.bone:B.mar;
  if(o.les==="syn"&&mD(x,y)<17&&y>104&&x<172)return ly;if(H2((x-120)/30,(y-172)/14)<1)return H2((x-120)/27,(y-172)/11)<1?B.mar:B.bone;return x<14?B.air:musf(x,y,x>200?.95:.6,x>200?.2:.6)},"body",(A,W,H)=>{const C=A.slice();for(let y=0;y<H;y++)for(let x=0;x<W;x++){const d=mD(x,y),an=.62+.38*Math.cos(2*Math.atan2(y-120,x-158)),v=15*s*an,i=y*W+x;
  if(d<v)A[i]=-5;else if(d<v+5*s)A[i]=C[i]+190*s*(1-(d-v)/(5*s));else{const k=Math.round(7*s*E(-(d-v)/14));A[i]=C[y*W+cl(x+k,0,W-1)];
   if(o.fsm==="spec"){const q=E(-Math.pow((d-v)/(40*Math.max(.35,s)),2));A[i]+=(C[i]>-3?140:0)*q}}}})}
/* 動態顯影曲線 */
const TIC={pa:[0,22,42,60,74,84,92],warthin:[0,118,112,92,76,66,60],malig:[0,70,104,108,104,98,94]};
function tic(k){const X=m=>40+m*42,Y=v=>146-v*.95,n={pa:"Pleomorphic adenoma",warthin:"Warthin tumor",malig:"Malignant tumor"};
 return`<svg class="dg" viewBox="0 0 310 182" role="img" aria-label="時間與訊號強度曲線"><path d="M40 14V146H298" fill="none" stroke="var(--mut)"/>${Object.keys(TIC).map(j=>`<polyline points="${TIC[j].map((v,i)=>`${X(i)},${Y(v)}`).join(" ")}" fill="none" stroke="var(${j===k?"--acc":"--mut"})" stroke-width="${j===k?3:1.3}" ${j===k?"":'stroke-dasharray="4 4"'}/>`).join("")}<text x="296" y="26" text-anchor="end">${n[k]||""}</text>${[0,1,2,3,4,5,6].map(i=>`<text x="${X(i)}" y="163" text-anchor="middle">${i*.5}</text>`).join("")}<text x="298" y="179" text-anchor="end">注射後分鐘（示意）</text></svg>`}
/* 解剖標示：[英文, 目標 x, y, 標籤 y, 側（l 左欄／r 圖內右側）]。座標為 300×260；左側另加 95 的標籤欄 */
const ANA={
brain:[["Interhemispheric fissure",150,38,12],["Frontal horn",132,100,38],["Caudate nucleus",125,106,62],["Putamen",111,122,86],["Sylvian fissure",82,128,110],["Thalamus",135,141,134],["Third ventricle",150,140,158],["Atrium",123,172,182],["Cortex (gray matter)",70,172,206],["White matter",112,196,230]],
spine:[["Anterior longitudinal lig.",85,62,24],["Vertebral body",118,76,50],["Endplate",112,111,76],["Intervertebral disc",118,102,102],["Prevertebral fat",70,150,140],["Psoas muscle",38,190,190],["Spinal cord",181,56,18,"r"],["CSF",191,74,62,"r"],["Spinous process",222,97,128,"r"],["Cauda equina",186,178,178,"r"]],
neck:[["Maxillary sinus",111,50,14],["Masseter",70,80,35],["Mandibular ramus",86,96,56],["Medial pterygoid",102,84,77],["Parapharyngeal fat",118,112,98],["Styloid process",100,131,119],["Retromandibular vein",84,136,140],["Parotid gland",72,143,161],["Internal jugular vein",103,145,182],["Internal carotid artery",113,140,203],["Sternocleidomastoid",62,172,224],["Pharyngeal mucosa",164,113,24,"r"],["Prevertebral muscle",177,127,200,"r"],["Spinal cord",152,169,228,"r"]],
tbone:[["Temporal lobe",100,60,30],["Tegmen tympani",86,95,66],["Semicircular canal",91,124,96],["Vestibule / cochlea",98,137,126],["Middle ear",80,143,156],["Mastoid / petrous bone",58,160,186],["Brainstem",146,150,216]],
shoulder:[["Acromion",165,58,20],["Subacromial bursa / fat",214,86,46],["Supraspinatus tendon",186,80,72],["Supraspinatus muscle",100,104,98],["Articular cartilage",117,116,124],["Glenoid",86,152,150],["Humeral head",160,152,176],["Humeral shaft",172,232,216],["Deltoid",252,110,30,"r"]],
knee:[["Patella",53,36,20],["Hoffa fat pad",82,120,52],["Patellar tendon",55,110,84],["Articular cartilage",140,132,112],["Anterior horn of meniscus",105,126,140],["Tibia",140,190,196],["Femoral condyle",170,66,24,"r"],["Posterior horn of meniscus",205,126,152,"r"],["Gastrocnemius",262,196,210,"r"]],
hip:[["Acetabulum",100,66,24],["Prosthetic head",128,92,56],["Prosthetic neck",156,110,88],["Ischium",112,172,150],["Medial thigh muscles",110,216,206],["Gluteal muscles",236,60,20,"r"],["Greater trochanter",198,114,84,"r"],["Femoral stem",181,178,158,"r"],["Femoral cortex",203,196,190,"r"],["Subcutaneous fat",268,206,232,"r"]]};
const label=(fn,z)=>{const L=ANA[fn];if(!L)return"";return`<svg viewBox="-95 0 395 260" aria-label="解剖標示：${L.map(a=>a[0]).join(", ")}">${L.map(([t,x,y,ly,sd])=>{const r=sd==="r",w=t.length*5.9+8,bx=r?299-w:-94;return`<line x1="${r?bx:bx+w}" y1="${ly}" x2="${x}" y2="${y}"/><circle cx="${x}" cy="${y}" r="2.2"/><rect x="${bx}" y="${ly-8.5}" width="${w}" height="17" rx="3"/><text x="${bx+4}" y="${ly+4}" textLength="${w-8}" lengthAdjust="spacingAndGlyphs">${t}</text>`}).join("")}</svg>`};
/* opposed-phase 訊號下降百分比 */
const drop=f=>{const t=mix(K(.85,1350,85,60,.95),{f}),a=sig(t,{seq:'ip'}),b=sig(t,{seq:'op'});return Math.round((1-b/a)*100)};
return{drop,label,ANA,brain,spine,neck,tbone,shoulder,knee,hip,tic,K,B,PL}})();
