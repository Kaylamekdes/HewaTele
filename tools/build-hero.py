import json
g=json.load(open('/home/claude/geo/geo.json'))
W,H=g['W'],g['H']; P=g['pts']
nb=''.join('<path d="%s"/>'%v for k,v in g['nb'].items() if v)
N,T,K,B=P['Nairobi'],P['Tatu City'],P['Nakuru'],P['Bungoma']
sx=(N[0]-B[0])/(36.8219-34.5606); sy=(B[1]-N[1])/(0.5635+1.2921)
grat=''
for lon in range(34,43,2):
    x=N[0]+(lon-36.8219)*sx; grat+='<line x1="%.1f" y1="0" x2="%.1f" y2="%d"/>'%(x,x,H)
for lat in range(-4,6,2):
    y=N[1]-(lat+1.2921)*sy; grat+='<line x1="0" y1="%.1f" x2="%d" y2="%.1f"/>'%(y,W,y)

def cube(x,y,s,cls):
    w=s; h=s*.5; z=s*.95
    top='%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f'%(x,y-z-h,x+w,y-z,x,y-z+h,x-w,y-z)
    lf='%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f'%(x-w,y-z,x,y-z+h,x,y+h,x-w,y)
    rt='%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f'%(x+w,y-z,x,y-z+h,x,y+h,x+w,y)
    return '<g class="cube %s"><polygon class="cl" points="%s"/><polygon class="cr" points="%s"/><polygon class="ct" points="%s"/></g>'%(cls,lf,rt,top)
def glow(x,y,r,d):
    return '<ellipse class="gl" cx="%.1f" cy="%.1f" rx="%d" ry="%d" style="--d:%ss"/>'%(x,y+2,r,r*.5,d)
def callout(x,y,w,name,role,ax,ay,bx,by):
    return ('<path class="cn" d="M%.1f %.1f L%.1f %.1f"/><g class="co" transform="translate(%d %d)"><rect width="%d" height="56" rx="12"/>'
            '<text class="n" x="14" y="24">%s</text><text class="r" x="14" y="44">%s</text></g>')%(ax,ay,bx,by,x,y,w,name,role)
def mk(name,role,body):
    return '<g class="mk" tabindex="0" role="button" data-name="%s" data-role="%s" aria-label="%s: %s">%s</g>'%(name,role,name,role,body)

links=''.join('<path class="lk" style="--d:%ss" d="M%.1f %.1f L%.1f %.1f"/>'%(i*.45,a[0],a[1],b[0],b[1]) for i,(a,b) in enumerate([(B,K),(K,N)]))
m1=mk('Bungoma','PSA oxygen plant',glow(*B,26,0)+cube(B[0],B[1],13,'')+callout(14,222,170,'Bungoma','PSA oxygen plant',70,278,B[0]-2,B[1]-28))
m2=mk('Nakuru','PSA oxygen plant',glow(*K,26,.6)+cube(K[0],K[1],13,'')+callout(236,296,170,'Nakuru','PSA oxygen plant',236,324,K[0]+12,K[1]-18))
cx,cy=(N[0]+T[0])/2,(N[1]+T[1])/2
m3=mk('Nairobi and Tatu City','Head office (Upperhill) and the Tatu City manufacturing site',
      glow(cx,cy,32,1.2)+cube(N[0]-4,N[1]+3,10,'')+cube(T[0]+3,T[1]-1,10,'hi')
      +'<g class="bdg"><circle cx="%.1f" cy="%.1f" r="13"/><text x="%.1f" y="%.1f">2</text></g>'%(cx+22,cy-34,cx+22,cy-29)
      +callout(288,440,236,'Nairobi + Tatu City','Head office · Manufacturing site',288,468,cx+12,cy+2))
svg='''<svg id="map" viewBox="0 0 %d %d" role="img" aria-label="Map of Kenya with four sites named by Hewatele: Bungoma, Nakuru, Nairobi and Tatu City" preserveAspectRatio="xMidYMin meet">
<defs>
<pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="rgba(140,190,230,.16)"/></pattern>
<radialGradient id="g1"><stop offset="0" stop-color="#15AAE2" stop-opacity=".55"/><stop offset="1" stop-color="#15AAE2" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="#C45AB6" stop-opacity=".6"/><stop offset="1" stop-color="#C45AB6" stop-opacity="0"/></radialGradient>
<clipPath id="kc"><path d="%s"/></clipPath>
</defs>
<g id="zg"><g class="grat">%s</g><g class="nb">%s</g>
<path class="ke" d="%s"/><rect width="%d" height="%d" fill="url(#dots)" clip-path="url(#kc)"/>
<g class="links">%s</g>
%s%s%s</g></svg>'''%(W,H,g['kenya'],grat,nb,g['kenya'],W,H,links,m1,m2,m3)
open('/home/claude/hwbuild/map2.svg','w').write(svg)
tpl=open('/home/claude/hwbuild/hero2.tpl.html').read().replace('{{SVG}}',svg)
open('/home/claude/hewatele/hero.html','w').write(tpl)
print(len(tpl))
