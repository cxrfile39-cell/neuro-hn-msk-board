/* 共用：引用、目錄、程度切換、題目。內容在 neuro.js／hn.js／msk.js 的 PAGE。引用寫 [[PMID PMID]]，編者整理寫 [[x]]。 */
(()=>{
const $=s=>document.querySelector(s),E=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const LS={get(k,d){try{return localStorage.getItem(k)??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const order=[];const num=k=>{let i=order.indexOf(k);if(i<0){order.push(k);i=order.length-1}return i+1};
const cite=h=>String(h).replace(/\s*\[\[([^\]]+)\]\]/g,(m,s)=>{const a=s.trim().split(/\s+/);return"<sup>"+a.filter(k=>k!=="x").map(k=>{if(!REFS[k]){console.error("missing ref",k)}return`<button type="button" class="rf" data-r="${k}" aria-label="文獻 ${num(k)}">${num(k)}</button>`}).join(",")+"</sup>"+(a.includes("x")?'<sup class="x" title="編者整理，無直接文獻">編</sup>':"")});
/* 補英文：只動標籤外的文字；seen 為同一段已出現過的名詞；括號內不補 */
const TK=Object.keys(TERMS).sort((a,b)=>b.length-a.length),TX=new RegExp("("+TK.join("|")+")(（?)|\\b("+Object.keys(ABBR).join("|")+")\\b(（?)","g");
const an=(h,seen=new Set(),ab)=>{let dep=0;return String(h).split(/(<[^>]+>|\s*\[\[[^\]]*\]\])/).map((t,i)=>{if(i%2)return t;const at=[];for(const c of t){if(c==="（")dep++;at.push(dep);if(c==="）")dep=Math.max(0,dep-1)}
 return t.replace(TX,(m,zh,p1,k,p2,o)=>{const key=zh||k,p=p1||p2,next=t[o+m.length]||"";
  if(k){if(!ab)return m;if(at[o]){if(t[o-1]==="，"&&next==="）")ab.add(k);return m}if(p&&/[A-Za-z]/.test(next))return m;if(ab.has(k))return m;ab.add(k);return k+"（"+ABBR[k]+(p?"；":"）")}
  const en=TERMS[zh];if(at[o]||!en)return m;if(p&&/[A-Za-z]/.test(next)){seen.add(en);return m}if(seen.has(en))return m;seen.add(en);return zh+"（"+en+(p?"；":"）")})}).join("")};
/* 縮寫的已出現紀錄：基本內文不能靠進階段落（可能被隱藏）裡補過的 */
const AB=()=>{const b=new Set(),x=new Set();return{base:{has:k=>b.has(k),add:k=>b.add(k)},deep:{has:k=>b.has(k)||x.has(k),add:k=>x.add(k)}}};let ab=AB();
const LV={f:"Fellow 進階",v:"年輕 VS 臨床決策"};
const block=b=>{ if(typeof b==="string")return cite(/class="(mp|rep)"/.test(b)?b:an(b,undefined,ab.base));
 if(b.f||b.v){const k=b.f?"f":"v";return`<div class="L ${k}"><em>${LV[k]}</em>${cite(an(b[k],undefined,ab.deep))}</div>`}
 if(b.th){const sn=new Set(),th=b.th.map(x=>an(x,sn,ab.base)),tr=b.tr.map(r=>r.map((c,i)=>an(c,sn,ab.base)+(b.c&&i===r.length-1&&!r.join("").includes("[[")?" [["+b.c+"]]":"")));const len=x=>x.replace(/<[^>]+>|\[\[[^\]]*\]\]/g,"").length,fit=b.th.length<4&&[b.th,...b.tr].every(r=>r.every(c=>len(c)<16)),cap=b.cap,nt=b.note;/* 手機：欄少字短維持表格，其餘每列一張卡 */b={th,tr};return`${cap?`<h3 class="tcap">${cite(an(cap))}</h3>`:""}<div class="tw"><table class="${fit?"fit":"cd"}"><thead><tr>${b.th.map(x=>`<th>${cite(x)}</th>`).join("")}</tr></thead><tbody>${b.tr.map(r=>`<tr>${r.map((c,i)=>`<td data-h="${E(b.th[i])}">${cite(c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>${nt?`<p class="tn">${cite(an(nt,undefined,ab.base))}</p>`:""}`}
 if(b.ana)return`<div class="ana">${b.ana.map(([f,o,c],i)=>`<figure><div class="av on" data-fn="${f}"><canvas data-ana='${JSON.stringify(o)}' width="300" height="260"></canvas>${SIM.label(f)}</div><figcaption>${E(an(c))}</figcaption></figure>`).join("")}</div>`;
 if(b.lab)return`<div class="lab" data-lab="${b.lab}"></div>`;
 if(b.quiz)return b.quiz.map((q,i)=>`<div class="q" data-q="${i}"><div class="h">第 ${i+1} 題　${cite(an(q.h))}</div><div class="two${q.im?.length?"":" no"}"><div>${q.im?.length?`<div class="${q.im.length>1?"im":"one"}">${q.im.map((m,j)=>`<figure style="margin:0"><canvas data-i="${i}" data-j="${j}" width="300" height="260"></canvas><figcaption class="cap">${E(an(m.c))}</figcaption></figure>`).join("")}</div>`:""}</div><div><p style="margin-top:0">${cite(an(q.s))}</p><div class="op">${q.o.map((o,j)=>`<button type="button" data-o="${j}">${E(an(o))}</button>`).join("")}</div><div class="ex" hidden>${cite(an(q.x,undefined,ab.base))}</div></div></div></div>`).join("");
 return""};
const labRefs=JSON.stringify(Object.values(PAGE.labs).map(l=>l.refs||[]));let g="",toc="",jump="";
$("#m").insertAdjacentHTML("beforeend",PAGE.ch.map(c=>{ab=AB();if(c.g){toc+=(`<b>${c.g}</b>`);jump+=(g?"</optgroup>":"")+`<optgroup label="${c.g}">`;g=c.g}toc+=`<a href="#${c.id}">${c.t}</a>`;jump+=`<option value="${c.id}">${c.t}</option>`;return`<section class="ch" id="${c.id}"><h2>${an(c.t)}</h2>${c.b.map(block).join("")}</section>`}).join(""));
JSON.parse(labRefs).flat().forEach(num);
$("#m").insertAdjacentHTML("beforeend",`<section class="ch" id="refs"><h2>參考文獻</h2><p class="sm">「全文」與「摘要」是撰寫時實際讀到的範圍。標「編」的句子是編者整理的操作經驗或說明，沒有直接文獻。</p><ol class="refs">${order.map(k=>{const r=REFS[k];return`<li id="r-${k}"><a href="${r.u||"https://pubmed.ncbi.nlm.nih.gov/"+k+"/"}" target="_blank" rel="noopener">${E(r.t)}</a> ${E(r.s)}${r.lv?`（${r.lv}）`:""}</li>`}).join("")}</ol></section>`);
$("#toc").innerHTML=toc+'<b>其他</b><a href="#refs">參考文獻</a>';$("#jump").innerHTML=jump+'</optgroup><option value="refs">參考文獻</option>';
$("#jump").onchange=e=>{location.hash="#"+e.target.value};
/* 目前章節：用位置計算，往回捲也不會停在上一章 */
const SC=[...document.querySelectorAll("section.ch")];let spT=0,spL="";const spy=()=>{spT=0;let c=SC[0];for(const x of SC){if(x.getBoundingClientRect().top<=150)c=x;else break}if(!c||c.id===spL)return;spL=c.id;document.querySelectorAll("#toc a").forEach(a=>a.classList.toggle("on",a.getAttribute("href")==="#"+spL));$("#jump").value=spL};
addEventListener("scroll",()=>{if(!spT)spT=requestAnimationFrame(spy)},{passive:true});spy();
/* 點引用編號：在原處跳出文獻，不離開正在讀的位置 */
const pop=document.createElement("div");pop.id="cp";pop.hidden=true;pop.setAttribute("role","dialog");pop.setAttribute("aria-label","參考文獻");document.body.append(pop);let from=null;
const shut=f=>{if(pop.hidden)return;pop.hidden=true;if(f)from?.focus({preventScroll:true});from=null};
const open=(el,h)=>{from=el;pop.innerHTML=`<div>${h}</div><button type="button" class="btn">關閉</button>`;pop.hidden=false;pop.scrollTop=0;
 if(innerWidth>700){const r=el.getBoundingClientRect(),w=pop.offsetWidth,t=pop.offsetHeight;pop.style.left=Math.max(12,Math.min(r.left-20,innerWidth-w-12))+"px";pop.style.top=(r.bottom+t+14<innerHeight?r.bottom+8:Math.max(12,r.top-t-8))+"px"}else pop.style.left=pop.style.top="";
 pop.querySelector("button").focus({preventScroll:true})};
addEventListener("click",e=>{const a=e.target.closest("button.rf"),x=e.target.closest("sup.x");
 if(a){e.preventDefault();if(from===a)return shut();const s=a.closest("sup");open(a,[...s.querySelectorAll(".rf")].map(l=>{const k=l.dataset.r,r=REFS[k];return`<p><b>${l.textContent}</b> ${E(r.t)}<br><span>${E(r.s)}${r.lv?`（${r.lv}）`:""}</span><br><a href="${r.u||"https://pubmed.ncbi.nlm.nih.gov/"+k+"/"}" target="_blank" rel="noopener">${r.u?"開啟原文網站":"開啟 PubMed"} ↗</a></p>`}).join(""))}
 else if(x)open(x,"<p><b>編</b> 編者整理的操作經驗或說明，沒有直接文獻。</p>");
 else if(!pop.hidden&&(e.target.closest("#cp button")||!e.target.closest("#cp")))shut(!!e.target.closest("#cp button"))});
addEventListener("keydown",e=>{if(e.key==="Escape")shut(1)});if(innerWidth>700)addEventListener("scroll",()=>shut(),{passive:true});
/* 程度 */
const setLv=v=>{document.body.dataset.lv=v;LS.set("nm_tlv",v);document.querySelectorAll("#lv button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.v===v))};
$("#lv").innerHTML=[["r","Resident"],["f","Fellow"],["v","年輕 VS"]].map(([k,l])=>`<button type="button" data-v="${k}">${l}</button>`).join("");
$("#lv").onclick=e=>{const b=e.target.closest("button");if(b)setLv(b.dataset.v)};setLv(LS.get("nm_tlv","v"));
/* 深色 */
$("#th").onclick=()=>{const d=document.documentElement.classList.toggle("dk");LS.set("nm_theme",d?"dark":"light");$("#th").textContent=d?"淺色":"深色"};$("#th").textContent=document.documentElement.classList.contains("dk")?"淺色":"深色";
/* 影像很花計算時間：先出文字，捲到附近才畫，一次只畫一張 */
const jobs=new Map(),queue=[];let busy=0;
const pump=()=>{const f=queue.shift();if(!f){busy=0;return}busy=1;f();setTimeout(pump,0)};
const near=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){near.unobserve(e.target);queue.push(jobs.get(e.target));if(!busy){busy=1;requestAnimationFrame(()=>setTimeout(pump,0))}}}),{rootMargin:"700px 0px"});
const lazy=(el,f)=>{jobs.set(el,f);near.observe(el)};
document.querySelectorAll("canvas[data-ana]").forEach(c=>lazy(c,()=>SIM[c.parentNode.dataset.fn](c,JSON.parse(c.dataset.ana))));
/* 點圖放大並標示構造 */
const zm=document.createElement("dialog");zm.id="zm";zm.setAttribute("aria-label","放大影像與構造名稱");document.body.append(zm);
const zoom=c=>{const fn=c.dataset.fn||c.parentNode.dataset.fn||"",n=document.createElement("canvas");n.width=c.width;n.height=c.height;n.getContext("2d").drawImage(c,0,0);
 zm.innerHTML=`<div class="zs"><div class="av${fn?" on":""}"></div></div><p>${E(c.closest("figure")?.querySelector("figcaption")?.textContent||"")}</p><div class="zb"><button type="button" class="btn zz">再放大</button>${fn?'<button type="button" class="btn zt">隱藏構造名稱</button>':""}<button type="button" class="btn zc">關閉</button></div>`;const w=zm.querySelector(".av");w.append(n);if(fn)w.insertAdjacentHTML("beforeend",SIM.label(fn));if(zm.showModal)zm.showModal();else zm.setAttribute("open","")};
const zsh=()=>zm.close?zm.close():zm.removeAttribute("open");
addEventListener("click",e=>{const g=e.target.closest(".tg");if(g){const w=g.previousElementSibling,on=w.classList.toggle("on");g.setAttribute("aria-pressed",on)}});
zm.addEventListener("click",e=>{const t=e.target;if(t===zm||t.closest(".zc"))zsh();else if(t.closest(".zz")){const s=zm.querySelector(".zs"),on=s.classList.toggle("x2");t.textContent=on?"縮回":"再放大";if(on){s.scrollLeft=(s.scrollWidth-s.clientWidth)/2;s.scrollTop=(s.scrollHeight-s.clientHeight)/2}}else if(t.closest(".zt")){const on=zm.querySelector(".av").classList.toggle("on");t.textContent=on?"隱藏構造名稱":"顯示構造名稱"}});
/* iPhone 只把有自己的事件、cursor:pointer 的元素當成可點，所以直接掛在每張圖上 */
const zoomable=()=>document.querySelectorAll(".lab canvas,.q canvas,.ana canvas").forEach(c=>{c.tabIndex=0;c.setAttribute("role","button");c.setAttribute("aria-label","放大影像");c.onclick=()=>zoom(c);c.onkeydown=e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();zoom(c)}}});
/* 題目 */
const Q=PAGE.ch.flatMap(c=>c.b).find(b=>b&&b.quiz)?.quiz||[];let right=0,done=0;
document.querySelectorAll(".q").forEach(el=>{const q=Q[+el.dataset.q];el.querySelectorAll("canvas").forEach(c=>{const m=q.im[+c.dataset.j];if(!m.zoom)c.dataset.fn=m.fn||PAGE.fn;lazy(c,()=>SIM[m.fn||PAGE.fn](c,m))});
 el.querySelector(".op").onclick=e=>{const b=e.target.closest("button");if(!b||b.disabled)return;const k=+b.dataset.o;el.querySelectorAll(".op button").forEach((x,i)=>{x.disabled=true;if(i===q.a)x.classList.add("y")});if(k!==q.a)b.classList.add("n");else right++;done++;const x=el.querySelector(".ex");x.hidden=false;x.insertAdjacentHTML("afterbegin",`<b class="${k===q.a?"ok":"bad"}">${k===q.a?"答對了。":"正確答案是「"+E(q.o[q.a])+"」。"}</b> `);if(done===Q.length)$("#score").textContent=`完成 ${Q.length} 題，答對 ${right} 題。`}});
/* 互動；控制項各自獨立補英文 */
const anEach=h=>h.split(/(<[^>]+>)/).map((t,i)=>i%2?t:an(t)).join("");
const UI={sel:(k,l,o,v)=>`<label>${l}<select data-k="${k}">${o.map(([a,b])=>`<option value="${a}"${a===v?" selected":""}>${b}</option>`).join("")}</select></label>`,rng:(k,l,a,b,s,v)=>`<label><span>${l} <output data-o="${k}"></output></span><input type="range" data-k="${k}" min="${a}" max="${b}" step="${s}" value="${v}"></label>`,chk:(k,l,v)=>`<label class="ck"><input type="checkbox" data-k="${k}"${v?" checked":""}>${l}</label>`};
document.querySelectorAll("[data-lab]").forEach(el=>{const L=PAGE.labs[el.dataset.lab];el.innerHTML=`<h3>${an(L.t)}</h3><p>${an(L.d)}</p>${L.pre?`<div class="pre">${L.pre.map((p,i)=>`<button type="button" data-p="${i}">${an(p[0])}</button>`).join("")}</div>`:""}<div class="lg"><div class="vw">${anEach(L.view)}</div><div class="ct">${anEach(L.ct(UI))}</div></div><div class="out" aria-live="polite"></div>`;
 const cv=[...el.querySelectorAll("canvas")],fn=L.fn||PAGE.fn;cv.forEach((c,i)=>{c.width=300;c.height=260;if(!(L.nolab||[]).includes(i))c.dataset.fn=fn});
 if(cv.length===1){const c=cv[0],w=document.createElement("div");w.className="av on";c.replaceWith(w);w.append(c);w.insertAdjacentHTML("beforeend",SIM.label(fn));w.insertAdjacentHTML("afterend",'<button type="button" class="tg" aria-pressed="true">構造名稱（anatomy labels）</button>')}else el.querySelector(".vw").insertAdjacentHTML("beforeend",'<p class="tip">點圖放大，可看構造名稱（anatomy labels）</p>');const rd=()=>{const s={};el.querySelectorAll("[data-k]").forEach(i=>s[i.dataset.k]=i.type==="checkbox"?i.checked:i.type==="range"?+i.value:i.value);return s};let f=0;
 const go=()=>{f=0;const s=rd();const r=L.run(el,s)||{};el.querySelectorAll("figcaption").forEach(c=>c.textContent=an(c.textContent));el.querySelectorAll("[data-o]").forEach(o=>o.textContent=(L.fmt?.[o.dataset.o]||(v=>v))(s[o.dataset.o],s));el.querySelector(".out").innerHTML=cite(an(r.out||"",undefined,new Set()))};
 const q=()=>{if(!f)f=requestAnimationFrame(go)};el.querySelector(".ct").addEventListener("input",q);
 el.querySelector(".pre")?.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;const p=L.pre[+b.dataset.p][1];for(const k in p){const i=el.querySelector(`[data-k="${k}"]`);if(i)i.type==="checkbox"?i.checked=p[k]:i.value=p[k]}go()});lazy(el,go)});
zoomable();
if(location.hash)setTimeout(()=>document.getElementById(location.hash.slice(1))?.scrollIntoView(),60);
})();
