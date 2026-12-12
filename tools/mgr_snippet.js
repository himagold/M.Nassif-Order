var MH=__MGR_HASHES__,MGRU=null,MGRON=false;try{MGRU=localStorage.getItem('mgr')}catch(e){}if(MGRU&&!MH[MGRU])MGRU=null;
async function mhash(u,p){var en=new TextEncoder();var k=await crypto.subtle.importKey('raw',en.encode(p),'PBKDF2',false,['deriveBits']);var b=await crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:en.encode('nassif-orders|'+u),iterations:200000},k,256);return Array.from(new Uint8Array(b)).map(function(x){return('0'+x.toString(16)).slice(-2)}).join('')}
function mel(h){var d=document.createElement('div');d.innerHTML=h;return d.firstElementChild}
var _gate=gate;gate=function(){_gate();if($('mgo'))return;var g=$('gate');
 var b=mel('<button type="button" id="mgo" class="mgl">دخول المدير</button>');
 var f=mel('<form id="mgf" class="mgp" hidden><label>اسم المستخدم<input id="mgu" autocomplete="username" list="mgul" required></label><datalist id="mgul"><option value="ibrahim"><option value="mohamed"></datalist><label>كلمة السر<input id="mgpw" type="password" autocomplete="current-password" required></label><button type="submit">دخول</button><p class="msg" id="mge"></p></form>');
 g.appendChild(b);g.appendChild(f);b.onclick=function(){f.hidden=!f.hidden;if(!f.hidden)$('mgu').focus()};
 f.onsubmit=function(e){e.preventDefault();var u=$('mgu').value.trim().toLowerCase(),p=$('mgpw').value;$('mge').textContent='';
  if(!Object.keys(MH).length){$('mge').textContent='لم يتم تفعيل كلمات سر المدير بعد.';return}
  if(!MH[u]){$('mge').textContent='اسم المستخدم أو كلمة السر غير صحيحة.';return}
  $('mge').textContent='جارٍ التحقق…';
  mhash(u,p).then(function(h){if(h===MH[u]){try{localStorage.setItem('mgr',u)}catch(e){}MGRU=u;$('mgpw').value='';$('gate').hidden=true;showMgr()}else $('mge').textContent='اسم المستخدم أو كلمة السر غير صحيحة.'}).catch(function(){$('mge').textContent='المتصفح لا يدعم التحقق. افتح الرابط من Safari أو Chrome.'})}};
function mout(){try{localStorage.removeItem('mgr')}catch(e){}location.href=location.pathname}
function showMgr(){var M=D.cb&&D.cb.m||[],it=all.filter(function(x){return x.m>=1&&x.r>0});
 function uniq(k){var v={};it.forEach(function(x){if(x[k])v[x[k]]=1});return Object.keys(v).sort()}
 var OPT={};function dl(id,arr){OPT[id.replace(/l$/,'')]=arr;return '<div class="cbl" id="'+id+'" hidden></div>'}
 var F=[['mb','البراند','b'],['mk','الفئة','k'],['mt','الموسم','t'],['mu','القصة','u'],['mp','عدد القطع','p']];
 var h='<section class="mgp mgpanel" id="mgpanel"><div class="mgh"><b>وضع المدير: <span id="mgn"></span></b><button type="button" id="mgx">خروج</button></div>'+
 '<label>السوق<input id="mm" placeholder="اكتب أو اختر السوق" required autocomplete="off"></label>'+dl('mml',M.map(function(m){return m[1]}))+
 F.map(function(f){return '<label>'+f[1]+'<input id="'+f[0]+'" placeholder="الكل" autocomplete="off"></label>'+dl(f[0]+'l',uniq(f[2]))}).join('')+
 '<label>أقل كمية متوفرة (درزن)<input id="mmin" type="number" min="0" step="1" value="0" inputmode="numeric"></label>'+
 '<button type="button" id="mgs">فتح الطلبية</button><p class="msg" id="mgse"></p></section>';
 var p=mel(h);$('gate').parentNode.insertBefore(p,$('gate'));Object.keys(OPT).forEach(function(k){combo(k,OPT[k])});$('mgn').textContent=MGRU;$('mgx').onclick=mout;
 $('mgs').onclick=function(){var nm=$('mm').value.trim(),ok=M.some(function(m){return m[1]===nm});if(!ok){$('mgse').textContent='اختر السوق من القائمة.';return}
  var cf={n:nm,m:Math.max(0,Number($('mmin').value)||0),show:0,cap:0,F:{}};F.forEach(function(f){var v=$(f[0]).value.trim();cf.F[f[2]==='k'?'c':f[2]==='u'?'k':f[2]]=v?[v]:[]});
  MGRON=true;p.remove();start(cf);mbar()}}
function mbar(){if($('mgbar'))return;var b=mel('<div class="mgbar" id="mgbar"><span>وضع المدير: <b id="mgbn"></b></span><button type="button" id="mgc">تغيير السوق</button><button type="button" id="mgx2">خروج</button></div>');
 var t=$('top');t.parentNode.insertBefore(b,t.nextSibling);$('mgbn').textContent=MGRU;$('mgc').onclick=function(){location.href=location.pathname};$('mgx2').onclick=mout}

function combo(id,arr){var inp=$(id),box=$(id+'l');inp.setAttribute('role','combobox');inp.setAttribute('aria-autocomplete','list');
 function draw(){var q=inp.value.trim().toLowerCase(),m=arr.filter(function(v){return !q||String(v).toLowerCase().indexOf(q)>=0});box.replaceChildren();
  if(id!=='mm'&&!q){var a=document.createElement('button');a.type='button';a.textContent='الكل';a.className='cba';a.onmousedown=function(e){e.preventDefault()};a.onclick=function(){inp.value='';box.hidden=true};box.appendChild(a)}
  m.forEach(function(v){var b=document.createElement('button');b.type='button';b.textContent=v;b.onmousedown=function(e){e.preventDefault()};b.onclick=function(){inp.value=v;box.hidden=true;inp.blur()};box.appendChild(b)});
  if(!m.length){var e=document.createElement('p');e.textContent='لا نتائج';box.appendChild(e)}box.hidden=false}
 inp.addEventListener('focus',draw);inp.addEventListener('input',draw);inp.addEventListener('blur',function(){setTimeout(function(){box.hidden=true},150)})}
