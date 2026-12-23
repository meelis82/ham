{
const T=/*TOP*/;
const FIX=/*PARANDA*/; // GitHubi muutmislingid teemade kaupa, tühi kui repo on seadistamata
const LK=/*LEHED*/; // PDF-ide lehekülgede arv, ehitus loeb selle valmis failidest
const PB='/*PDFKAUST*/';
const MORE=/*MORE*/;
const Q=/*QS*/;
const PER=[2,2,2,2,2,2,1,1,1,1,2,2],KEY='dklass-1';
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const by=Object.fromEntries(Q.map(q=>[q.id,q]));
const mix=a=>{a=[...a];for(let i=a.length;i>1;){const j=Math.random()*i--|0;[a[i],a[j]]=[a[j],a[i]]}return a};
let S={r:{},t:1,pick:'all',p:null,e:null};
const load=d=>{if(d&&d.r)S={...S,...d}};
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}};
const tag=q=>(q.old?'<span class="tag">Vananenud</span>':'')+(q.dis?'<span class="tag d">Täpsustus</span>':'');
const info=q=>q.old||q.dis?`<p class="info">${esc(q.old||q.dis)}</p>`:'';
const card=(q,mine)=>`<article class="q"><small>${q.id}${tag(q)}</small><h3>${esc(q.q)}</h3><ol>${q.a.map((a,i)=>`<li class="${i===q.c?'y':i===mine?'n':''}">${i===q.c?'✓ ':i===mine?'✗ ':''}${esc(a)}${i===mine&&i!==q.c?' (sinu vastus)':''}</li>`).join('')}</ol><p>${esc(q.w)}</p>${info(q)}</article>`;
function head(){
 const ok=Q.filter(q=>S.r[q.id]===1).length,bad=Q.filter(q=>S.r[q.id]===0).length;
 $('sum').textContent=ok+bad?`Viimati õigesti vastatud: ${ok} / 150. Vajab kordamist: ${bad}.`:'Skaala täitub kollasega, kui vastad teema küsimustele õigesti.';
 $('dial').innerHTML=T.map((t,i)=>{const l=Q.filter(q=>q.m===i+1),k=l.filter(q=>S.r[q.id]===1).length;return`<button data-t="${i+1}" aria-current="${S.t===i+1}" title="${esc(t[0])}" aria-label="${i+1}. ${esc(t[0])}, õigesti ${k} / ${l.length}"><i><b style="height:${100*k/l.length}%"></b></i>${i+1}</button>`}).join('');
}
function learn(){
 const f=$('find').value.trim().toLowerCase(),t=T[S.t-1],M=MORE[S.t-1];
 const l=f?Q.filter(q=>[q.id,q.q,...q.a].join(' ').toLowerCase().includes(f)):Q.filter(q=>q.m===S.t);
 $('notes').innerHTML=f?`<p>Leitud ${l.length} küsimust.</p>`:`<h2 style="margin-bottom:16px">${S.t}. ${esc(t[0])}</h2><div class="note"><ul>${t[1].map(x=>`<li>${esc(x)}</li>`).join('')}</ul><p class="trap"><b>Pane tähele</b>${esc(t[2])}</p></div><div class="more">${M.b.map(x=>`<div><h3>${esc(x[0])}</h3><p>${esc(x[1])}</p></div>`).join('')}</div>${M.t?`<table><thead><tr>${M.t[0].map(x=>`<th>${esc(x)}</th>`).join('')}</tr></thead><tbody>${M.t[1].map(w=>`<tr>${w.map(x=>`<td>${esc(x)}</td>`).join('')}</tr>`).join('')}</tbody></table>`:''}${(M.x||[]).map(x=>`<h3 class="bh">${esc(x[0])}</h3><p class="bp">${esc(x[3])}</p><table><thead><tr>${x[1].map(c=>`<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>${x[2].map(w=>`<tr>${w.map(c=>`<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`).join('')}${(M.d||[]).map(x=>`<h3 class="bh">${esc(x[0])}</h3><p class="bp">${esc(x[1])}</p>${x[2].length?`<ol class="talk">${x[2].map((l,i)=>`<li class="${i%2?'r':''}">${esc(l)}</li>`).join('')}</ol>`:''}<p class="bp">${esc(x[3])}</p>${x[4]?`<p style="margin-top:12px"><a class="pdf" data-pdf="${x[4]}" href="${PB+x[4]}" download>Prindi harjutusleht (PDF, ${LK[x[4]]??"?"} lk)</a> <span role="status"></span></p>`:''}`).join('')}<p style="margin-top:24px"><button class="go" data-prac="${S.t}">Harjuta seda teemat</button></p>${FIX.length?`<p class="soft" style="margin-top:12px">Leidsid vea? Paranda GitHubis: <a href="${FIX[S.t-1].replace('%s','teemad')}">konspekti</a> või <a href="${FIX[S.t-1].replace('%s','kusimused')}">küsimuste selgitusi</a>.</p>`:''}`;
 $('list').innerHTML=l.map(q=>card(q)).join('');
}
const pool=()=>S.pick==='all'?Q:S.pick==='bad'?Q.filter(q=>S.r[q.id]===0):S.pick==='new'?Q.filter(q=>S.r[q.id]===undefined):Q.filter(q=>q.m===+S.pick);
function start(){S.p={ids:mix(pool()).map(q=>q.id),i:0,ok:0,o:null,s:null};prac()}
function prac(){
 const o=[['all','Kõik küsimused'],['bad','Valesti vastatud'],['new','Veel vastamata'],...T.map((t,i)=>[i+1,`${i+1}. ${t[0]}`])];
 $('pick').innerHTML=o.map(([v,n])=>`<option value="${v}"${String(v)===String(S.pick)?' selected':''}>${esc(n)}</option>`).join('');
 const p=S.p,B=$('play');
 if(!p.ids.length)B.innerHTML='<p>Selles valikus küsimusi ei ole. Vali ülalt midagi muud.</p>';
 else if(p.i>=p.ids.length)B.innerHTML=`<div class="res"><b>${p.ok} / ${p.ids.length}</b>õigesti vastatud</div><button class="go" data-again>Harjuta uuesti</button>`;
 else{const q=by[p.ids[p.i]];p.o??=mix([0,1,2]);const d=p.s!==null;
  B.innerHTML=`<p class="soft">Küsimus ${p.i+1} / ${p.ids.length}, õigesti ${p.ok}. ${q.id}${tag(q)}</p><h2>${esc(q.q)}</h2><div class="opts">${p.o.map(i=>`<button data-a="${i}"${d?' disabled':''} class="${d&&i===q.c?'y':d&&i===p.s?'n':''}">${d&&i===q.c?'✓ ':d&&i===p.s?'✗ ':''}${esc(q.a[i])}</button>`).join('')}</div>`+(d?`<p><b>${p.s===q.c?'Õige.':'Vale.'}</b> ${esc(q.w)}</p>${info(q)}<button class="go" data-next id="next">Järgmine</button>`:'<p class="soft">Klaviatuuril: 1, 2, 3</p>');}
 save();
}
function answer(i){const p=S.p,q=by[p.ids[p.i]];if(!q||p.s!==null)return;p.s=i;S.r[q.id]=+(i===q.c);p.ok+=S.r[q.id];prac();head();$('next').focus({preventScroll:true})}
function next(){const p=S.p;p.i++;p.s=p.o=null;prac()}
function newExam(){const used=new Set,ids=[];T.forEach((_,m)=>{let n=PER[m];const l=mix(Q.filter(q=>q.m===m+1));for(const q of [...l.filter(q=>!q.g.length),...l.filter(q=>q.g.length)].sort(()=>Math.random()-.5)){if(!n)break;if(q.g.some(g=>used.has(g)))continue;q.g.forEach(g=>used.add(g));ids.push(q.id);n--}});S.e={ids,o:ids.map(()=>mix([0,1,2])),a:{},done:false};exam();scrollTo(0,0)}
function exam(){
 const e=S.e,B=$('exam');
 if(!e)B.innerHTML='<h2>Proovieksam</h2><p style="max-width:66ch">20 juhuslikku küsimust kõigist teemadest, nagu ES2ICE harjutuses. Vastused näed alles pärast esitamist.</p><p><button class="go" data-new>Alusta</button></p>';
 else if(e.done){const k=e.ids.filter(i=>e.a[i]===by[i].c).length,bad=e.ids.filter(i=>e.a[i]!==by[i].c);
  B.innerHTML=`<div class="res"><b>${k} / 20</b>${k>=15?'Läbitud.':'Ei läbinud, vaja on 15 õiget.'}</div><p><button class="go" data-new>Uus proovieksam</button></p>${bad.length?'<h2>Vaata üle</h2>'+bad.map(i=>card(by[i],e.a[i])).join(''):''}`}
 else{const n=Object.keys(e.a).length;B.innerHTML=e.ids.map((id,k)=>{const q=by[id];return`<div class="play q"><h3>${k+1}. ${esc(q.q)}</h3><div class="opts">${e.o[k].map(i=>`<button data-x="${id}" data-i="${i}" aria-pressed="${e.a[id]===i}">${esc(q.a[i])}</button>`).join('')}</div></div>`}).join('')+`<div class="bar"><button class="go" data-send>Esita vastused</button><span id="cnt">Vastatud ${n} / 20</span></div>`}
 save();
}
const PLAN=/*PLAN*/;
const DICT=/*DICT*/;
$('plan').innerHTML=PLAN.map((p,i)=>`<li><h3>${i+1}. ${esc(p[0])}</h3><div>${p[1].map(n=>`<button data-t="${n}">Teema ${n}: ${esc(T[n-1][0])}</button>`).join('')}</div></li>`).join('')+'<li><h3>7. Proovieksam</h3><p>Tee proovieksamit, kuni saad mitu korda järjest vähemalt 18 õiget. Siis on varu ka närvi jaoks.</p><p style="margin-top:8px"><a href="#eksam">Ava proovieksam</a></p></li>';
$('dict').innerHTML=DICT.map(x=>`<div><dt>${esc(x[0])}</dt><dd>${esc(x[1])}</dd></div>`).join('');
const FQ=[["3,67 MHz on 80 m laineala",1,"Täpne pikkus 82 m. Siin räägivad Eesti amatöörid (3670 kHz). Pikk laine vajab suurt antenni. Öösel levib kaugele."],["29,6 MHz on 10 m laineala",3,"Täpne pikkus 10,1 m. FM-i kutsesagedus. Kui Päike on aktiivne, levib päeval väga kaugele."],["145,5 MHz on 2 m laineala",9,"Täpne pikkus 2,06 m. FM-i kutsesagedus. Lühike laine, antenn on umbes poole meetri pikkune varras. Tavaline kohaliku side ala."],["433,5 MHz on 70 cm laineala",22,"Täpne pikkus 69 cm. FM-i kutsesagedus. Väga lühike laine, antenn mahub käsijaama külge."]];
const wave=()=>{const f=FQ[$('hz').value],s=$('wave'),w=s.clientWidth;if(!w)return;let d='';for(let x=0;x<=w;x+=1)d+=(x?'L':'M')+x+' '+(55-42*Math.sin(x/w*f[1]*2*Math.PI)).toFixed(1);s.setAttribute('viewBox',`0 0 ${w} 110`);s.innerHTML=`<path d="${d}" fill="none" stroke="var(--link)" stroke-width="3"/>`;$('hzl').textContent=f[0];$('hzn').textContent=f[2]+' Joonis on tinglik, mitte mõõtkavas.'};
$('hz').oninput=wave;const waveRO=new ResizeObserver(wave);waveRO.observe($('wave'));
let mp=null,pin=null,box=null;
const mark=c=>{if(!mp||!c)return;const [a,b]=c,s=Math.floor((a+90)*24)/24-90,w=Math.floor((b+180)*12)/12-180;if(!mp.getBounds().contains(c))mp.setView(c,11);pin?pin.setLatLng(c):pin=L.circleMarker(c,{radius:7,color:'#11131a',weight:2,fillColor:'#ffd21f',fillOpacity:1}).addTo(mp);const k=[[s,w],[s+1/24,w+1/12]];box?box.setBounds(k):box=L.rectangle(k,{color:'#1746c7',weight:2,fillOpacity:.12,interactive:false}).addTo(mp)};
const PH=Object.fromEntries(MORE[10].t[1].flat().filter(Boolean).map(x=>[x[0],x.slice(2)])),NR=['null','üks','kaks','kolm','neli','viis','kuus','seitse','kaheksa','üheksa'];
const grid=(la,lo)=>{let x=(lo+180)/20,y=(la+90)/10,s='';for(const [n,c] of[[10,65],[24,48],[10,65],[1,48]]){const a=Math.floor(x+1e-9),b=Math.floor(y+1e-9);s+=String.fromCharCode(c+a,c+b);x=(x-a)*n;y=(y-b)*n}return s};
const coord=s=>{const u=/#map=[\d.]+\/(-?[\d.]+)\/(-?[\d.]+)/.exec(s)||/@(-?[\d.]+),(-?[\d.]+)/.exec(s);if(u)return Math.abs(u[1])<90&&Math.abs(u[2])<180?[+u[1],+u[2]]:null;const n=(s.match(/-?\d+(?:[.,]\d+)?/g)||[]).map(v=>+v.replace(',','.'));let a,b;
 if(n.length===2)[a,b]=n;else if(n.length===4){a=n[0]+n[1]/60;b=n[2]+n[3]/60}else if(n.length===6){a=n[0]+n[1]/60+n[2]/3600;b=n[3]+n[4]/60+n[5]/3600}else return null;
 if(/\d[^a-z]*S/i.test(s))a=-Math.abs(a);if(/\d[^a-z]*W/i.test(s))b=-Math.abs(b);return Math.abs(a)<90&&Math.abs(b)<180?[a,b]:null};
const qth=()=>{const v=$('qth').value.trim(),o=$('qo'),r=/^([A-R]{2})(\d{2})(?:([A-X]{2}))?$/i.exec(v);let g,x='',osm='';
 if(r){g=v.toUpperCase();const k=i=>g.charCodeAt(i)-65,s=g[4]!==undefined;x=`Ruudu keskpunkt: ${((k(1)*10+ +g[3])+(s?(k(5)+.5)/24:.5)-90).toFixed(3)}, ${((k(0)*20+g[2]*2)+(s?(k(4)+.5)/12:1)-180).toFixed(3)}`}
 else{const c=coord(v);if(!c){o.innerHTML='<p>Sisesta kaks arvu, näiteks 59.437, 24.754, või lokaator, näiteks KO29JK.</p>';return}
  osm=`https://www.openstreetmap.org/?mlat=${c[0].toFixed(5)}&mlon=${c[1].toFixed(5)}#map=12/${c[0].toFixed(5)}/${c[1].toFixed(5)}`;const f=grid(...c);g=f.slice(0,6);x=`Digiside jaoks: ${f.slice(0,4)}. Väga täpselt: ${f}.`;if(c[0]>21&&c[0]<29&&c[1]>57&&c[1]<60)x+=' Kas laius ja pikkus on vahetuses? Eestis on laius umbes 58–59 ja pikkus 22–28.'}
 o.innerHTML=`<p class="big">${esc(g)}</p><p>Ütle: ${esc([...g].map(c=>PH[c]||NR[c]).join(', '))}</p><p class="soft">${esc(x)}</p><p><a href="https://www.levinecentral.com/ham/grid_square.php?Grid=${encodeURIComponent(g)}">Vaata seda ruutu kaardil</a>${osm?` &nbsp; <a href="${esc(osm)}">Ava koht OpenStreetMapis</a>`:''}</p>`;mark(r?null:coord(v))};
$('qth').oninput=qth;
if(self===top&&isSecureContext&&navigator.geolocation){$('geo').hidden=false;$('geo').onclick=()=>{const b=$('geo');b.textContent='Otsin…';navigator.geolocation.getCurrentPosition(p=>{b.textContent='Kasuta minu asukohta';$('qth').value=p.coords.latitude.toFixed(4)+', '+p.coords.longitude.toFixed(4);qth()},()=>{b.textContent='Asukohta ei saanud'},{timeout:15000})}}
// Kaart (Leaflet + OpenStreetMap) laetakse alles nupuvajutusel; artifacti raamis on väliskaardid keelatud.
if(self===top&&/^https?:$/.test(location.protocol)){const B=$('mapb');B.hidden=false;B.onclick=()=>{B.disabled=true;$('mapm').textContent='Laen kaarti…';const U='https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/',c=document.createElement('link'),s=document.createElement('script');c.rel='stylesheet';c.href=U+'leaflet.min.css';s.src=U+'leaflet.min.js';
 s.onerror=()=>{B.disabled=false;$('mapm').textContent='Kaarti ei saanud laadida. Kasuta OpenStreetMapi linki.'};
 s.onload=()=>{B.hidden=true;$('map').hidden=false;const c0=coord($('qth').value)||[58.7,25.2];mp=L.map('map').setView(c0,11);L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'}).addTo(mp);mp.on('click',e=>{const p=e.latlng.wrap();$('qth').value=p.lat.toFixed(4)+', '+p.lng.toFixed(4);qth()});$('mapm').textContent='Klõpsa kaardil oma asukohale. Sinine ruut on sinu lokaator.';mark(c0)};
 document.head.append(c,s)}}
const AB=[['80 m',3.67],['10 m',28.5],['6 m',51.51],['4 m',70.45],['2 m',145.5],['70 cm',433.5],['23 cm',1297.5]],mm=v=>(v>=3?v.toFixed(2)+' m':v>=1?v.toFixed(2)+' m':(v*100).toFixed(1)+' cm').replace('.',',');
$('afb').innerHTML=AB.map(b=>`<button data-f="${b[1]}">${b[0]}</button>`).join('');
const ant=()=>{const f=+$('af').value.trim().replace(',','.');$('ao').innerHTML=f>=1&&f<=3000?[['Dipool kokku',143/f],['Dipooli üks haru',71.5/f],['Veerandlaine varras',71.5/f],['Vastukaal (4 tk)',75/f],['Raamantenn',306/f],['Lainepikkus',300/f]].map(x=>`<p><span>${x[0]}</span><b>${mm(x[1])}</b></p>`).join(''):'<p>Kirjuta sagedus vahemikus 1–3000 MHz, näiteks 145 või 28,5.</p>'};
$('af').oninput=ant;$('afb').onclick=e=>{const b=e.target.closest('[data-f]');if(b){$('af').value=b.dataset.f.replace('.',',');ant()}};
// Aadress pannakse kokku skriptis, et lihtsad robotid seda lehe koodist ei korjaks.
const mail=/*MEIL*/.join(String.fromCharCode(64));document.querySelectorAll('.mail').forEach(a=>{a.href='mailto:'+mail+'?subject='+encodeURIComponent('D-klassi õpik');a.textContent=mail});
function route(){let h=location.hash.slice(1);if(!['alusta','alused','opi','harjuta','eksam','antennid','aegunud','sagedused','qth-lokaator'].includes(h))h=Object.keys(S.r).length?'opi':'alusta';
 for(const v of['alusta','alused','opi','harjuta','eksam','antennid','aegunud','sagedused','qth-lokaator'])$('v-'+v).hidden=v!==h;
 document.querySelectorAll('nav a').forEach(a=>a.hash==='#'+h?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
 if(h==='harjuta')S.p?prac():start();if(h==='eksam')exam();}
const go=h=>{if(location.hash==='#'+h)route();else location.hash=h};
let sure=0;
document.addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b)return;const d=b.dataset;
 if(d.t){S.t=+d.t;$('find').value='';save();head();learn();go('opi');if(b.closest('#v-alusta,#v-alused,#v-antennid'))scrollTo(0,0)}
 else if(d.go)$(d.go).scrollIntoView();
 else if(d.prac){S.pick=d.prac;start();go('harjuta')}
 else if(d.a)answer(+d.a);else if('next'in d)next();else if('again'in d)start();
 else if('new'in d)newExam();
 else if(d.x){S.e.a[d.x]=+d.i;b.parentNode.querySelectorAll('button').forEach(o=>o.setAttribute('aria-pressed',o===b));$('cnt').textContent=`Vastatud ${Object.keys(S.e.a).length} / 20`;save()}
 else if('send'in d){const n=20-Object.keys(S.e.a).length;if(n&&!d.ok){d.ok=1;b.textContent='Esita ikkagi';$('cnt').textContent=`${n} küsimust on vastamata.`;return}
  S.e.done=true;S.e.ids.forEach(i=>S.r[i]=+(S.e.a[i]===by[i].c));exam();head();scrollTo(0,0)}
 else if(b.id==='reset'){if(!sure){sure=1;b.textContent='Kindel? Vajuta uuesti';return}sure=0;b.textContent='Kustuta edenemine';S.r={};S.p=S.e=null;save();head();route()}
});
$('pick').onchange=e=>{S.pick=e.target.value;start()};$('find').oninput=learn;
addEventListener('keydown',e=>{if(!$('v-harjuta').hidden&&!/SELECT|INPUT/.test(e.target.tagName)&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&/^[123]$/.test(e.key)&&S.p?.o&&S.p.s===null)answer(S.p.o[e.key-1])});
addEventListener('hashchange',route);
addEventListener('claude:export',e=>e.detail.setRows('#list',Q.map(q=>({Nr:q.id,Teema:T[q.m-1][0],Küsimus:q.q,Õige:q.a[q.c],Valed:q.a.filter((_,i)=>i!==q.c).join(' / '),Selgitus:q.w,Märkus:q.old?'Vananenud: '+q.old:q.dis||''}))));
const boot=d=>{try{load(JSON.parse(localStorage.getItem(KEY)))}catch{}load(d);if(d?.q)$('qth').value=d.q;delete S.q;if(d?.af)$('af').value=d.af;delete S.af;delete S.fb;qth();ant();head();learn();$('oldl').innerHTML=Q.filter(q=>q.old).map(q=>card(q)).join('');$('disl').innerHTML=Q.filter(q=>q.dis).map(q=>card(q)).join('');route()};
// Ettepaneku- ja veavorm avanevad eeltäidetult: kaasa läheb teema, küsimus või vaheleht, mida parajasti vaadati.
const koht=()=>{const v=[...document.querySelectorAll('nav a')].find(a=>a.hasAttribute('aria-current')),h=v?.hash;
 if(h==='#harjuta'&&S.p?.ids[S.p.i])return S.p.ids[S.p.i];
 if(h==='#opi')return $('find').value.trim()?'':`Teema ${S.t}. ${T[S.t-1][0]}`;
 return v?.textContent||''};
document.addEventListener('click',ev=>{const a=ev.target.closest('a[data-vorm]');if(!a)return;const u=new URL(a.href),k=koht(),viga=a.dataset.vorm==='viga';
 u.searchParams.set('title',(viga?'Viga: ':'Ettepanek: ')+k);if(viga)u.searchParams.set('koht',k);a.href=u});
// Artifactis salvestab nupp kaasasoleva PDF-i; mujal on see tavaline link.
let dl=null;window.claude?.use?.('downloads').then(d=>{dl=d},()=>{});
document.addEventListener('click',async ev=>{
 const A=ev.target.closest('[data-pdf]');if(!A||!dl)return;ev.preventDefault();const m=A.nextElementSibling,F=A.dataset.pdf;m.textContent='Valmistan ette…';
 try{const x=await fetch(F);if(!x.ok)throw{code:'fetch'};await dl.save({filename:F,data:await x.blob()});m.textContent='Salvestatud.'}
 catch(e){m.textContent=e?.code==='declined'?'':'Salvestamine ei õnnestunud. Proovi aadressilt /*LYHIAADRESS*/'}
});
const H=window.claude?.hot;H?.snapshot?.(()=>({...S,q:$('qth').value,af:$('af').value}));H?.ready?H.ready(boot):boot(H?.data);
}
