"""index.html = dashboard hero (hero.html, shadow root) + redesigned sections (tools/sections.tpl.html)."""
import re, os, json, math
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(D)
hero=open(f'{R}/hero.html').read(); tpl=open(f'{D}/sections.tpl.html').read()
g=json.load(open(f'{D}/kenya-geo.json')); P=g['pts']

# ---------- hero (shadow root) ----------
css=re.search(r'<style>(.*?)</style>',hero,re.S).group(1)
body=re.search(r'<body>(.*?)<script>',hero,re.S).group(1)
js=re.search(r'<script>(.*?)</script>',hero,re.S).group(1)
css=css.replace(':root{',':host{').replace('html{scroll-behavior:smooth}','').replace('\nbody{','\n.hwr{')
css=css.replace('@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}','@media (prefers-reduced-motion:reduce){')+':host{display:block}.hwr{min-height:100%}'
body=body.replace('href="#network"','href="#network" data-sc="network"')
body=body.replace('<a href="https://www.hewatele.org/">About us</a>','<a href="#about" data-t="about">About us</a>')
body=body.replace('<a href="https://www.hewatele.org/">Solutions</a>','<a href="#supply" data-t="supply">Solutions</a>')
body=body.replace('<a href="mailto:info@hewatele.org">Contact</a>','<a href="#contact" data-t="contact">Contact</a>')
body=re.sub(r'<a class="pill" href="mailto:[^"]*">Request supply</a>','<a class="pill" href="#contact" data-t="contact">Request supply</a>',body)
body=re.sub(r'<a class="btn p" href="mailto:[^"]*">','<a class="btn p" href="#contact" data-t="contact">',body)
assert 'data-sc="network"' in body and 'data-t="contact"' in body and 'data-t="about"' in body
js=js.replace('document.getElementById','R.getElementById').replace('document.querySelectorAll','R.querySelectorAll').replace('root=document.documentElement','root=R.host')
js=js.replace("(function(){","(function(){\n  var host=document.getElementById('hw');var R=host.shadowRoot;if(!R)return;",1).rstrip().rstrip(';')
extra="""
  [].forEach.call(R.querySelectorAll('[data-t]'),function(a){a.addEventListener('click',function(e){
    var el=document.getElementById(a.getAttribute('data-t'));if(el){e.preventDefault();el.scrollIntoView({behavior:'smooth',block:'start'})}})});
  /* desktop: dashboard leans back slightly, then tilts forward and straightens as it scrolls into view */
  (function(){
    var bz=R.querySelector('.bezel');if(!bz)return;
    var mq=matchMedia('(min-width: 901px)'),rm=matchMedia('(prefers-reduced-motion: reduce)'),MAX=4,cur=null,tgt=0,run=false;
    bz.style.transformOrigin='50% 100%';
    function ease(t){return t*t*(3-2*t)}   /* smoothstep: gentle at both ends */
    function target(){var r=bz.getBoundingClientRect(),vh=innerHeight;var t=(vh*.98-r.top)/(vh*.62);return ease(Math.max(0,Math.min(1,t)))}
    function paint(p){bz.style.transform=p>=.9995?'none':'perspective(1500px) rotateX('+((1-p)*MAX).toFixed(3)+'deg) scale('+(.97+.03*p).toFixed(5)+')'}
    function frame(){
      cur+=(tgt-cur)*.085;                    /* glide toward the scroll position */
      if(Math.abs(tgt-cur)<.0006){cur=tgt;run=false}
      paint(cur);if(run)requestAnimationFrame(frame)
    }
    function upd(){
      if(!mq.matches||rm.matches){bz.style.transform='';run=false;return}
      tgt=target();if(cur===null){cur=tgt;paint(cur);return}
      if(!run){run=true;requestAnimationFrame(frame)}
    }
    addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);
    if(mq.addEventListener){mq.addEventListener('change',upd);rm.addEventListener('change',upd)}
    upd();
  })();
  /* mobile menu: the nav pill grows into a menu card (spring), veil dims the page, closes on link / veil / Esc / resize */
  (function(){
    var bar=R.getElementById('bar'),bu=R.getElementById('burger'),veil=R.querySelector('.veil'),root=document.documentElement;
    if(!bar||!bu)return;
    function set(o){
      bar.classList.toggle('open',o);veil.classList.toggle('on',o);
      bu.setAttribute('aria-expanded',o?'true':'false');bu.setAttribute('aria-label',o?'Close menu':'Open menu');
      root.style.overflow=o?'hidden':'';
    }
    bu.addEventListener('click',function(){set(!bar.classList.contains('open'))});
    veil.addEventListener('click',function(){set(false)});
    [].forEach.call(R.querySelectorAll('.mnav a,.mpill'),function(a){a.addEventListener('click',function(){set(false)})});
    addEventListener('keydown',function(e){if(e.key==='Escape')set(false)});
    matchMedia('(min-width: 1181px)').addEventListener('change',function(m){if(m.matches)set(false)});
  })();
  [].forEach.call(R.querySelectorAll('[data-sc]'),function(a){a.addEventListener('click',function(e){
    e.preventDefault();var d=R.getElementById('network');if(d)d.scrollIntoView({behavior:'smooth',block:'start'})})});
"""
k=js.rfind('})()'); js=js[:k]+extra+js[k:]+';'
shadow=f'<div id="hw" class="hwhero"><template shadowrootmode="open"><style>{css}</style><div class="hwr">{body}</div></template></div>'

# ---------- impact map ----------
nb=''.join(f'<path d="{d}" fill="rgba(255,255,255,.02)" stroke="rgba(255,255,255,.07)" stroke-width="1"/>' for d in (g['nb'].values() if isinstance(g['nb'],dict) else g['nb']))
def mk(name,cls,label,dx,dy,anchor='start'):
    x,y=P[name]; 
    return (f'<circle class="mpr" cx="{x}" cy="{y}" r="7" stroke="currentColor" style="color:var(--{ {"o":"o","gg":"g","yy":"y"}[cls] })"/>'
            f'<circle class="mk {cls}" cx="{x}" cy="{y}" r="4.5"/>'
            f'<text class="mpl" x="{x+dx}" y="{y+dy}" text-anchor="{anchor}">{label}</text>')
marks=mk('Bungoma','gg','Bungoma',-12,-14,'start')+mk('Nakuru','gg','Nakuru',-14,-14,'end')+mk('Nairobi','o','Nairobi · head office',14,30,'start')+mk('Tatu City','yy','Tatu City',14,-12,'start')
link=''.join(f'' for _ in [0])
path=f'M{P["Bungoma"][0]},{P["Bungoma"][1]} Q150,330 {P["Nakuru"][0]},{P["Nakuru"][1]} T{P["Tatu City"][0]},{P["Tatu City"][1]}'
mapsvg=(f'<svg class="map" viewBox="40 262 320 230" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Kenya outline with Bungoma, Nakuru, Tatu City and Nairobi marked">'
  f'<defs><pattern id="dg" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1" fill="rgba(255,255,255,.07)"/></pattern>'
  f'<linearGradient id="kg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="rgba(21,170,226,.20)"/><stop offset="1" stop-color="rgba(160,56,144,.14)"/></linearGradient></defs>'
  f'<rect x="-200" y="-200" width="1000" height="1200" fill="url(#dg)"/>{nb}'
  f'<path d="{g["kenya"]}" fill="url(#kg)" stroke="rgba(111,208,242,.55)" stroke-width="1.2" stroke-linejoin="round"/>'
  f'<path d="{path}" fill="none" stroke="rgba(111,208,242,.45)" stroke-width="1.4" stroke-dasharray="3 6"/>{marks}</svg>')

# ---------- partners ----------
names=['CPHD','UBS Optimus Foundation','Ministry of Health','Grand Challenges Canada','Finnfund','SEFFDF','AMREF','Clinton Health','KEMSA','MedAccess','Unitaid','WHO','WHO Somalia','AfricInvest']
def chips(lst,dup=True):
    h=''.join(f'<span class="chip">{n}</span>' for n in lst)
    return h+h.replace('class="chip"','class="chip" aria-hidden="true"')
A=chips(names[:7]); B=chips(names[7:])

# ---------- isometric plant illustration ----------
C30,S30=math.cos(math.pi/6),0.5
ox,oy=300,330
def pr(x,y,z): return (ox+(x-y)*C30*1.0, oy+(x+y)*S30-z)
def poly(pts,fill,stroke='rgba(255,255,255,.14)'): return '<polygon points="%s" fill="%s" stroke="%s" stroke-width="1"/>'%(' '.join('%.1f,%.1f'%p for p in pts),fill,stroke)
def box(x,y,z,w,d,h,top,left,right):
    return (poly([pr(x,y,z+h),pr(x+w,y,z+h),pr(x+w,y+d,z+h),pr(x,y+d,z+h)],top)+
            poly([pr(x,y+d,z),pr(x+w,y+d,z),pr(x+w,y+d,z+h),pr(x,y+d,z+h)],left)+
            poly([pr(x+w,y,z),pr(x+w,y+d,z),pr(x+w,y+d,z+h),pr(x+w,y,z+h)],right))
def cyl(cx,cy,r,h,top,side):
    px,py=pr(cx,cy,0); rx=r*C30*1.25; ry=r*0.62
    return (f'<path d="M{px-rx:.1f},{py:.1f}v{-h}a{rx:.1f},{ry:.1f} 0 0 1 {2*rx:.1f},0v{h}a{rx:.1f},{ry:.1f} 0 0 1 {-2*rx:.1f},0z" fill="{side}" stroke="rgba(255,255,255,.16)"/>'
            f'<ellipse cx="{px:.1f}" cy="{py-h:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{top}" stroke="rgba(255,255,255,.22)"/>')
pl=[]
pl.append(poly([pr(-40,-40,0),pr(300,-40,0),pr(300,260,0),pr(-40,260,0)],'rgba(21,170,226,.07)','rgba(111,208,242,.28)'))
pl.append(poly([pr(-10,-10,0),pr(270,-10,0),pr(270,230,0),pr(-10,230,0)],'rgba(255,255,255,.025)','rgba(255,255,255,.1)'))
pl.append(box(10,150,0,120,70,62,'#15324f','#0c1d31','#0f2742'))   # plant hall
pl.append(box(150,150,0,100,70,38,'#1a3b5c','#0c1d31','#0f2742'))   # utilities
for (x,y) in [(60,40),(120,40),(180,40)]:                              # storage tanks
    pl.append(cyl(x,y,22,100,'#7fd8f6','#1c5f84'))
pl.append(cyl(230,70,16,70,'#7fd8f6','#1c5f84'))
pl.append(box(18,158,62,34,18,22,'#A03890','#6d2561','#832d75'))       # accent block
# pipes
pl.append('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" fill="none" stroke="#6FD0F2" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 7"/>'%(*pr(60,40,0),*pr(60,150,30),*pr(60,190,30)))
pl.append('<path d="M%.1f,%.1f L%.1f,%.1f" fill="none" stroke="#6FD0F2" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 7"/>'%(*pr(180,40,0),*pr(180,150,30)))
# glow
plant=('<svg viewBox="40 150 530 440" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Illustration of an oxygen plant: storage tanks, a production hall and utilities"><defs><radialGradient id="pg" cx=".5" cy=".6" r=".4"><stop offset="0" stop-color="rgba(21,170,226,.35)"/><stop offset="1" stop-color="rgba(21,170,226,0)"/></radialGradient></defs>'
       '<rect x="0" y="0" width="600" height="600" fill="url(#pg)"/><g transform="translate(0,30)">'+''.join(pl)+'</g></svg>')

PL=''.join(f'<li><small>{i+1:02d}</small><b>{n}</b></li>' for i,n in enumerate(names))
def pm(lst):
    h=''.join(f'<span>{n}</span>' for n in lst); return h+h.replace('<span>','<span aria-hidden="true">')
sections=tpl.replace('{{PM_A}}',pm(names[:7])).replace('{{PM_B}}',pm(names[7:])).replace('{{PARTNERS}}',PL).replace('{{MAP}}',mapsvg).replace('{{CHIPS_A}}',A).replace('{{CHIPS_B}}',B).replace('{{PLANT}}',plant)

HEAD='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hewatele: homepage redesign (concept)</title>
<meta name="description" content="Concept redesign of the Hewatele homepage by TheCompany.design. Not the live Hewatele site.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Newsreader:opsz,wght@6..72,400;6..72,500&display=swap" rel="stylesheet">
<style>

html{scroll-behavior:smooth;background:#05090F}
body{margin:0;background:#05090F}
.hwhero{display:block;position:relative;z-index:100;background:#05090F}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style>
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
'''
page=HEAD+shadow+'\n'+sections+'\n<script>\n'+js+'\n</script>\n</body>\n</html>'
open(f'{R}/index.html','w').write(page); print(len(page))
