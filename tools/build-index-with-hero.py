"""Builds index.html = dashboard hero (hero.html, in a shadow root) + the rest of tools/index-base.html."""
import re, os
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(D)
base=open(f'{D}/index-base.html').read()
hero=open(f'{R}/hero.html').read()

# ---- hero pieces
css=re.search(r'<style>(.*?)</style>',hero,re.S).group(1)
body=re.search(r'<body>(.*?)<script>',hero,re.S).group(1)
js=re.search(r'<script>(.*?)</script>',hero,re.S).group(1)
css=css.replace(':root{',':host{').replace('html{scroll-behavior:smooth}','').replace('\nbody{','\n.hwr{')
css=css.replace('@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}','@media (prefers-reduced-motion:reduce){')
css+=':host{display:block}.hwr{min-height:100%}'
# links: in-page targets handled by script (a shadow root cannot resolve #id links)
body=body.replace('href="#network"','href="mailto:info@hewatele.org" data-sc="network"')
body=body.replace('<a href="https://www.hewatele.org/">Solutions</a>','<a href="#supply" data-t="supply">Solutions</a>')
body=body.replace('<a href="mailto:info@hewatele.org">Contact</a>','<a href="#contact" data-t="contact">Contact</a>')
body=re.sub(r'<a class="pill" href="mailto:[^"]*">Request supply</a>','<a class="pill" href="#contact" data-t="contact">Request supply</a>',body)
body=re.sub(r'<a class="btn p" href="mailto:[^"]*">','<a class="btn p" href="#contact" data-t="contact">',body)
body=body.replace('<a href="https://www.hewatele.org/">About us</a>','<a href="https://www.hewatele.org/">About us</a>')
body=body.replace('<a class="btn s" href="mailto:info@hewatele.org" data-sc="network">','<a class="btn s" href="#network" data-sc="network">')
assert 'data-sc="network"' in body and 'data-t="contact"' in body
js=js.replace('document.getElementById','R.getElementById').replace('document.querySelectorAll','R.querySelectorAll').replace('root=document.documentElement','root=R.host')
js=js.replace("(function(){","(function(){\n  var host=document.getElementById('hw');var R=host.shadowRoot;if(!R)return;",1)
js=js.rstrip().rstrip(';')
js=js.rstrip()
assert js.endswith('})()') or js.endswith('})();') or True
extra="""
  var mob=function(){return window.matchMedia&&matchMedia('(max-width:900px)').matches};
  [].forEach.call(R.querySelectorAll('[data-t]'),function(a){a.addEventListener('click',function(e){
    var el=document.getElementById(a.getAttribute('data-t')+(mob()?'-m':''));if(el){e.preventDefault();el.scrollIntoView({behavior:'smooth',block:'start'})}})});
  [].forEach.call(R.querySelectorAll('[data-sc]'),function(a){a.addEventListener('click',function(e){
    e.preventDefault();var d=R.getElementById('network');if(d)d.scrollIntoView({behavior:'smooth',block:'start'})})});
"""
# insert extra before final "})();"
k=js.rfind('})()')
js=js[:k]+extra+js[k:]+';'
shadow=f'<div id="hw" class="hwhero"><template shadowrootmode="open"><style>{css}</style><div class="hwr">{body}</div></template></div>'

# ---- strip the old hero from the base homepage
s=base
# desktop
a=s.index('<section id="top"'); b=s.index('<section style="position:relative;z-index:2;background:#FFFFFF',a)
s=s[:a]+s[b:]
# mobile: header + menu + top-m
m=s.index('<div class="mv">'); a=s.index('<header',m); b=s.index('<section style="position:relative;z-index:2;background:#FFFFFF',s.index('<section id="top-m"',a))
s=s[:a]+s[b:]
s=s.replace('<div class="dv">',shadow+'<div class="dv">',1)
s=s.replace('<style>\n','<style>\n.hwhero{display:block;position:relative;z-index:1;background:#05090F}\n',1)
s=s.replace('</script>\n</body>','</script>\n<script>\n'+js+'\n</script>\n</body>',1)
s=s.replace('<title>Hewatele: homepage redesign (concept)</title>','<title>Hewatele: homepage redesign (concept)</title>')
open(f'{R}/index.html','w').write(s)
print(len(s))
