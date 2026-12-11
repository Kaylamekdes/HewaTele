import re
t=open('/home/claude/hwbuild/hero2.tpl.html').read()
svg=open('/home/claude/hwbuild/map2.svg').read()
css=re.search(r'<style>(.*?)</style>',t,re.S).group(1)
js=re.search(r'<script>(.*?)</script>',t,re.S).group(1)
d0=t.index('<div class="dash"'); d1=t.index('</section>')
dash=t[d0:d1].rstrip()
for _ in range(2):  # drop grid and wrap closers
    dash=dash[:dash.rindex('</div>')].rstrip()
dash=dash.replace('{{SVG}}',svg)
extra='''
.hero{background:var(--bg)}
.glow{position:absolute;left:50%;top:250px;width:2000px;height:1150px;transform:translateX(-50%);pointer-events:none;
 background:radial-gradient(closest-side,rgba(90,185,250,.95),rgba(40,140,235,.65) 28%,rgba(20,90,190,.30) 55%,rgba(10,50,130,.10) 78%,transparent 100%);filter:blur(4px)}
.glow2{position:absolute;left:0;right:0;top:0;height:560px;pointer-events:none;background:linear-gradient(180deg,var(--bg) 40%,transparent)}
header.top{display:grid;grid-template-columns:1fr auto 1fr}
header.top .tools{display:flex;align-items:center;gap:18px;justify-content:flex-end}
.pill{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:10px;background:#fff;color:#0A1424;font-size:14.5px;font-weight:600;transition:transform .2s,box-shadow .2s}
.pill:hover{transform:translateY(-1px);box-shadow:0 10px 30px -10px rgba(111,208,242,.8)}
.center{position:relative;text-align:center;padding:64px 0 0}
.center .eyebrow{justify-content:center}
.center .eyebrow::before{display:none}
.center h1{font-size:clamp(40px,5.4vw,76px);max-width:960px;margin:22px auto 22px}
.center .lead{margin:0 auto 34px;max-width:580px;font-size:19px}
.center .ctas{justify-content:center;align-items:center}
.btn.p{background:#fff;color:#0A1424;border-color:#fff;box-shadow:0 0 0 6px rgba(255,255,255,.12),0 10px 40px -10px rgba(111,208,242,.7)}
.btn.p:hover{background:#EAF6FD}
.btn.s{border:0;color:#D7E6F5;padding:0 12px;min-height:54px}
.btn.s::after{content:"\\2192";margin-left:10px}
.btn.s:hover{background:transparent;color:#fff}
.center .note{margin:26px auto 0;border:0;padding:0;max-width:560px;text-align:center;color:#9FB2CB}
.partners{position:relative;margin:64px auto 56px;display:flex;flex-direction:column;align-items:center;gap:16px}
.partners small{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:rgba(214,230,246,.55)}
.partners ul{list-style:none;margin:0;padding:0 56px;display:flex;flex-wrap:wrap;justify-content:center;gap:12px 44px;
 -webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.partners li{font-size:19px;font-weight:600;letter-spacing:-.01em;color:rgba(235,245,255,.62);white-space:nowrap}
.bezel{position:relative;max-width:1180px;margin:0 auto 96px;padding:10px;border-radius:32px;border:1px solid rgba(255,255,255,.26);
 background:linear-gradient(180deg,rgba(255,255,255,.12),rgba(255,255,255,.04));box-shadow:0 70px 140px -50px rgba(0,0,0,.8),0 0 0 1px rgba(0,0,0,.3)}
.bezel .dash{border-radius:24px}
#map{overflow:visible;max-height:640px}
.mapbox{overflow:hidden}
@media (max-width:1100px){header.top{grid-template-columns:1fr auto}.center{padding-top:40px}}
@media (max-width:640px){
  .glow{top:520px;width:1000px;height:700px}
  .tools .tel{display:none}
  .pill{min-height:40px;padding:0 14px;font-size:14px}
  .center{padding-top:28px}
  .center h1{font-size:38px}
  .center .lead{font-size:17px}
  .center .ctas .btn.p{width:100%}
  .partners{margin:44px auto 40px}.partners ul{gap:10px 26px}.partners li{font-size:16px}
  .bezel{padding:6px;border-radius:24px;margin-bottom:56px}.bezel .dash{border-radius:19px}
}
'''
html='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hewatele: hero concept, supply access</title>
<meta name="description" content="Concept for a proposed Hewatele homepage hero by TheCompany.design. A design proposal, not a live system.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Newsreader:opsz,wght@6..72,400;6..72,500&display=swap" rel="stylesheet">
<style>%s%s</style>
</head>
<body>
<section class="hero" aria-labelledby="h">
<div class="glow" aria-hidden="true"></div>
<div class="wrap">
  <header class="top">
    <a class="brand" href="#" aria-label="Hewatele home"><i></i>Hewatele</a>
    <nav class="main" aria-label="Main">
      <a href="https://www.hewatele.org/">About us</a><a href="#network">Network</a><a href="https://www.hewatele.org/">Solutions</a><a href="https://www.hewatele.org/index.php/media-centre/news">Media centre</a><a href="mailto:info@hewatele.org">Contact</a>
    </nav>
    <div class="tools"><a class="tel" href="tel:+254796968267">Sales +254 796 968 267</a><a class="pill" href="mailto:info@hewatele.org?subject=Oxygen%%20supply%%20enquiry">Request supply</a></div>
  </header>
  <div class="center">
    <div class="eyebrow">Medical oxygen, within reach</div>
    <h1 id="h">Oxygen is essential. <em>Access to it shouldn't be complicated.</em></h1>
    <p class="lead">Reliable medical oxygen solutions and infrastructure to support healthcare facilities across the region.</p>
    <div class="ctas">
      <a class="btn p" href="mailto:info@hewatele.org?subject=Oxygen%%20supply%%20enquiry">Request Oxygen Supply</a>
      <a class="btn s" href="#network">Explore Our Network</a>
    </div>
    <p class="note">Concept preview. The dashboard below is a design proposal for a supply access experience on Hewatele's website. It is not a live system, and it shows no live supply or operational data.</p>
    <div class="partners">
      <small>Partners listed on hewatele.org</small>
      <ul><li>Ministry of Health</li><li>WHO</li><li>Unitaid</li><li>MedAccess</li><li>Grand Challenges Canada</li></ul>
    </div>
  </div>
  <div class="bezel">
    %s
  </div>
</div>
</section>
<script>%s</script>
</body>
</html>
'''%(css,extra,dash,js)
open('/home/claude/hewatele/hero.html','w').write(html)
print(len(html))
