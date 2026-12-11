import json, math, random, re
g=json.load(open('/home/claude/geo/geo.json')); P=g['pts']
B,K,N,T=P['Bungoma'],P['Nakuru'],P['Nairobi'],P['Tatu City']
random.seed(11)

# ---------- map ----------
def cube(x,y,s,top,left,right,extra=''):
    w=s;h=s*.5;z=s*.95
    t='%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f'%(x,y-z-h,x+w,y-z,x,y-z+h,x-w,y-z)
    l='%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f'%(x-w,y-z,x,y-z+h,x,y+h,x-w,y)
    r='%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f'%(x+w,y-z,x,y-z+h,x,y+h,x+w,y)
    return '<g class="cb %s"><polygon fill="%s" points="%s"/><polygon fill="%s" points="%s"/><polygon fill="%s" points="%s"/></g>'%(extra,left,l,right,r,top,t)
roads=''
def walk(x,y,ang,n,step,jit):
    pts=[(x,y)]
    for _ in range(n):
        ang+=random.uniform(-jit,jit); x+=math.cos(ang)*step; y+=math.sin(ang)*step; pts.append((x,y))
    return pts
def smooth(pts):
    d='M%.1f %.1f'%pts[0]
    for i in range(1,len(pts)-1):
        mx=(pts[i][0]+pts[i+1][0])/2; my=(pts[i][1]+pts[i+1][1])/2
        d+=' Q%.1f %.1f %.1f %.1f'%(pts[i][0],pts[i][1],mx,my)
    return d
rd_a='';rd_b=''
for i in range(34):
    x=random.uniform(-260,860); y=random.uniform(-60,720); a=random.uniform(0,math.pi)
    pts=walk(x,y,a,random.randint(8,16),random.uniform(34,52),.45)
    wdt=random.choice([3,4,5,6,8,10])
    d=smooth(pts); rd_a+='<path d="%s" stroke-width="%d"/>'%(d,wdt)
    if wdt>=6: rd_b+='<path d="%s" stroke-width="1"/>'%d
# straight grid streets
for i in range(14):
    x=random.uniform(-200,800); y=random.uniform(0,700); a=random.choice([0.35,0.38,1.9,1.95])
    ln=random.uniform(120,320)
    rd_a+='<path d="M%.1f %.1f l%.1f %.1f" stroke-width="2"/>'%(x,y,math.cos(a)*ln,math.sin(a)*ln)
river='<path d="M-260 140 C -120 250 40 180 130 300 S 330 520 420 640 S 560 720 640 760" stroke="#0a0a0b" stroke-width="22" fill="none"/>'
decor=''
sites=[B,K,N,T]
cands=[]
for i in range(70):
    x=random.uniform(-230,830); y=random.uniform(-20,700)
    if any(abs(x-s[0])<40 and abs(y-s[1])<44 for s in sites): continue
    cands.append((y,x,random.uniform(6,12)))
for y,x,s in sorted(cands):
    decor+=cube(x,y,s,'#1d1d1f','#141415','#0f0f10')

def curve(a,b,bend):
    mx=(a[0]+b[0])/2; my=(a[1]+b[1])/2
    dx=b[0]-a[0]; dy=b[1]-a[1]
    return 'M%.1f %.1f C %.1f %.1f %.1f %.1f %.1f %.1f'%(a[0],a[1],a[0]+dx*.35,a[1]+dy*.1+bend,a[0]+dx*.65,b[1]-dy*.1-bend,b[0],b[1])
r1=curve(B,K,-26); r2=curve(K,N,24); r3=curve(N,T,-8); r4=curve(K,T,30)
def route(d,grad,i):
    return ('<path class="rg" d="%s" stroke="url(#%s)" stroke-width="7"/><path class="rl" id="rt%d" d="%s" stroke="url(#%s)" stroke-width="2.2"/>')%(d,grad,i,d,grad)
routes=route(r1,'gG',1)+route(r2,'gY',2)+route(r4,'gG',4)+route(r3,'gY',3)
pulses=''.join('<circle class="pls" r="3.2"><animateMotion dur="%ss" repeatCount="indefinite" begin="%ss"><mpath href="#rt%d"/></animateMotion></circle>'%(d,b,i) for d,b,i in [(5,0,1),(6,1.5,2),(5.5,.7,4)])

def card(x,y,w,title,sub,icon):
    return ('<g class="co" transform="translate(%d %d)"><rect width="%d" height="50" rx="11"/><text class="n" x="14" y="22">%s</text><text class="r" x="14" y="39">%s</text>'
            '<circle class="ic" cx="%d" cy="25" r="14"/>%s</g>')%(x,y,w,title,sub,w-26,icon)
o2='<g transform="translate(%d 25)" fill="none" stroke="#9aa" stroke-width="1.6" stroke-linecap="round"><path d="M-5 3a4 4 0 1 1 4-5M2 -4h4M2 4h4"/></g>'
pin='<g transform="translate(%d 25)" fill="none" stroke="#C9CCD3" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M0 7C-5 1 -6 -1 -6 -3a6 6 0 0 1 12 0c0 2-1 4-6 10z"/><circle cx="0" cy="-3" r="2"/></g>'
def mk(name,role,body):
    return '<g class="mk" tabindex="0" role="button" data-name="%s" data-role="%s" aria-label="%s: %s">%s</g>'%(name,role,name,role,body)
W_=158
m_b=mk('Bungoma','PSA oxygen plant','<ellipse class="gl gr" cx="%.1f" cy="%.1f" rx="30" ry="15"/>'%(B[0],B[1]+2)+cube(B[0],B[1],12,'#7BE8A4','#3DBE72','#25955A')
   +'<path class="cn" d="M%.1f %.1f L%.1f %.1f"/>'%(B[0]-6,B[1]-24,B[0]-30,B[1]-62)+card(int(B[0]-104),int(B[1]-112),W_,'Bungoma','PSA oxygen plant',pin%(W_-26)))
m_k=mk('Nakuru','PSA oxygen plant','<ellipse class="gl gr" cx="%.1f" cy="%.1f" rx="30" ry="15"/>'%(K[0],K[1]+2)+cube(K[0],K[1],12,'#7BE8A4','#3DBE72','#25955A')
   +'<path class="cn" d="M%.1f %.1f L%.1f %.1f"/>'%(K[0]+8,K[1]-24,K[0]+40,K[1]-60)+card(int(K[0]+30),int(K[1]-112),W_,'Nakuru','PSA oxygen plant',pin%(W_-26)))
m_t=mk('Tatu City','Manufacturing site','<ellipse class="gl yl" cx="%.1f" cy="%.1f" rx="26" ry="13"/>'%(T[0],T[1]+2)+cube(T[0],T[1],10,'#FFD36A','#E7A91E','#B9810E')
   +'<path class="cn" d="M%.1f %.1f L%.1f %.1f"/>'%(T[0]+8,T[1]-20,T[0]+46,T[1]-36)+card(int(T[0]+44),int(T[1]-62),W_+14,'Tatu City','Manufacturing site',pin%(W_-12)))
m_n=mk('Nairobi','Head office, Upperhill','<ellipse class="gl or" cx="%.1f" cy="%.1f" rx="42" ry="21"/><ellipse class="rng" cx="%.1f" cy="%.1f" rx="30" ry="15"/>'%(N[0],N[1]+4,N[0],N[1]+4)
   +cube(N[0]-2,N[1]+2,17,'#FFA06A','#E4672A','#B94818')+cube(N[0]+12,N[1]+8,10,'#FFA06A','#E4672A','#B94818')
   +'<g class="lab" transform="translate(%.1f %.1f)"><rect x="-52" y="0" width="104" height="22" rx="7"/><text x="0" y="15" text-anchor="middle">Head office</text></g>'%(N[0],N[1]+30))
badge='<g class="bdg"><circle cx="%.1f" cy="%.1f" r="12"/><text x="%.1f" y="%.1f">2</text></g>'%((N[0]+T[0])/2+34,(N[1]+T[1])/2-4,(N[0]+T[0])/2+34,(N[1]+T[1])/2+1)
heat=''.join('<circle cx="%.1f" cy="%.1f" r="%d"/>'%(x,y,r) for (x,y),r in [(B,50),(K,60),(N,74),(T,46)])
mapsvg='''<svg id="map" viewBox="0 0 600 660" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Stylised map of Kenya with four sites named by Hewatele: Bungoma, Nakuru, Nairobi and Tatu City">
<defs>
<linearGradient id="gG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3DDC84"/><stop offset="1" stop-color="#8BE9A8"/></linearGradient>
<linearGradient id="gY" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F2B63D"/><stop offset="1" stop-color="#3DDC84"/></linearGradient>
<filter id="bl"><feGaussianBlur stdDeviation="5"/></filter><filter id="bl2"><feGaussianBlur stdDeviation="14"/></filter>
</defs>
<g id="zg"><rect x="-300" y="-100" width="1200" height="900" fill="#0a0a0b"/>
%s<g class="roads" fill="none" stroke="#161618" stroke-linecap="round">%s</g><g class="roads2" fill="none" stroke="#202023" stroke-linecap="round">%s</g>
<path class="kn" d="%s"/>
<g class="decor">%s</g>
<g class="heat" filter="url(#bl2)">%s</g>
<g class="routes" fill="none" stroke-linecap="round">%s</g>%s
%s%s%s%s%s</g></svg>'''%(river,rd_a,rd_b,g['kenya'],decor,heat,routes,pulses,m_b,m_k,m_t,m_n,badge)

# ---------- charts ----------
def series(seed,n=48):
    random.seed(seed); v=[]; 
    for i in range(n):
        base=.58+.1*math.sin(i/5)+random.uniform(-.06,.06)
        if i in (3,4): base=.2+random.uniform(0,.1)
        if i in (6,): base=.82
        if i in (33,34): base=.1
        if i==20: base=.88
        v.append(max(.05,min(.95,base)))
    return v
def poly(v,x0,x1,y0,y1):
    n=len(v); pts=[(x0+(x1-x0)*i/(n-1), y1-(y1-y0)*vv) for i,vv in enumerate(v)]
    return 'M'+' L'.join('%.1f %.1f'%p for p in pts), pts
cur,pc=poly(series(3),36,250,12,104); past,_=poly(series(8),36,250,12,104)
area=cur+' L250 104 L36 104 Z'
chart='''<svg viewBox="0 0 262 150" class="chart" role="img" aria-label="Sample line chart, current week versus past week">
<defs><linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3DDC84" stop-opacity=".28"/><stop offset="1" stop-color="#3DDC84" stop-opacity="0"/></linearGradient></defs>
<g class="ax"><text x="0" y="16">2.5k</text><text x="0" y="40">1.8k</text><text x="0" y="62">1.2K</text><text x="0" y="86">625</text><text x="0" y="108">0</text></g>
<g class="ax" text-anchor="middle"><text x="42" y="128">M</text><text x="78" y="128">T</text><text x="114" y="128">W</text><text x="150" y="128">T</text><text x="186" y="128">F</text><text x="222" y="128">S</text><text x="250" y="128">S</text></g>
<path d="%s" fill="url(#ar)"/><path d="%s" fill="none" stroke="#6b6b70" stroke-width="1.2"/><path d="%s" fill="none" stroke="#4BE38B" stroke-width="1.6"/>
<line x1="206" y1="8" x2="206" y2="108" stroke="#d9d9dc" stroke-width="1.2"/><path d="M202 112l4-6 4 6z" fill="#fff"/><text x="204" y="9" class="tp" text-anchor="end">63%%</text></svg>'''%(area,past,cur)
def arc(cx,cy,r,a0,a1):
    p=lambda a:(cx+r*math.cos(math.radians(a)),cy-r*math.sin(math.radians(a)))
    x0,y0=p(a0);x1,y1=p(a1); large=1 if abs(a0-a1)>180 else 0
    return 'M%.1f %.1f A%d %d 0 %d 1 %.1f %.1f'%(x0,y0,r,r,large,x1,y1)
gauge='''<svg viewBox="0 0 230 128" class="gauge" role="img" aria-label="Sample gauge, 64.32 percent"><path d="%s" stroke="#F06A6A" stroke-width="11" fill="none" stroke-linecap="round"/><path d="%s" stroke="#F2B63D" stroke-width="11" fill="none" stroke-linecap="round"/><path d="%s" stroke="#4a4a4e" stroke-width="3" fill="none" stroke-linecap="round"/>
<text x="115" y="84" text-anchor="middle" class="gv">64.32%%</text><text x="115" y="106" text-anchor="middle" class="gs">Requests: <tspan fill="#fff">1.3K</tspan> / 2.5K</text></svg>'''%(arc(115,110,86,182,122),arc(115,110,86,116,84),arc(115,110,86,78,-2))
def ring(p,label,col='#4BE38B'):
    c=2*math.pi*24; 
    return ('<div class="rg3"><small>%s</small><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="none" stroke="#2a2a2d" stroke-width="3"/><circle cx="32" cy="32" r="24" fill="none" stroke="%s" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="%.1f %.1f" transform="rotate(-90 32 32)"/>'
            '<text x="32" y="36" text-anchor="middle">%d<tspan class="pc"> %%</tspan></text></svg></div>')%(label,col,c*p/100,c,p)
rings=ring(7,'Hospitals')+ring(64,'Clinics')+ring(28,'In transit')

tpl=open('/home/claude/hwbuild/hero4.tpl.html').read()
tpl=tpl.replace('{{MAP}}',mapsvg).replace('{{CHART}}',chart).replace('{{GAUGE}}',gauge).replace('{{RINGS}}',rings)
open('/home/claude/hewatele/hero.html','w').write(tpl)
print(len(tpl))
