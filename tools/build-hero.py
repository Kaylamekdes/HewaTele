import json
g=json.load(open('/home/claude/geo/geo.json'))
W,H=g['W'],g['H']; P=g['pts']
nb=''.join('<path d="%s"/>'%v for k,v in g['nb'].items() if v)
def pt(n): return P[n]
N,T,K,B=pt('Nairobi'),pt('Tatu City'),pt('Nakuru'),pt('Bungoma')
# graticule every 2 degrees: scale ~61.9 px/deg; derive from points (lon 36.8219->N.x ; lat -1.2921 -> N.y)
sx=(N[0]-B[0])/(36.8219-34.5606); sy=(B[1]-N[1])/(0.5635+1.2921)
grat=''
for lon in range(34,43,2):
    x=N[0]+(lon-36.8219)*sx; grat+='<line x1="%.1f" y1="0" x2="%.1f" y2="%d"/>'%(x,x,H)
for lat in range(-4,6,2):
    y=N[1]-(lat+1.2921)*sy; grat+='<line x1="0" y1="%.1f" x2="%d" y2="%.1f"/>'%(y,W,y)
def link(a,b,i): return '<path class="lk" style="--d:%ss" d="M%.1f %.1f L%.1f %.1f"/>'%(i*0.4,a[0],a[1],b[0],b[1])
links=link(B,K,0)+link(K,N,1)+link(N,T,2)
def mk(id_,p,label,role,dx,dy,anchor='start'):
    return ('<g class="mk" tabindex="0" role="button" data-name="%s" data-role="%s" aria-label="%s, %s">'
      '<circle class="hit" cx="%.1f" cy="%.1f" r="22"/><circle class="ring" cx="%.1f" cy="%.1f" r="7" style="--d:%ss"/>'
      '<circle class="dot" cx="%.1f" cy="%.1f" r="5.5"/>'
      '<text class="lb" x="%.1f" y="%.1f" text-anchor="%s">%s</text></g>')%(label,role,label,role,p[0],p[1],p[0],p[1],id_*0.5,p[0],p[1],p[0]+dx,p[1]+dy,anchor,label)
marks=(mk(0,B,'Bungoma','PSA oxygen plant',14,5)+mk(1,K,'Nakuru','PSA oxygen plant',14,5)
      +mk(2,N,'Nairobi','Head office, Upperhill',-14,22,'end')+mk(3,T,'Tatu City','Manufacturing site',14,-9))
svg='''<svg id="map" viewBox="0 0 %d %d" role="img" aria-label="Map of Kenya showing four sites named by Hewatele: Nairobi, Tatu City, Nakuru and Bungoma" preserveAspectRatio="xMidYMin meet">
<defs><radialGradient id="glow" cx="40%%" cy="60%%" r="70%%"><stop offset="0" stop-color="#15AAE2" stop-opacity=".16"/><stop offset="1" stop-color="#15AAE2" stop-opacity="0"/></radialGradient>
<clipPath id="kc"><path d="%s"/></clipPath></defs>
<g class="grat">%s</g>
<g class="nb">%s</g>
<path class="ke" d="%s"/>
<rect width="%d" height="%d" fill="url(#glow)" clip-path="url(#kc)"/>
<g class="links">%s</g>
%s
</svg>'''%(W,H,g['kenya'],grat,nb,g['kenya'],W,H,links,marks)

html=open('/home/claude/hwbuild/hero.tpl.html').read().replace('{{SVG}}',svg)
open('/home/claude/hewatele/hero.html','w').write(html)
print(len(html))
