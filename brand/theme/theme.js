(function(){
var C=__CATS__,D=document,W=window,PG='__PAGES__';
function $(s,r){return (r||D).querySelector(s)}
function $$(s,r){return [].slice.call((r||D).querySelectorAll(s))}
function labs(e){return $$('.lb i',e).map(function(i){return i.textContent.trim()})}
function get(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}}
function put(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function path(u){return String(u||'').replace(/^https?:\/\/[^\/]+/,'').split(/[?#]/)[0]}
function el(t,cls,txt){var e=D.createElement(t);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
function day(s){var d=new Date(s);return isNaN(d)?'':d.toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric',timeZone:'America/New_York'})}
function byId(id){return C.filter(function(c){return c.id===id})[0]}
/* first match wins: travel, then sale and gift posts, then the product categories in this order */
var ORDER=['travel','deals','car','kitchen','cleaning','pets','comfort','tech'];
function catOf(labels){
  for(var i=0;i<ORDER.length;i++){var c=byId(ORDER[i]);if(labels.some(function(l){return c.labels.indexOf(l)>-1}))return c}
  return byId('tech')}

/* pictures are real photos only: a cover listed in brand/real-covers.json, or a photo chosen in photos.json; otherwise none */
var RC=__COVERS__;
function shot(p){
  var c=p.dir&&RC['posts/'+p.dir];
  /* our own photo of the exact product beats a cover that only shows the topic */
  if(c&&!(c.subject==='topic'&&p.img))return {s:PG+'posts/'+p.dir+'/images/cover.jpg?v='+encodeURIComponent(c.v||1),f:'',c:c.credit||''};
  return p.img?{s:p.img,f:p.fit||'',c:p.credit||''}:null}
function pic(p){
  var x=shot(p);if(!x)return null;
  var i=el('img',x.f==='fit'?'real fit':'real');i.alt='';i.width=1200;i.height=630;i.loading='lazy';i.decoding='async';if(x.c)i.title=x.c;
  i.addEventListener('error',function(){var d=i.parentNode;i.remove();if(d&&d.classList.contains('card'))d.classList.add('txt');if(d)d.classList.remove('p')});
  i.src=x.s;return i}
/* "Product: detail" becomes a headline and a second line */
function split(a,t){
  t=t.trim();var m=t.match(/^(.{8,58}?[:?])\s+(.+)$/);
  a.textContent='';a.appendChild(el('b',null,m?m[1].replace(/:$/,''):t));
  if(m){a.appendChild(D.createTextNode(' '));a.appendChild(el('span',null,m[2]))}}

/* what this reader saw and saved, kept on this device only */
var seen=get('vp-seen',0),saved=get('vp-saved',[]);
if(!get('vp-now',0)||Date.now()-get('vp-now',0)>18e5){seen=get('vp-now',0);put('vp-seen',seen)}
put('vp-now',Date.now());
function isSaved(u){return saved.some(function(s){return s.u===path(u)})}
function saveBtn(p){var b=el('button','sv');b.type='button';
  function paint(){var on=isSaved(p.url);b.setAttribute('aria-pressed',on);b.textContent=on?'Saved':'Save';b.setAttribute('aria-label',(on?'Remove from saved: ':'Save for later: ')+p.title)}
  b.addEventListener('click',function(){var u=path(p.url);
    if(isSaved(u))saved=saved.filter(function(s){return s.u!==u});else saved.unshift({u:u,t:p.title});
    saved=saved.slice(0,40);put('vp-saved',saved);paint();count();if(isSaved(u))nudge('Saved on this device. Follow to get the next guide too.')});
  paint();return b}
function count(){
  $$('.hd-saved .n').forEach(function(n){n.textContent=saved.length||''});
  var s=$('#saved');if(!s)return;
  s.hidden=!saved.length&&location.hash!=='#saved';var g=$('.grid',s);g.textContent='';
  saved.forEach(function(x){g.appendChild(card(K[x.u]||{url:x.u,title:x.t}))});$('.empty',s).hidden=!!saved.length}

/* cards */
function head(p){var h=el('h3'),a=el('a');split(a,p.title);a.href=path(p.url);h.appendChild(a);return h}
function meta(p){var m=el('span','meta');if(seen&&p.pub>seen)m.appendChild(el('span','new','New'));
  if(p.cat)m.appendChild(el('b',null,p.cat.name));if(p.date)m.appendChild(D.createTextNode((p.cat?' \u00b7 ':'')+p.date));return m}
function card(p){var i=pic(p),d=el('article','card ok'+(i?'':' txt')+' c-'+(p.cat?p.cat.id:'cleaning'));
  if(i)d.appendChild(i);d.appendChild(saveBtn(p));d.appendChild(head(p));d.appendChild(meta(p));return d}
function li(p){var i=pic(p),d=el('article','li'+(i?' p':'')),b=el('div'),m=el('span','meta',p.date);
  if(i)d.appendChild(i);b.appendChild(head(p));if(seen&&p.pub>seen)m.insertBefore(el('span','new','New'),m.firstChild);b.appendChild(m);d.appendChild(b);return d}

/* posts known when the theme was built; newer posts come from the feed */
var B=__POSTS__,K={};
B=B.map(function(x){return {url:x[0],title:x[1],img:x[2].replace(/^~/,PG+'brand/photos/'),cat:byId(x[3]),pub:+new Date(x[4]+'T12:00:00Z'),date:day(x[4]+'T12:00:00Z'),labels:x[5],dir:x[6],fit:x[7],at:x[8],credit:x[9]}}).filter(function(p){return p.at<Date.now()});
B.forEach(function(p){K[p.url]=p});
function parse(j){return (j.feed.entry||[]).map(function(e){
  var u=(e.link||[]).filter(function(l){return l.rel==='alternate'})[0],t=e.media$thumbnail&&e.media$thumbnail.url||'',m=t.match(/posts\/([\w-]+)\/images/);
  return {url:path(u?u.href:''),title:e.title.$t,labels:(e.category||[]).map(function(c){return c.term}),img:'',dir:m?m[1]:'',pub:+new Date(e.published.$t),date:day(e.published.$t)}})}
function load(cb){
  var s,n=[];try{s=JSON.parse(sessionStorage.getItem('vp-new'))}catch(e){}
  function done(l){l=l.filter(function(p){return !K[p.url]});l.forEach(function(p){p.cat=catOf(p.labels)});cb(l.concat(B).sort(function(a,b){return b.pub-a.pub}))}
  if(s&&Date.now()-s.t<9e5)return done(s.p);
  done([]);
  (function page(i){fetch('/feeds/posts/summary?alt=json&max-results=25&start-index='+i).then(function(r){return r.json()}).then(function(j){
    var l=parse(j),f=l.filter(function(p){return !K[p.url]});n=n.concat(f);
    if(l.length&&f.length===l.length&&i<200)return page(i+l.length);
    try{sessionStorage.setItem('vp-new',JSON.stringify({t:Date.now(),p:n}))}catch(e){}if(n.length)done(n)}).catch(function(){if(n.length)done(n)})})(1)}

/* server-made cards: search, label pages, the first six on the home page */
function dress(){$$('.card[data-pub]').forEach(function(d){
  var a=$('h3 a',d),k=K[path(a.href)],c=catOf(labs(d)),t=d.getAttribute('data-t')||a.textContent.trim(),h=$('h3',d),b=$('.meta b',d);
  var x={url:a.href,title:t,cat:c,pub:+new Date(d.getAttribute('data-pub')),img:k?k.img:'',fit:k?k.fit:'',dir:k?k.dir:''},i=pic(x);
  d.setAttribute('data-t',t);$$('img,.sv',d).forEach(function(e){e.remove()});
  d.className='card'+(i?'':' txt')+' c-'+c.id;if(i)d.insertBefore(i,h);d.insertBefore(saveBtn(x),h);split(a,t);
  if(b)b.textContent=c.name;
  if(seen&&x.pub>seen&&!$('.new',d)){var m=$('.meta',d);m.insertBefore(el('span','new','New'),m.firstChild)}})}

/* highlight where the reader is */
var body=D.body,view=body.getAttribute('data-view'),here=path(location.href),FP='/p/follow-verdict-picks.html';
function mark(id){$$('.cats a').forEach(function(a){var on=a.getAttribute('data-c')===id;a.classList.toggle('on',on);
  if(on){a.setAttribute('aria-current','true');var u=a.closest('ul');u.scrollLeft=Math.max(0,a.offsetLeft-u.offsetLeft-40)}else a.removeAttribute('aria-current')})}
if(here==='/p/all-guides.html'){var hm=function(){mark(location.hash.slice(1))};hm();W.addEventListener('hashchange',hm)}
if(here==='/p/recall-check.html')mark('recall');
if(here==='/p/price-check.html')mark('price');

var post=$('.top>.wrap>.lb')&&$('.top'),pc,ttl;
if(post){pc=catOf(labs(post));mark(pc.id);ttl=$('h1',post).textContent.trim();
  post.classList.add('c-'+pc.id);$('.art').classList.add('c-'+pc.id);split($('h1',post),ttl);
  var cr=$('.crumb a.c');cr.textContent=pc.name;cr.href='/p/all-guides.html#'+pc.id;
  $('.byl').appendChild(saveBtn({url:location.pathname,title:ttl}))}

/* home */
var turn=Math.floor(Date.now()/864e5);
function home(P){
  /* featured: a different guide with a real photo each day, and on request */
  var fe=$('.fe .wrap'),ft=$('.fe-t'),fu='',pool=P.filter(function(p){return shot(p)&&shot(p).f!=='fit'&&p.cat.id!=='deals'});
  if(fe&&pool.length){
    var fl=$('.lead',fe);if(!fl){fl=el('a','lead');ft.appendChild(fl)}
    $$('.pic,.acts,.fm',fe).forEach(function(e){e.remove()});
    var fp=el('a','pic'),fm=el('span','meta fm'),ac=el('div','acts'),go=el('a','btn y','Read the guide'),nx=el('button','btn o','Show another');
    nx.type='button';fp.tabIndex=-1;fp.setAttribute('aria-hidden','true');ac.appendChild(go);ac.appendChild(nx);ft.appendChild(fm);ft.appendChild(ac);fe.insertBefore(fp,ft);
    var show=function(){var p=pool[turn%pool.length],i=pic(p);i.loading='eager';fp.textContent='';fp.appendChild(i);fp.href=fl.href=go.href=p.url;fl.textContent=p.title;fm.textContent=p.cat.name+' \u00b7 '+p.date;fu=p.url};
    show();nx.addEventListener('click',function(){turn+=pool.length%7?7:5;show()})}
  /* newest or most recently updated six, with one travel post at most */
  var g=$('main .grid[data-latest]'),tr=0;
  if(g){g.textContent='';P.filter(function(p){return p.url!==fu&&(p.cat.id!=='travel'||tr++<1)}).slice(0,6).forEach(function(p){g.appendChild(card(p))})}
  $$('.rowsec[data-c]').forEach(function(s){var l=P.filter(function(p){return p.cat.id===s.getAttribute('data-c')});
    $$('.li',s).forEach(function(e){e.remove()});l.slice(0,4).forEach(function(p){s.appendChild(li(p))});
    if(l.length)$('.sec-h a',s).textContent='All '+l.length;s.hidden=!l.length});
  [['deals',3,'.grid'],['travel',9,'.rail']].forEach(function(z){
    var s=$('[data-band='+z[0]+']'),l=P.filter(function(p){return p.cat.id===z[0]});if(!s||!l.length)return;
    if(z[0]==='travel')l=l.filter(shot);
    s.hidden=false;var g=$(z[2],s);g.textContent='';l.slice(0,z[1]).forEach(function(p){g.appendChild(card(p))})})}
/* below and beside an article */
function related(P){
  var L=labs(post),l=P.filter(function(p){return p.cat.id===pc.id&&p.url!==here}),sd=$('.side .rel'),m=$('.more .grid');
  l.forEach(function(p){p.s=p.labels.filter(function(x){return L.indexOf(x)>-1&&x!=='Amazon Finds'&&x!=='Best Sellers'}).length});
  l.sort(function(a,b){return b.s-a.s||b.pub-a.pub});
  $$('.relname').forEach(function(e){e.textContent='More in '+pc.name});
  $$('.li',sd).forEach(function(e){e.remove()});m.textContent='';
  l.slice(0,4).forEach(function(p){sd.appendChild(li(p));m.appendChild(card(p))});
  if(l.length){$('.more').hidden=false;sd.hidden=false}}
/* the All Guides page */
function guides(P){
  C.forEach(function(c){var t=D.getElementById(c.id),g=t&&$('.grid',t);if(!g)return;g.textContent='';P.forEach(function(p){if(p.cat.id===c.id)g.appendChild(card(p))})});
  $$('#guides .quick a').forEach(function(a){a.classList.add('c-'+a.getAttribute('href').slice(1))});
  if(!guides.ran&&location.hash.length>1){var h=D.getElementById(location.hash.slice(1));if(h)h.scrollIntoView()}guides.ran=1}
/* inside articles and pages: show a post's own cover or thumbnail only when it is a real photo */
function real(){$$('.post-body img').forEach(function(i){
  if(i.closest('.card,.li'))return;
  var m=i.src.match(/posts\/([\w-]+)\/images\/(cover|thumb|pin)/);if(!m)return;
  var ok=m[2]!=='pin'&&RC['posts/'+m[1]]&&!$('.top .ph'),w=i.parentNode;i.classList.toggle('real',!!ok);
  while(w&&!w.classList.contains('post-body')&&!w.textContent.trim()&&w.querySelectorAll('img,svg,iframe,video').length===1){w.hidden=!ok;w=w.parentNode}})}
/* article header: the real photo beside the headline */
function face(){if(!post)return;var k=K[here];if(!k)return;
  /* runs again when a newer list of covers arrives: picture and credit always change together */
  var x=shot(k),o=$('.ph',post),key=x&&x.s+'|'+x.c;if(o){if(o.getAttribute('data-k')===key)return;o.remove();post.classList.remove('has')}
  var i=pic(k);if(!i)return;i.loading='eager';i.alt=ttl.split(/[:?]/)[0];
  var f=el('figure','ph'+(x.f==='fit'?' w':''));f.setAttribute('data-k',key);f.appendChild(i);if(x.c)f.appendChild(el('figcaption',null,x.c));
  i.addEventListener('error',function(){f.remove();post.classList.remove('has')});
  post.classList.add('has');$('.wrap',post).appendChild(f)}
function go(){face();real();dress();count();
  var isH=$('.rows[data-home]'),isG=$('#guides[data-static]');
  if(isH||post||isG)load(function(P){if(isH)home(P);if(post)related(P);if(isG)guides(P)})}
W.addEventListener('hashchange',count);

/* follow: panel from any Follow button, box after every article, one quiet reminder */
var dlg=$('#fl');
/* Google favorites answers "no results" for this blog (checked 2026-12-31), so its buttons are taken out of posts and the follow page */
$$('a[href*="google.com/preferences/"]').forEach(function(a){var p=a.closest('p');if(!p)return;var q1=p.previousElementSibling,h=q1&&q1.previousElementSibling;
  if(h&&h.tagName==='H3'&&/favorites/i.test(h.textContent)){h.remove();q1.remove()}p.remove()});
function ways(){return $('.ways',dlg).cloneNode(true)}
function openF(){var b=$('.fl-bar');if(b)b.remove();dlg.showModal()}
D.addEventListener('click',function(e){var t=e.target;if(!t.closest)return;
  var w=t.closest('[data-way]');
  if(w){put('vp-followed',1);var b=$('.fl-bar');if(b)b.remove();if(W.gtag)W.gtag('event','follow_click',{method:w.getAttribute('data-way')});
    if(w.getAttribute('data-way')==='rss'&&navigator.clipboard){e.preventDefault();var d=$('span span',w);navigator.clipboard.writeText(w.href).then(function(){d.textContent='Copied. Now paste it into your reader'},function(){location.href=w.href})}return}
  if(t.closest('[data-follow]')&&dlg.showModal&&!e.ctrlKey&&!e.metaKey){e.preventDefault();openF();return}
  if(t===dlg||t.closest('#fl .fl-x'))dlg.close()});
function fcard(title,text){var c=el('section','fl-card');c.id='follow';c.appendChild(el('h2',null,title));c.appendChild(el('p',null,text));c.appendChild(ways());return c}
if(post){var old=$('.post-body .vp-follow'),fc=fcard('Get the next '+pc.name+' guide','Free. Pick the place you already look.');
  if(old)old.replaceWith(fc);else $('.more').before(fc)}
else if(view==='page'){var pb=$('.post-body');if(here===FP)pb.insertBefore(ways(),pb.firstChild);
  else if(here==='/p/recall-check.html')pb.appendChild(fcard('Hear about the next recall','We update this page every Saturday.'));
  else if(here==='/p/price-check.html')pb.appendChild(fcard('Know when a price turns good','We update these calls every Saturday.'))}
function nudge(text){
  if(get('vp-followed',0)||$('.fl-bar')||dlg.open||here===FP||Date.now()-get('vp-nudge',0)<12096e5)return;
  put('vp-nudge',Date.now());
  var b=el('div','fl-bar'),a=el('a','fl-btn','Follow'),x=el('button','fl-x','\u00d7');b.setAttribute('role','status');
  a.href=FP;a.setAttribute('data-follow','1');x.type='button';x.setAttribute('aria-label','Close');
  x.addEventListener('click',function(){b.remove()});b.appendChild(el('span',null,text));b.appendChild(a);b.appendChild(x);
  /* stay above an AdSense anchor ad */
  var ad=$('ins.adsbygoogle[data-anchor-status="displayed"]');if(ad){var r=ad.getBoundingClientRect();if(r.bottom>=innerHeight-4)b.style.bottom=(innerHeight-r.top+10)+'px'}
  body.appendChild(b)}
if(post){var onS=function(){var p=$('.post-body').getBoundingClientRect(),f=$('.fl-card').getBoundingClientRect();
  if(innerHeight-p.top>p.height*.45&&f.top>innerHeight){W.removeEventListener('scroll',onS);nudge('Useful so far? Follow for the next '+pc.name+' guide.')}};
  W.addEventListener('scroll',onS,{passive:true})}

/* the search icon opens a search row under the header */
$('.hd-find').addEventListener('click',function(e){var s=$('.hd-s');e.preventDefault();s.hidden=!s.hidden;if(!s.hidden)$('input',s).focus()});
var q=$('.srch input[data-q]');if(q)q.value=q.getAttribute('data-q');

/* start with the covers known when the theme was built, then look for newer ones.
   GitHub Pages serves media only, so the list is read from the public repository itself */
go();
(function(){var c;try{c=JSON.parse(sessionStorage.getItem('vp-rc'))}catch(e){}
  function use(d){if(d&&Object.keys(d).length&&JSON.stringify(d)!==JSON.stringify(RC)){RC=d;go()}}
  if(c&&Date.now()-c.t<9e5)return use(c.d);
  fetch('https://raw.githubusercontent.com/actsb/claudefold/claude/sharp-lovelace-n7vhzq/brand/real-covers.json').then(function(r){return r.ok?r.json():{}}).then(function(j){
    try{sessionStorage.setItem('vp-rc',JSON.stringify({t:Date.now(),d:j.covers}))}catch(e){}use(j.covers)}).catch(function(){})})();
})();
