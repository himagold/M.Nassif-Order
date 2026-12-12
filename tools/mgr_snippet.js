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
var MF={mm:'',mb:'',mk:'',mt:'',mu:'',mp:'',mmin:'',msh:true};
function mText(v){return String(v).replace(/[&<>"']/g,function(c){return'&#'+c.charCodeAt(0)+';'})}
function showMgr(){var M=D.cb&&D.cb.m||[],it=all.filter(function(x){return x.m>=1&&x.r>0});
 try{MF.mm=localStorage.getItem('mgrm')||'';MF.msh=localStorage.getItem('mgrs')!=='0'}catch(e){}
 if(MF.mm&&!M.some(function(m){return m[1]===MF.mm}))MF.mm='';
 function uniq(k){var v={};it.forEach(function(x){if(x[k])v[x[k]]=1});return Object.keys(v).sort()}
 var OPT={},FL=[['mm','السوق',null],['mb','البراند','b'],['mk','الفئة','k'],['mt','الموسم','t'],['mu','القصة','u'],['mp','عدد القطع','p']];
 FL.forEach(function(f){OPT[f[0]]=f[2]?uniq(f[2]):M.map(function(m){return m[1]})});
 var h='<div class="mdr" id="mdr" aria-hidden="true"><div class="mdo" id="mdo"></div><aside class="mdp" role="dialog" aria-label="الفلاتر"><div class="mgh"><b>الفلاتر</b><button type="button" id="mdc" aria-label="إغلاق">×</button></div>'+
  FL.map(function(f){return '<label>'+f[1]+'<input id="'+f[0]+'" placeholder="'+(f[2]?'الكل':'اكتب أو اختر السوق')+'" autocomplete="off"></label><div class="cbl" id="'+f[0]+'l" hidden></div>'}).join('')+
  '<label>أقل رصيد (درزن)<input id="mmin" type="number" min="0" step="1" inputmode="numeric" placeholder="0"></label>'+
  '<label class="chk"><input type="checkbox" id="msh"> إظهار الرصيد</label>'+
  '<button type="button" id="mclr" class="sec">مسح الفلاتر</button><button type="button" id="mok">عرض الموديلات</button><p class="msg" id="mde"></p></aside></div>';
 document.body.appendChild(mel(h));
 FL.forEach(function(f){var i=$(f[0]);i.value=MF[f[0]]||'';combo(f[0],OPT[f[0]],function(v){MF[f[0]]=v;if(f[0]==='mm'){try{localStorage.setItem('mgrm',v)}catch(e){}}mApply()})});
 $('msh').checked=MF.msh;$('msh').onchange=function(){MF.msh=this.checked;try{localStorage.setItem('mgrs',MF.msh?'1':'0')}catch(e){}mApply()};
 $('mmin').oninput=function(){MF.mmin=this.value;mApply()};
 $('mclr').onclick=function(){['mb','mk','mt','mu','mp','mmin'].forEach(function(k){MF[k]='';$(k).value=''});mApply()};
 $('mok').onclick=mClose;$('mdc').onclick=mClose;$('mdo').onclick=mClose;
 MGRON=true;start(mCfg());mbar();mFix();
 ['wa','cp'].forEach(function(id){var e=$(id);if(e)e.addEventListener('click',function(ev){if(!MF.mm){ev.preventDefault();ev.stopImmediatePropagation();mOpen();$('mde').textContent='اختر السوق أولًا ثم أرسل الطلبية.';$('mm').focus()}},true)})}
function mCfg(){return{n:MF.mm||'بدون سوق',m:Math.max(0,Number(MF.mmin)||0),show:MF.msh?1:0,cap:0,F:{b:MF.mb?[MF.mb]:[],c:MF.mk?[MF.mk]:[],t:MF.mt?[MF.mt]:[],k:MF.mu?[MF.mu]:[],p:MF.mp?[MF.mp]:[]}}}
function mFix(){$('ttl').textContent=MF.mm?'طلبية '+MF.mm:'اختر السوق من الفلاتر';var n=['mb','mk','mt','mu','mp','mmin'].filter(function(k){return MF[k]}).length;var fb=$('mgf2');if(fb)fb.textContent='الفلاتر'+(n?' ('+n+')':'');$('mgcount').textContent=I.length+' موديل'}
function mApply(){var c=mCfg(),old=MK;MK=c.n;SHOW=c.show?0:null;var F=c.F,mn=c.m;function has(l,v){return !l.length||l.indexOf(v)>=0}
 I=all.filter(function(x){return x.r>mn&&x.m>=1&&has(F.b,x.b)&&has(F.c,x.k)&&has(F.t,x.t)&&has(F.k,x.u)&&has(F.p,x.p)});by={};I.forEach(function(x){by[x.c]=x});
 if(old!==MK){var keep=old==='بدون سوق'?B:{};B={};Object.keys(keep).forEach(function(k){if(by[k])B[k]=Math.min(by[k].m,keep[k])});try{var s=JSON.parse(LS.get('b_'+MK)||'{}');Object.keys(s).forEach(function(k){if(by[k]&&!B[k])B[k]=Math.min(by[k].m,s[k])})}catch(e){}save()}
 else Object.keys(B).forEach(function(k){if(!by[k])delete B[k]});
 ['fb','fc'].forEach(function(id){var e=$(id);if(e){e.options.length=0}});flt.b='';flt.c='';opts('fb','b','كل البراندات');opts('fc','k','كل الفئات');
 document.title=$('ttl').textContent;lim=40;render();mFix();$('mde').textContent=''}
function mOpen(){$('mdr').classList.add('on');$('mdr').setAttribute('aria-hidden','false')}
function mClose(){$('mdr').classList.remove('on');$('mdr').setAttribute('aria-hidden','true')}
function mbar(){if($('mgbar'))return;var b=mel('<div class="mgbar" id="mgbar"><button type="button" id="mgf2">الفلاتر</button><span>المدير: <b id="mgbn"></b> · <span id="mgcount"></span></span><button type="button" id="mgx2" class="sec">خروج</button></div>');
 var t=$('top');t.parentNode.insertBefore(b,t.nextSibling);$('mgbn').textContent=MGRU;$('mgf2').onclick=mOpen;$('mgx2').onclick=mout}
function combo(id,arr,pick){var inp=$(id),box=$(id+'l');inp.setAttribute('role','combobox');inp.setAttribute('aria-autocomplete','list');
 function draw(all){var q=all?'':inp.value.trim().toLowerCase(),m=arr.filter(function(v){return !q||String(v).toLowerCase().indexOf(q)>=0});box.replaceChildren();
  if(!q&&id!=='mm'){var a=document.createElement('button');a.type='button';a.textContent='الكل';a.className='cba';a.onmousedown=function(e){e.preventDefault()};a.onclick=function(){inp.value='';box.hidden=true;pick&&pick('')};box.appendChild(a)}
  m.forEach(function(v){var b=document.createElement('button');b.type='button';b.textContent=v;if(v===inp.value)b.className='cur';b.onmousedown=function(e){e.preventDefault()};b.onclick=function(){inp.value=v;box.hidden=true;inp.blur();pick&&pick(v)};box.appendChild(b)});
  if(!m.length){var e=document.createElement('p');e.textContent='لا نتائج';box.appendChild(e)}box.hidden=false}
 inp.addEventListener('focus',function(){draw(true);try{inp.select()}catch(e){}});inp.addEventListener('click',function(){if(box.hidden)draw(true)});inp.addEventListener('input',function(){draw(false)});inp.addEventListener('blur',function(){setTimeout(function(){box.hidden=true;if(pick&&!inp.value.trim()&&id!=='mm')pick('');else if(pick&&arr.indexOf(inp.value)<0){inp.value=MF[id]||''}},150)})}
