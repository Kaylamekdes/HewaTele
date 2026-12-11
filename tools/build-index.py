import re
R='/home/claude/hewatele/'
def load(f):
    s=open(R+'v2/'+f).read()
    css=re.search(r'<style>(.*?)</style>',s,re.S).group(1)
    body=s[s.index('</helmet>')+9:s.index('</x-dc>')]
    data=re.search(r'const data = (\[.*?\]);',s,re.S).group(1)
    return css,body.strip(),data
cssD,D,dataD=load('Desktop2.dc.html')
cssM,M,dataM=load('Mobile2.dc.html')
assert dataD==dataM
import json
items=json.loads(dataD)

def expand_for(html):
    m=re.search(r'<sc-for[^>]*>(.*?)</sc-for>',html,re.S)
    tpl=m.group(1); out=''
    for i,x in enumerate(items):
        t=tpl
        op=(i==0)
        t=t.replace('onClick="{{item.toggle}}"','class="tg" data-i="%d"'%i)
        t=t.replace('aria-expanded="{{item.isOpen}}"','aria-expanded="%s"'%('true' if op else 'false'))
        t=t.replace('{{item.n}}',x['n']).replace('{{item.t}}',x['t'])
        t=t.replace('{{item.sign}}','<b class="sg" style="font-weight:inherit">%s</b>'%('−' if op else '+'))
        t=t.replace('<p style="{{item.bodyStyle}}">{{item.d}}</p>','<p class="bd" data-i="%d">%s</p>'%(i,x['d']))
        t=t.replace('{{item.d}}',x['d'])
        assert '{{' not in t,t
        out+=t
    return html[:m.start()]+out+html[m.end():]

D=expand_for(D); M=expand_for(M)
# mobile menu
M=re.sub(r'<sc-if[^>]*>(<nav.*?</nav>)</sc-if>',r'<div id="mnav" hidden>\1</div>',M,flags=re.S)
M=M.replace('onClick="{{toggleMenu}}"','id="mbtn"').replace('aria-expanded="{{menu}}"','aria-expanded="false"')
assert '{{' not in M and '{{' not in D
# desktop: add contact id to form section
k='background:#A03890;border-radius:48px 48px 0 0;margin-top:-48px'
assert D.count(k)==1
D=D.replace('<section style="position:relative;z-index:2;'+k,'<section id="contact" style="position:relative;z-index:2;'+k) if '<section style="position:relative;z-index:2;'+k in D else None
assert D and 'id="contact"' in D, 'contact id'
# mobile ids -> -m
for a in ['top','supply','contact']:
    M=M.replace('id="%s"'%a,'id="%s-m"'%a).replace('href="#%s"'%a,'href="#%s-m"'%a)
M=M.replace('href="#solutions"','href="#supply-m"')
D=D.replace('href="#solutions"','href="#supply"')
for n in range(1,7):
    D=D.replace('id="f%d"'%n,'id="f%d-d"'%n).replace('for="f%d"'%n,'for="f%d-d"'%n)
    M=M.replace('id="f%d"'%n,'id="f%d-m"'%n).replace('for="f%d"'%n,'for="f%d-m"'%n)
names={1:'Name',2:'Organisation or facility',3:'Phone or email',4:'Town or county',5:'Need',6:'More details'}
def forms(h,sfx):
    for n,l in names.items():
        h=re.sub(r'(<(?:input|select|textarea) id="f%d-%s")'%(n,sfx),r'\1 name="%s"'%l,h)
    h=h.replace('<form style="display:flex;flex-direction:column;gap:16px" onsubmit="return false">','<form class="rq" style="display:flex;flex-direction:column;gap:16px">')
    h=h.replace('<button type="button" style="min-height:52px','<button type="submit" style="min-height:52px')
    # note under button
    h=re.sub(r'(Send request</button>)(</form>)',r'\1<p style="margin:0;font-size:14px;color:#F1E3EE">This opens your email app with the details filled in, addressed to info@hewatele.org.</p>\2',h)
    return h
D=forms(D,'d'); M=forms(M,'m')
M=re.sub(r'width:390px;background:#0F0A1E','width:100%;background:#0F0A1E',M,1)
assert 'width:390px' not in M[:400]

css=cssD+"""
html{scroll-behavior:smooth}
.mv{display:none}
@media (max-width:900px){.dv{display:none}.mv{display:block}html{scroll-padding-top:64px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
button.tg .sg{font-weight:inherit}
form.rq>div{flex:0 0 auto!important}
.mv figure{flex:0 0 auto!important}
"""
js="""
(function(){
  function acc(root){
    var tg=root.querySelectorAll('button.tg'), bd=root.querySelectorAll('p.bd');
    function render(open){
      tg.forEach(function(b,i){var o=(i===open);b.setAttribute('aria-expanded',o?'true':'false');b.querySelector('.sg').textContent=o?'\\u2212':'+'});
      bd.forEach(function(p,i){p.style.cssText=(i===open)?'display:block;margin:0;padding:0 0 '+(root.classList.contains('mv')?'24px 52px':'32px 88px')+';font-size:'+(root.classList.contains('mv')?'16px':'18px')+';line-height:1.65;color:#D9D3E6;max-width:720px':'display:none'});
    }
    var cur=0; render(cur);
    tg.forEach(function(b,i){b.addEventListener('click',function(){cur=(cur===i)?-1:i;render(cur)})});
  }
  document.querySelectorAll('.dv,.mv').forEach(acc);
  var mb=document.getElementById('mbtn'), mn=document.getElementById('mnav');
  if(mb&&mn){
    mb.addEventListener('click',function(){var o=mn.hasAttribute('hidden');if(o)mn.removeAttribute('hidden');else mn.setAttribute('hidden','');mb.setAttribute('aria-expanded',o?'true':'false')});
    mn.addEventListener('click',function(e){if(e.target.closest('a')){mn.setAttribute('hidden','');mb.setAttribute('aria-expanded','false')}});
  }
  document.querySelectorAll('form.rq').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var lines=[];
      Array.prototype.forEach.call(f.elements,function(el){if(el.name&&el.value.trim())lines.push(el.name+': '+el.value.trim())});
      window.location.href='mailto:info@hewatele.org?subject='+encodeURIComponent('Supply request')+'&body='+encodeURIComponent(lines.join('\\n'));
    });
  });
})();
"""
html='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hewatele: homepage redesign (concept)</title>
<meta name="description" content="Concept redesign of the Hewatele homepage by TheCompany.design. Not the live Hewatele site.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Newsreader:opsz,wght@6..72,400;6..72,500&display=swap" rel="stylesheet">
<style>
%s
</style>
</head>
<body>
<div class="dv">%s</div>
<div class="mv">%s</div>
<script>%s</script>
</body>
</html>
''' % (css,D,M,js)
open(R+'index.html','w').write(html)
print(len(html))
