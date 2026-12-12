#!/usr/bin/env python3
"""يبني نسخة التطبيق (PWA) من index.html لصفحة طلبيات الزبائن.
الاستخدام: python3 build_pwa.py <artifact-index.html> <img-dir> <out-dir>"""
import sys, re, os, shutil, json, time, hashlib
src, imgdir, out = sys.argv[1:4]
here = os.path.dirname(os.path.abspath(__file__))
mgr_file = sys.argv[4] if len(sys.argv) > 4 else os.path.join(here, 'managers.json')
MGRH = json.load(open(mgr_file)) if os.path.exists(mgr_file) else {}
s = open(src, encoding='utf8').read()
# الملف المنشور على Claude فيه غلاف خارجي؛ نأخذ المستند الداخلي
i = s.lower().find('<!doctype html>', 20)
if i > 0:
    s = s[i:]
    j = s.rfind('</html>'); s = s[:j+7]
    j = s.rfind('</html>', 0, len(s)-7)
    if j > 0 and s[j:].strip().endswith('</body></html>') and s[:j].rstrip().endswith('</script></body>'): s = s[:j+7]
HEAD = ('<link rel="manifest" href="manifest.webmanifest">'
        '<link rel="apple-touch-icon" href="apple-touch-icon.png">'
        '<link rel="icon" type="image/png" href="icon-192.png">'
        '<meta name="apple-mobile-web-app-capable" content="yes">'
        '<meta name="mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-status-bar-style" content="default">'
        '<meta name="apple-mobile-web-app-title" content="M.Nassif Order">'
        '<meta name="theme-color" content="#1b344d">')
assert '</title>' in s
s = s.replace('</title>', '</title>' + HEAD, 1)
# شريط التثبيت تحت الهيدر
BAR = ('<style>img{-webkit-touch-callout:none;-webkit-user-select:none;user-select:none;-webkit-user-drag:none}.grid img,.pic img{pointer-events:none}.mgl{display:block;margin:18px auto 0;font:inherit;font-size:14px;background:none;border:0;color:var(--mut);text-decoration:underline;cursor:pointer;min-height:44px}.mgp{display:grid;gap:10px;max-width:460px;margin:12px auto;padding:14px;border:1px solid var(--line);border-radius:12px;background:var(--pan)}.mgp[hidden]{display:none}.mgp label{display:grid;gap:4px;font-weight:700;font-size:14px}.mgp input{font:inherit;font-size:16px;padding:10px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--fg)}.mgp button,.mgbar button{font:inherit;font-weight:700;min-height:44px;border:0;border-radius:10px;background:#1b344d;color:#fff;padding:8px 14px;cursor:pointer}.mdr{position:fixed;inset:0;z-index:200;visibility:hidden}.mdr.on{visibility:visible}.mdo{position:absolute;inset:0;background:rgba(0,0,0,.4);opacity:0;transition:opacity .2s}.mdr.on .mdo{opacity:1}.mdp{position:absolute;top:0;bottom:0;left:0;width:min(360px,88vw);overflow:auto;background:var(--bg);color:var(--fg);padding:calc(14px + env(safe-area-inset-top,0px)) 14px 24px;display:flex;flex-direction:column;gap:10px;transform:translateX(-105%);transition:transform .22s;box-shadow:2px 0 14px rgba(0,0,0,.3)}.mdr.on .mdp{transform:none}.mdp>*{flex:none}.mdp label{display:grid;gap:4px;font-weight:700;font-size:14px}.mdp input:not([type=checkbox]){font:inherit;font-size:16px;padding:10px;border:1px solid var(--line);border-radius:10px;background:var(--pan);color:var(--fg)}.mdp .chk{display:flex;align-items:center;gap:8px;min-height:44px}.mdp .chk input{width:22px;height:22px}.mdp button{font:inherit;font-weight:700;min-height:44px;border:0;border-radius:10px;background:#1b344d;color:#fff;cursor:pointer}.mdp .sec,.mgbar .sec,#mdc{background:var(--pan);color:var(--fg);border:1px solid var(--line)}#mdc{min-width:44px;font-size:20px}@media(prefers-reduced-motion:reduce){.mdp,.mdo{transition:none}}.mgpanel{margin:12px 16px}.cbl{max-height:240px;overflow:auto;border:1px solid var(--line);border-radius:10px;background:var(--bg);margin-top:-6px}.cbl[hidden]{display:none}.cbl button{display:block;width:100%;text-align:start;min-height:44px;padding:8px 12px;border:0;border-bottom:1px solid var(--line);background:none;color:var(--fg);font:inherit;font-size:16px;border-radius:0;font-weight:400}.cbl .cba{color:var(--mut)}.cbl .cur{font-weight:700;background:var(--pan)}.cbl p{margin:0;padding:10px 12px;color:var(--mut)}.mgh{display:flex;justify-content:space-between;align-items:center;gap:8px}.mgh button{background:var(--bg);color:var(--fg);border:1px solid var(--line)}.mgbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:8px 16px 0;padding:8px 12px;border-radius:12px;background:#fdf3e1;color:#7a4b00;font-size:14px}.mgbar span{flex:1}.mgbar button{min-height:38px;font-size:14px}#inst{display:flex;margin:8px 16px 0;padding:10px 12px;border-radius:12px;background:var(--pan);border:1px solid var(--line);gap:10px;align-items:center;font-size:14px}#inst[hidden],#instb[hidden]{display:none}</style><div id="inst" hidden>'
       '<span id="instt" style="flex:1"></span>'
       '<button id="instb" type="button" hidden style="font:inherit;font-weight:700;border:0;border-radius:10px;padding:8px 14px;background:#1b344d;color:#fff">تثبيت</button>'
       '<button id="instx" type="button" aria-label="إغلاق" style="font:inherit;border:0;background:none;color:var(--mut);font-size:20px;padding:4px 8px">×</button></div>')
k = '<p class="msg" id="msg"'
assert k in s
s = s.replace(k, BAR + k, 1)
# تذكّر كود الزبون على الجهاز
k = 'function gate(){'
assert k in s
WRAP = ("var _pk=parseKey;parseKey=function(k){k=String(k||'').trim();return _pk(k).then(function(c){try{if(c&&!c.off)LS.set('lastk',k);"
        "else if(LS.get('lastk')===k)localStorage.removeItem('lastk')}catch(e){}return c})};\n")
MGR = open(os.path.join(here, 'mgr_snippet.js'), encoding='utf8').read().replace('__MGR_HASHES__', json.dumps(MGRH))
s = s.replace(k, WRAP + MGR + k, 1)
k2 = "'طلبية من: '+MK"
assert s.count(k2) == 2
s = s.replace(k2, "'طلبية من: '+MK+(MGRON?' (بواسطة المدير '+MGRU+')':'')")
k = 'var uk=urlKey();'
assert k in s
s = s.replace(k, "var uk=urlKey()||(MGRU?'':(LS.get('lastk')||''));if(!uk&&MGRU){showMgr()}else ", 1)
PWA = r"""<script>(function(){
document.addEventListener('contextmenu',function(e){if(e.target&&e.target.tagName==='IMG')e.preventDefault()});document.addEventListener('dragstart',function(e){if(e.target&&e.target.tagName==='IMG')e.preventDefault()});
var sa=window.matchMedia&&matchMedia('(display-mode: standalone)').matches||navigator.standalone;
try{if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost'))navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(function(r){try{r.update()}catch(e){}}).catch(function(){})}catch(e){}
var b=document.getElementById('inst');if(!b||sa)return;
var st=function(k){try{return localStorage.getItem(k)}catch(e){return null}};
if(st('instx')==='1')return;
var t=document.getElementById('instt'),ib=document.getElementById('instb'),ua=navigator.userAgent,ev=null;
var ios=/iPhone|iPad|iPod/.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
if(ios){t.textContent=/CriOS|FxiOS|EdgiOS/.test(ua)?'لتثبيت التطبيق افتح هذا الرابط في Safari، ثم زر المشاركة ثم «إضافة إلى الشاشة الرئيسية».':'لتثبيت التطبيق: اضغط زر المشاركة (أو ⋯ ثم مشاركة) واختر «إضافة إلى الشاشة الرئيسية».';b.hidden=false}
window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();ev=e;t.textContent='ثبّت تطبيق الطلبيات على جوالك ليفتح من أيقونة مباشرة.';ib.hidden=false;b.hidden=false});
ib.onclick=function(){if(!ev)return;ev.prompt();ev.userChoice.then(function(){ev=null;b.hidden=true})};
window.addEventListener('appinstalled',function(){b.hidden=true});
document.getElementById('instx').onclick=function(){b.hidden=true;try{localStorage.setItem('instx','1')}catch(e){}};
})();</script>"""
j = s.rfind('</body>')
s = s[:j] + PWA + s[j:]
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'index.html'), 'w', encoding='utf8').write(s)
oi = os.path.join(out, 'img')
sys.path.insert(0, here)
from watermark import watermark
di = s.find('id="d"'); dj = s.find('>', di) + 1; dk = s.find('</script>', dj)
ITEMS = json.loads(s[dj:dk])['items']
shutil.rmtree(oi, ignore_errors=True); os.makedirs(oi)
for fn in sorted(os.listdir(imgdir)):
    f = fn.rsplit('.', 1)[0]
    watermark(os.path.join(imgdir, fn), os.path.join(oi, fn), [(x['x'], x['y'], x['b']) for x in ITEMS if x.get('f') == f])
imgs = sorted('img/' + f for f in os.listdir(oi))
man = {"name": "طلبيات محمد ناصيف", "short_name": "M.Nassif Order", "lang": "ar", "dir": "rtl",
       "start_url": "./", "scope": "./", "display": "standalone", "orientation": "portrait",
       "background_color": "#1b344d", "theme_color": "#1b344d",
       "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
                 {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
                 {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
json.dump(man, open(os.path.join(out, 'manifest.webmanifest'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
hh = hashlib.sha1(s.encode())
for u in imgs: hh.update(open(os.path.join(out, u), 'rb').read())
for u in ['icon-192.png', 'icon-512.png', 'apple-touch-icon.png']:
    if os.path.exists(os.path.join(out, u)): hh.update(open(os.path.join(out, u), 'rb').read())
ver = hh.hexdigest()[:10]
sw = """const V='nasif-%s';
const CORE=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'];
const IMGS=%s;
self.addEventListener('install',e=>{self.skipWaiting();const R=u=>new Request(u,{cache:'reload'});e.waitUntil(caches.open(V).then(c=>c.addAll(CORE.map(R)).then(()=>Promise.allSettled(IMGS.map(u=>c.add(R(u)))))))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
 if(r.mode==='navigate'||(u.origin===location.origin&&/\\/(index\\.html)?$/.test(u.pathname))){
  e.respondWith(fetch(r.url,{cache:'no-cache'}).then(res=>{const cp=res.clone();caches.open(V).then(c=>c.put('index.html',cp));return res}).catch(()=>caches.match('index.html',{ignoreSearch:true})));return}
 if(u.origin===location.origin||/fonts\\.(googleapis|gstatic)\\.com$/.test(u.hostname)){
  e.respondWith(caches.match(r,{ignoreSearch:true}).then(m=>m||fetch(r).then(res=>{if(res.ok||res.type==='opaque'){const cp=res.clone();caches.open(V).then(c=>c.put(r,cp))}return res})))}
});
""" % (ver, json.dumps(imgs))
open(os.path.join(out, 'sw.js'), 'w', encoding='utf8').write(sw)
open(os.path.join(out, '.nojekyll'), 'w').write('')
print('ok', ver, len(imgs), 'images')
