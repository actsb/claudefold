(function(){
var C=__CATS__,D=document,W=window;
function $(s,r){return (r||D).querySelector(s)}
function $$(s,r){return [].slice.call((r||D).querySelectorAll(s))}
function labs(e){return $$('.lb i',e).map(function(i){return i.textContent.trim()})}
function get(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}}
function put(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function path(u){return String(u||'').replace(/^https?:\/\/[^\/]+/,'').split(/[?#]/)[0]}
/* first match wins: sale and gift posts, then travel, then the product categories in this order */
var ORDER=['travel','deals','car','kitchen','cleaning','pets','comfort','tech'];
function catOf(labels){
  for(var i=0;i<ORDER.length;i++){for(var j=0;j<C.length;j++){if(C[j].id===ORDER[i]){
    for(var k=0;k<labels.length;k++)if(C[j].labels.indexOf(labels[k])>-1)return C[j]}}}
  return C.filter(function(c){return c.id==='tech'})[0]}
function el(t,cls,txt){var e=D.createElement(t);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
function day(s){var d=new Date(s);return isNaN(d)?'':d.toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric',timeZone:'America/New_York'})}
function pic(p,small){if(!p.img)return el('span','ph');var i=el('img');i.src=small&&p.sm||p.img;i.alt='';i.width=1200;i.height=630;i.loading='lazy';i.decoding='async';return i}
var seen=get('vp-seen',0),saved=get('vp-saved',[]);
if(!get('vp-now',0)||Date.now()-get('vp-now',0)>18e5){seen=get('vp-now',0);put('vp-seen',seen)}
put('vp-now',Date.now());
function isSaved(u){return saved.some(function(s){return s.u===path(u)})}
function saveBtn(p){var b=el('button','sv');b.type='button';
  function paint(){var on=isSaved(p.url);b.setAttribute('aria-pressed',on);b.textContent=on?'Saved':'Save';b.setAttribute('aria-label',(on?'Remove from saved: ':'Save for later: ')+p.title)}
  b.addEventListener('click',function(){var u=path(p.url);
    if(isSaved(u))saved=saved.filter(function(s){return s.u!==u});else saved.unshift({u:u,t:p.title,i:p.img||''});
    saved=saved.slice(0,40);put('vp-saved',saved);paint();count()});
  paint();return b}
function count(){$$('.hd-saved').forEach(function(a){a.textContent='Saved'+(saved.length?' ('+saved.length+')':'')});
  var s=$('#saved');if(s){s.hidden=!saved.length&&location.hash!=='#saved';var g=$('.grid',s);g.textContent='';
    saved.forEach(function(x){g.appendChild(card({url:x.u,title:x.t,img:x.i}))});$('.empty',s).hidden=!!saved.length}}
function head(p){var h=el('h3'),a=el('a',null,p.title);a.href=path(p.url);h.appendChild(a);return h}
function meta(p){var m=el('span','meta');if(seen&&p.pub>seen)m.appendChild(el('span','new','New'));
  if(p.cat)m.appendChild(el('b',null,p.cat.name));if(p.date)m.appendChild(D.createTextNode((p.cat?' \u00b7 ':'')+p.date));return m}
function card(p){var d=el('article','card');d.appendChild(pic(p));d.appendChild(saveBtn(p));d.appendChild(head(p));d.appendChild(meta(p));return d}
function li(p){var d=el('article','li'),b=el('div');d.appendChild(pic(p,1));b.appendChild(head(p));var m=el('span','meta',p.date);if(seen&&p.pub>seen)m.insertBefore(el('span','new','New'),m.firstChild);b.appendChild(m);d.appendChild(b);return d}
function byId(id){return C.filter(function(c){return c.id===id})[0]}
/* posts known when the theme was built: [path, title, cover, category, date, labels]; newer posts come from the feed */
var B=__POSTS__,K={};
B=B.map(function(x){var p={url:x[0],title:x[1],img:x[2].replace(/^~/,'__PAGES__posts/'),cat:byId(x[3]),pub:+new Date(x[4]+'T12:00:00Z'),date:day(x[4]+'T12:00:00Z'),labels:x[5]};p.sm=x[6]?p.img.replace('cover.jpg','thumb.jpg'):'';K[p.url]=p;return p});
function thumb(u){
  var y=u.match(/\/vi\/([\w-]+)\//);if(y)return 'https://i.ytimg.com/vi/'+y[1]+'/hqdefault.jpg';
  return u.replace(/\/s\d+(-[a-z0-9-]+)?\//,'/w640-h336-c/').replace(/=s\d+[^&]*$/,'=w640-h336-c')}
function parse(j){return (j.feed.entry||[]).map(function(e){
  var u=(e.link||[]).filter(function(l){return l.rel==='alternate'})[0],L=(e.category||[]).map(function(c){return c.term});
  return {url:path(u?u.href:''),title:e.title.$t,labels:L,img:thumb(e.media$thumbnail&&e.media$thumbnail.url||''),pub:+new Date(e.published.$t),date:day(e.published.$t)}})}
function load(cb){
  var s;try{s=JSON.parse(sessionStorage.getItem('vp-new'))}catch(e){}
  function done(n){n=n.filter(function(p){return !K[p.url]});n.forEach(function(p){p.cat=catOf(p.labels)});cb(n.concat(B).sort(function(a,b){return b.pub-a.pub}))}
  if(s&&Date.now()-s.t<9e5)return done(s.p);
  cb(B.slice());
  var n=[];
  (function page(i){fetch('/feeds/posts/summary?alt=json&max-results=25&start-index='+i).then(function(r){return r.json()}).then(function(j){
    var l=parse(j),f=l.filter(function(p){return !K[p.url]});n=n.concat(f);
    if(l.length&&f.length===l.length&&i<200)return page(i+l.length);
    try{sessionStorage.setItem('vp-new',JSON.stringify({t:Date.now(),p:n}))}catch(e){}done(n)}).catch(function(){done(n)})})(1)}
/* highlight where the reader is */
function mark(id){$$('.cats a').forEach(function(a){var on=a.getAttribute('data-c')===id;a.classList.toggle('on',on);if(on)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})}
var body=D.body,view=body.getAttribute('data-view');
if(path(location.href)==='/p/all-guides.html'){var hm=function(){mark(location.hash.slice(1))};hm();W.addEventListener('hashchange',hm)}
if(path(location.href)==='/p/recall-check.html')mark('recall');
if(path(location.href)==='/p/price-check.html')mark('price');
/* the featured guide is not repeated under Latest; six cards stay */
var f0=$('.lead'),lc=$$('main .grid>.card[data-pub]');if(f0&&lc.length>6){var dup=lc.filter(function(c){return path($('h3 a',c).href)===path(f0.href)})[0]||lc[lc.length-1];dup.remove()}
/* server-made cards: add category name, save button */
$$('.card[data-pub]').forEach(function(d){var a=$('h3 a',d),i=$('img',d),L=labs(d),c=catOf(L),b=$('.meta b',d);
  var k=K[path(a.href)];if(k&&k.img){if(!i){i=el('img');i.alt='';var h=$('.ph',d);if(h)h.replaceWith(i)}i.src=k.img}
  if(b)b.textContent=c.name;var t=+new Date(d.getAttribute('data-pub'));if(seen&&t>seen)$('.meta',d).insertBefore(el('span','new','New'),$('.meta',d).firstChild);
  d.insertBefore(saveBtn({url:a.href,title:a.textContent,img:i?i.src:''}),d.firstChild)});
count();W.addEventListener('hashchange',count);
var ld=$('.lead');if(ld){var lk=K[path(ld.href)],lm=$('img',ld);if(lk&&lk.img){if(!lm){lm=el('img');lm.alt='';ld.insertBefore(lm,ld.firstChild)}lm.src=lk.img}}
var post=$('.art>.lb')&&$('.art'),pc;
if(post){pc=catOf(labs(post));mark(pc.id);
  var cr=$('.crumb a.c');cr.textContent=pc.name;cr.href='/p/all-guides.html#'+pc.id;
  var im=$('meta[property="og:image"]'),kp=K[path(location.href)];
  $('.byl').appendChild(saveBtn({url:location.pathname,title:$('.art h1').textContent.trim(),img:kp?kp.img:im?im.content:''}))}
if($('.rows[data-home]')||post||$('#guides[data-static]')){load(function(P){
  if($('.rows[data-home]')){
    /* newest or most recently updated six, with one travel post at most */
    var g6=$('main .grid[data-latest]'),tr=0,fu=f0?path(f0.href):'';
    if(g6){var six=P.filter(function(p){return p.url!==fu&&(p.cat.id!=='travel'||tr++<1)}).slice(0,6);g6.textContent='';six.forEach(function(p){g6.appendChild(card(p))})}
    $$('.rowsec[data-c]').forEach(function(s){var id=s.getAttribute('data-c'),l=P.filter(function(p){return p.cat.id===id});
      $$('.li',s).forEach(function(e){e.remove()});l.slice(0,4).forEach(function(p){s.appendChild(li(p))});var a=$('.sec-h a',s);if(l.length)a.textContent='All '+l.length;s.hidden=!l.length})}
  if(post){var here=path(location.href),same=P.filter(function(p){return p.cat.id===pc.id&&path(p.url)!==here});
    var L=labs(post);
    same.forEach(function(p){p.s=p.labels.filter(function(x){return L.indexOf(x)>-1&&x!=='Amazon Finds'&&x!=='Best Sellers'}).length});
    same.sort(function(a,b){return b.s-a.s||b.pub-a.pub});
    var sd=$('.side .rel'),m=$('.more .grid');
    $$('.relname').forEach(function(e){e.textContent='More in '+pc.name});
    $$('.li',sd).forEach(function(e){e.remove()});m.textContent='';
    same.slice(0,4).forEach(function(p){sd.appendChild(li(p))});
    same.slice(0,4).forEach(function(p){m.appendChild(card(p))});
    if(same.length){$('.more').hidden=false;sd.hidden=false}}
  var g=$('#guides[data-static]');
  if(g){var have={};$$('h3 a',g).forEach(function(a){have[path(a.href)]=1});
    P.slice().reverse().forEach(function(p){if(have[path(p.url)])return;var t=$('#'+p.cat.id+' .grid',g);if(t)t.insertBefore(card(p),t.firstChild)})}
})}
var q=$('.srch input[data-q]');if(q)q.value=q.getAttribute('data-q');
})();
