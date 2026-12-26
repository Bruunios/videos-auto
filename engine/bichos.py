"""Animais e carros redesenhados no traço dos nossos personagens (dez/2026).
Mesmos nomes, origem e tamanho dos antigos (dog, cow, car_p...), então servem de troca direta.
Extras opcionais p/ animar: t (tempo), run 0..1, expr normal|feliz|surpreso|fechado, look=(dx,dy), giro (rodas, graus)."""
__all__=["dog","cat","cow","fox","rabbit","mouse_mammal","chicken","fish","sperm_whale","turtle","shrimp","butterfly","trex","car_p","bus","flying_car","roda"]
import math, itertools
OL="#221c22"; _n=itertools.count(); sin,cos,pi=math.sin,math.cos,math.pi
def _id(): return f"bx{next(_n)}"
def _mix(a,b,k):
    f=lambda h:[int(h[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join(f'{round(x+(y-x)*k):02x}' for x,y in zip(f(a),f(b)))
esc=lambda c,k=.22:_mix(c,"#2a1838",k)
cla=lambda c,k=.35:_mix(c,"#ffffff",k)
def P_(d,f="none",w=6,c=OL,x=""): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def E_(x,y,a,b,f,w=6,c=OL,e=""): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" stroke="{c if w else "none"}" stroke-width="{w}" {e}/>'
def G_(b,x=0,y=0,s=1,rot=0,flip=False): return f'<g transform="translate({x},{y}) rotate({rot}) scale({-s if flip else s},{s})">{b}</g>'
def forma(d,f,dentro="",w=6):
    """forma com contorno por cima e detalhes recortados dentro"""
    i=_id(); return f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{f}"/><g clip-path="url(#{i})">{dentro}</g>'+P_(d,w=w)
def olhos(x,y,sp,r=15,iris="#4a7fbf",expr="normal",look=(0,0),w=5):
    o=""
    for s in (-1,1):
        X=x+s*sp
        if expr=="feliz": o+=P_(f"M{X-r},{y+4} Q{X},{y-r} {X+r},{y+4}",w=w+1)
        elif expr=="fechado": o+=P_(f"M{X-r},{y} Q{X},{y+r*.7:.0f} {X+r},{y}",w=w+1)
        else:
            k=.55 if expr=="surpreso" else .74
            a,b=X+look[0],y+1+look[1]
            o+=E_(X,y,r*.92,r*1.12,"#fff",w)+f'<circle cx="{a}" cy="{b}" r="{r*k:.1f}" fill="{iris}"/><circle cx="{a}" cy="{b}" r="{r*k*.58:.1f}" fill="{OL}"/><circle cx="{a-r*.26:.1f}" cy="{b-r*.34:.1f}" r="{r*.27:.1f}" fill="#fff"/><circle cx="{a+r*.26:.1f}" cy="{b+r*.32:.1f}" r="{r*.12:.1f}" fill="#fff"/>'
    return o
def boch(x,y,sp,r=11): return "".join(f'<ellipse cx="{x+s*sp}" cy="{y}" rx="{r}" ry="{r*.6:.1f}" fill="#f07a8a" opacity=".5"/>' for s in(-1,1))
def perna(x,y,l,c,ang=0,joelho=0,w=20,pata=None,pw=17):
    a,b=math.radians(ang),math.radians(ang+joelho); kx,ky=x-l*.5*sin(a),y+l*.5*cos(a); ex,ey=kx-l*.5*sin(b),ky+l*.5*cos(b)
    d=f"M{x},{y} L{kx:.1f},{ky:.1f} L{ex:.1f},{ey:.1f}"; r=(ang+joelho)*.6
    return P_(d,w=w+11)+P_(d,w=w,c=c)+f'<g transform="translate({ex:.1f},{ey:.1f}) rotate({r:.1f})">'+E_(5,3,pw,11,pata or c,5)+f'<path d="M7,5 v7 M14,4 v6" stroke="{OL}" stroke-width="2.6" stroke-linecap="round"/></g>'
def _passo(t,run,ph,f=3.4):
    a=2*pi*f*t+ph; return run*40*sin(a),run*28*(1+sin(a-1.2))
CORPO="M-94,4 C-100,-42 -58,-56 -8,-48 C30,-44 52,-62 82,-44 C104,-28 104,14 86,36 C70,54 22,46 -14,50 C-44,54 -72,58 -86,40 C-92,32 -93,18 -94,4 Z"
def quad(cor,barriga=None,cabeca="",det="",rabo="",t=0,run=0,pata=None,lp=46,pescoco="",w=20):
    b=barriga or cla(cor,.45); o=rabo
    for x,ph in ((-46,2.6),(52,.5)): a,k=_passo(t,run,ph); o+=perna(x,38,lp,esc(cor,.26),a,k,w,esc(pata or cor,.2))
    o+=forma(CORPO,cor,f'<ellipse cx="4" cy="62" rx="84" ry="30" fill="{b}"/>'+det+f'<path d="M-110,24 Q0,64 120,16 V80 H-110 Z" fill="#2a1838" opacity=".13"/><path d="M-70,-40 Q-20,-56 30,-42" stroke="#fff" stroke-width="9" opacity=".3" fill="none" stroke-linecap="round"/>')
    for x,ph in ((-68,0),(74,3.1)): a,k=_passo(t,run,ph); o+=perna(x,36,lp+6,cor,a,k,w,pata or cor)
    hb=4*sin(2*pi*1.7*t) if t else 0
    return o+pescoco+f'<g transform="translate(0,{hb:.1f})">{cabeca}</g>'
def _coleira(c="#e5383b"): return P_("M46,-30 Q78,2 118,-20",w=20)+P_("M46,-30 Q78,2 118,-20",w=11,c=c)+E_(86,-2,10,10,"#f2c94c",4)
# ---------------------------------------------------------------- cachorro
def dog(x,y,s=1.0,cor="#d9954a",tipo="caramelo",expr="normal",t=0,run=0,look=(0,0),flip=False,rot=0,coleira="#e5383b"):
    if tipo=="malhado": cor="#f6efe4"
    if tipo=="preto": cor="#4a4452"
    m=cla(cor,.62) if tipo!="malhado" else "#ffffff"; or_="#a8683a" if tipo=="malhado" else esc(cor,.3)
    wag=26*sin(2*pi*4*t) if t else 0; e1=8*sin(2*pi*3.4*t) if t else 0
    rabo=f'<g transform="rotate({wag:.1f} -86 -20)">'+forma("M-80,-34 C-112,-40 -128,-74 -112,-104 C-100,-112 -92,-100 -96,-86 C-100,-64 -84,-48 -70,-38 Z",cor,f'<circle cx="-108" cy="-104" r="22" fill="{m}"/>')+'</g>'
    det=(f'<ellipse cx="-40" cy="-34" rx="40" ry="30" fill="#a8683a"/><ellipse cx="34" cy="-52" rx="24" ry="20" fill="#a8683a"/>' if tipo=="malhado" else f'<ellipse cx="88" cy="16" rx="26" ry="40" fill="{m}"/>')
    H="M28,-86 C28,-132 62,-146 96,-146 C130,-146 164,-132 164,-86 C164,-46 134,-24 96,-24 C58,-24 28,-46 28,-86 Z"
    orelha=lambda f:forma("M30,-128 C10,-134 -8,-112 -8,-82 C-8,-58 8,-46 20,-54 C34,-64 32,-92 44,-116 Z",or_,'<path d="M-10,-60 Q12,-40 30,-60 V-30 H-20 Z" fill="#2a1838" opacity=".15"/>')
    cab=forma(H,cor,(f'<path d="M96,-150 C140,-150 170,-120 168,-78 C140,-70 112,-84 104,-110 Z" fill="#a8683a"/>' if tipo=="malhado" else f'<path d="M84,-150 Q96,-104 90,-80 H102 Q98,-110 110,-150 Z" fill="{m}" opacity=".9"/>')
        +f'<ellipse cx="96" cy="-46" rx="38" ry="28" fill="{m}"/><path d="M20,-52 Q96,-6 172,-52 V0 H20 Z" fill="#2a1838" opacity=".08"/><path d="M52,-134 Q70,-142 84,-142" stroke="#fff" stroke-width="8" opacity=".35" fill="none" stroke-linecap="round"/>')
    cab+=f'<g transform="rotate({e1:.1f} 34 -122)">{orelha(1)}</g><g transform="translate(192,0) scale(-1,1) rotate({-e1:.1f} 34 -122)">{orelha(1)}</g>'
    cab+=olhos(96,-86,31,17,"#7a4a26" if tipo!="malhado" else "#4a7fbf",expr,look)+P_("M54,-114 Q64,-120 74,-115 M118,-115 Q128,-120 138,-114",w=5)+boch(96,-60,46)
    cab+=(forma("M80,-46 Q96,-34 112,-46 Q114,-16 96,-14 Q78,-16 80,-46 Z","#8a2630",'<ellipse cx="96" cy="-16" rx="13" ry="14" fill="#f58a96"/>',5) if expr in("normal","feliz") else E_(96,-34,8,10,"#8a2630",5))
    cab+=P_("M96,-58 V-48 M72,-50 Q84,-38 96,-48 Q108,-38 120,-50",w=5)+f'<path d="M82,-70 Q96,-78 110,-70 Q108,-56 96,-54 Q84,-56 82,-70 Z" fill="{OL}"/><ellipse cx="91" cy="-68" rx="5" ry="3" fill="#fff" opacity=".75"/>'
    return G_(quad(cor,m,cab,det,rabo,t,run,"#ffffff" if tipo!="preto" else m,pescoco=_coleira(coleira)),x,y,s,rot,flip)
# ---------------------------------------------------------------- gato
def cat(x,y,s=1.0,cor="#f0933a",tipo="tigrado",expr="normal",t=0,run=0,look=(0,0),flip=False,rot=0,coleira="#3aa8c8"):
    if tipo=="preto": cor="#3c3848"
    if tipo=="cinza": cor="#a2a8b8"
    if tipo=="siames": cor="#f0e2cc"
    m=cla(cor,.62) if tipo!="preto" else "#5a5468"; li=esc(cor,.32); pt="#6a4a42" if tipo=="siames" else None
    w=10*sin(2*pi*1.1*t) if t else 0
    R=f"M-80,-22 C-122,-16 -142,-52 {-124+w*.6:.0f},-88 C{-112+w:.0f},-112 {-120+w:.0f},-136 {-146+w:.0f},-134"
    rabo=P_(R,w=31)+P_(R,w=20,c=pt or cor)+(P_(f"M{-126+w*.4:.0f},-58 h9 M{-124+w*.7:.0f},-88 l12,4 M{-119+w:.0f},-116 l10,-3",w=7,c=li) if tipo in("tigrado","cinza") else "")
    det="".join(f'<path d="M{a},-60 q10,22 0,42" stroke="{li}" stroke-width="11" fill="none" stroke-linecap="round"/>' for a in (-62,-34,-6,24)) if tipo in("tigrado","cinza") else ""
    H="M26,-84 C24,-124 56,-136 96,-136 C136,-136 168,-124 166,-84 C164,-44 132,-26 96,-26 C60,-26 28,-44 26,-84 Z"
    ore=forma("M30,-104 C22,-136 24,-164 34,-172 C52,-164 74,-146 82,-130 Z",pt or cor,'<path d="M40,-108 C36,-134 38,-148 42,-154 C54,-146 64,-136 70,-126 Z" fill="#f5a3ac"/>')
    cab=ore+f'<g transform="translate(192,0) scale(-1,1)">{ore}</g>'
    cab+=forma(H,cor,(f'<path d="M96,-140 v26 M74,-138 v18 M118,-138 v18" stroke="{li}" stroke-width="10" stroke-linecap="round"/><path d="M20,-78 h20 M22,-60 h16 M152,-78 h22 M154,-60 h18" stroke="{li}" stroke-width="8" stroke-linecap="round"/>' if tipo in("tigrado","cinza") else "")
        +(f'<ellipse cx="96" cy="-62" rx="52" ry="42" fill="{pt}" opacity=".75"/>' if pt else f'<ellipse cx="96" cy="-42" rx="34" ry="24" fill="{m}"/>')+'<path d="M20,-54 Q96,-8 172,-54 V0 H20 Z" fill="#2a1838" opacity=".08"/>')
    cab+=olhos(96,-80,33,19,{"preto":"#f2c94c","cinza":"#5ad07a","siames":"#5ab8f0"}.get(tipo,"#4fb06a"),expr,look)+boch(96,-52,50)
    cab+=f'<path d="M87,-60 h18 l-9,10 Z" fill="#f07a8a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'+P_("M96,-50 V-46 M80,-46 Q88,-36 96,-46 Q104,-36 112,-46",w=4.5)
    cab+=P_("M40,-56 L10,-62 M40,-48 L10,-46 M152,-56 L182,-62 M152,-48 L182,-46",w=3.4)
    return G_(quad(cor,m,cab,det,rabo,t,run,pt or (m if tipo!="preto" else "#ffffff"),pescoco=_coleira(coleira),w=17),x,y,s,rot,flip)
# ---------------------------------------------------------------- raposa, vaca, rato, coelho
def fox(x,y,s=1.0,sad=False,expr=None,t=0,run=0,look=(0,0),flip=False,rot=0):
    c="#ee7a30"; expr=expr or ("fechado" if sad else "normal"); w=12*sin(2*pi*1.3*t) if t else 0
    rabo=f'<g transform="rotate({w:.1f} -84 -10)">'+forma("M-76,-24 C-120,-10 -170,-40 -168,-96 C-166,-126 -150,-140 -142,-142 C-140,-120 -96,-104 -82,-74 C-74,-56 -66,-40 -64,-30 Z",c,'<path d="M-180,-86 L-164,-98 L-152,-84 L-140,-100 L-126,-90 L-110,-120 L-150,-160 L-190,-130 Z" fill="#fff4e4"/>')+'</g>'
    ore=forma("M34,-108 C24,-140 26,-170 34,-182 C56,-170 76,-150 86,-130 Z",c,'<path d="M20,-190 H60 L50,-156 H20 Z" fill="#3a2a30"/><path d="M46,-112 C42,-134 44,-146 46,-150 C56,-144 64,-136 70,-128 Z" fill="#ffdcc0"/>')
    H="M22,-92 C26,-126 58,-138 96,-138 C134,-138 166,-126 170,-92 C160,-66 124,-26 96,-24 C68,-26 32,-66 22,-92 Z"
    cab=ore+f'<g transform="translate(192,0) scale(-1,1)">{ore}</g>'+forma(H,c,'<path d="M14,-88 C44,-92 70,-84 96,-56 C122,-84 148,-92 178,-88 L150,-20 H40 Z" fill="#fff4e4"/>')
    cab+=olhos(96,-90,32,16,"#b87a1a",expr,look)+boch(96,-64,40)+f'<path d="M84,-46 Q96,-54 108,-46 Q106,-32 96,-30 Q86,-32 84,-46 Z" fill="{OL}"/>'+(P_("M82,-24 Q96,-34 110,-24",w=5) if sad else "")
    return G_(quad(c,"#fff4e4",cab,'<ellipse cx="90" cy="10" rx="28" ry="46" fill="#fff4e4"/>',rabo,t,run,"#3a2a30",w=16),x,y,s,rot,flip)
def cow(x,y,s=1.0,flip=False,expr="normal",t=0,run=0,look=(0,0),rot=0):
    c="#fbf6ee"; p="#3a3440"; w=14*sin(2*pi*1.2*t) if t else 0
    rabo=f'<g transform="rotate({w:.1f} -88 -26)">'+P_("M-88,-30 C-120,-20 -112,20 -116,44",w=15)+P_("M-88,-30 C-120,-20 -112,20 -116,44",w=6,c=c)+forma("M-124,38 q8,-6 16,0 q8,20 -8,34 q-16,-14 -8,-34 Z",p)+'</g>'
    det=f'<path d="M-90,-60 C-40,-70 -20,-30 -44,-12 C-60,2 -96,0 -100,-20 Z M10,-60 C44,-60 50,-20 30,-6 C10,4 -4,-20 0,-40 Z M-30,30 C-8,20 14,40 0,62 H-40 Z" fill="{p}"/>'
    ore=forma("M36,-104 C14,-124 -14,-116 -18,-102 C-12,-84 18,-80 38,-88 Z",p,'<path d="M30,-98 C14,-110 0,-108 -4,-102 C2,-92 18,-90 30,-94 Z" fill="#f5a3ac"/>')
    chi=forma("M58,-134 C44,-146 42,-166 50,-178 C60,-170 74,-160 80,-138 Z","#efe0b8")
    H="M32,-96 C30,-132 62,-142 96,-142 C130,-142 162,-132 160,-96 C158,-70 152,-28 96,-28 C40,-28 34,-70 32,-96 Z"
    cab="".join(chi+ore if k==0 else f'<g transform="translate(192,0) scale(-1,1)">{chi+ore}</g>' for k in(0,1))+forma(H,c,f'<path d="M96,-150 C150,-150 176,-110 162,-78 C140,-66 110,-90 106,-120 Z" fill="{p}"/>')
    cab+=E_(96,-50,48,28,"#f7b3b6",6)+f'<ellipse cx="78" cy="-54" rx="6" ry="8" fill="#a8505a"/><ellipse cx="114" cy="-54" rx="6" ry="8" fill="#a8505a"/>'+P_("M82,-36 Q96,-28 110,-36",w=4.5)+olhos(96,-98,30,15,"#6a4a30",expr,look)
    ub=E_(-26,50,24,14,"#f7b3b6",5)
    return G_(ub+quad(c,"#fbf6ee",cab,det,rabo,t,run,p,lp=48,w=24,pescoco=P_("M46,-30 Q78,2 118,-20",w=18)+P_("M46,-30 Q78,2 118,-20",w=9,c="#3a7ac8")+forma("M76,-4 h22 l6,24 h-34 Z","#f2c94c",w=4)+E_(87,22,5,5,OL,0)),x,y,s*1.5,rot,flip)
def mouse_mammal(x,y,s=1.0,flip=False,expr="normal",t=0,look=(0,0),rot=0):
    c="#a89a90"; w=10*sin(2*pi*1.4*t) if t else 0
    o=P_(f"M-84,40 C-150,56 -150,{-20+w:.0f} -200,{-10+w:.0f}",w=17)+P_(f"M-84,40 C-150,56 -150,{-20+w:.0f} -200,{-10+w:.0f}",w=8,c="#eba6a8")
    o+=forma("M-100,30 C-108,-40 -50,-74 6,-64 C60,-56 96,-10 90,40 C88,62 60,66 0,66 C-60,66 -98,64 -100,30 Z",c,'<ellipse cx="10" cy="66" rx="70" ry="30" fill="#efe4da"/><path d="M-70,-30 Q-40,-56 0,-54" stroke="#fff" stroke-width="9" opacity=".3" fill="none" stroke-linecap="round"/>')
    o+=E_(-50,64,22,10,"#eba6a8",5)+E_(30,64,18,9,"#eba6a8",5)
    o+=E_(44,-66,34,36,c)+E_(44,-64,22,24,"#f5b6ba",0)+E_(132,-66,34,36,c)+E_(132,-64,22,24,"#f5b6ba",0)
    o+=forma("M36,-10 C34,-50 62,-64 90,-64 C124,-64 146,-46 146,-10 C146,22 118,40 90,40 C60,40 38,22 36,-10 Z",c,'<ellipse cx="90" cy="26" rx="30" ry="22" fill="#efe4da"/>')
    o+=olhos(90,-14,27,15,"#5a3a2a",expr,look)+boch(90,10,40,9)+E_(90,8,9,7,"#f07a8a",4)+P_("M90,16 V20 M80,20 Q90,30 100,20",w=4)+P_("M52,10 L24,4 M52,18 L26,20 M128,10 L156,4 M128,18 L154,20",w=3)
    return G_(o,x,y,s*.9,rot,flip)
def rabbit(x,y,s=1.0,sad=False,expr=None,t=0,look=(0,0),cor="#f4ece2",flip=False,rot=0):
    expr=expr or ("fechado" if sad else "normal"); a=5*sin(2*pi*1.2*t) if t else 0; o=E_(-72,44,24,24,"#ffffff")
    def ore(k): return f'<g transform="rotate({k*(7+a)+(-k*34 if sad else 0):.1f} {k*22} -92)">'+forma(f"M{k*22-17},-92 C{k*22-28},-150 {k*22-18},-196 {k*22},-198 C{k*22+18},-196 {k*22+28},-150 {k*22+17},-92 Z",cor,f'<ellipse cx="{k*22}" cy="-138" rx="9" ry="42" fill="#f7b3b6"/>')+'</g>'
    o+=forma("M-70,40 C-74,-6 -40,-30 0,-30 C40,-30 74,-6 70,40 C68,70 40,72 0,72 C-40,72 -68,70 -70,40 Z",cor,'<ellipse cx="0" cy="40" rx="36" ry="38" fill="#ffffff"/><path d="M-80,46 Q0,86 80,46 V90 H-80 Z" fill="#2a1838" opacity=".1"/>')
    o+=E_(-36,68,30,13,"#ffffff")+E_(36,68,30,13,"#ffffff")+ore(-1)+ore(1)
    o+=forma("M-66,-64 C-66,-102 -34,-116 0,-116 C34,-116 66,-102 66,-64 C66,-28 36,-10 0,-10 C-36,-10 -66,-28 -66,-64 Z",cor,'<ellipse cx="0" cy="-30" rx="30" ry="20" fill="#ffffff"/>')
    o+=olhos(0,-64,29,17,"#8a4a5a",expr,look)+boch(0,-38,46)+f'<path d="M-9,-46 h18 l-9,9 Z" fill="#f07a8a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'+(P_("M-10,-24 Q0,-32 10,-24",w=4) if sad else f'<path d="M-7,-28 h14 v10 h-14 Z M0,-28 v10" fill="#fff" stroke="{OL}" stroke-width="3"/>'+P_("M-14,-32 Q-7,-24 0,-34 Q7,-24 14,-32",w=4.5))
    o+=E_(-24,14,13,17,cor,5)+E_(24,14,13,17,cor,5)
    return G_(o,x,y,s,rot,flip)
# ---------------------------------------------------------------- aves, mar, dino
def chicken(x,y,s=1.0,flip=False,expr="normal",t=0,look=(0,0),rot=0):
    c="#fffaf0"; w=10*sin(2*pi*3*t) if t else 0
    pe=lambda X:P_(f"M{X},52 V88 M{X-16},94 L{X},86 L{X+18},94",w=13)+P_(f"M{X},52 V88 M{X-16},94 L{X},86 L{X+18},94",w=6,c="#f2a23a")
    o=pe(-14)+pe(24)+forma("M-70,-6 C-116,-20 -128,-58 -114,-82 C-104,-70 -100,-72 -98,-90 C-86,-76 -80,-76 -74,-92 C-62,-66 -50,-40 -44,-26 Z",c,'<path d="M-130,-60 L-50,-10" stroke="#e8d8c0" stroke-width="7"/>')
    o+=forma("M-86,0 C-90,-36 -50,-40 -16,-40 C10,-40 8,-104 48,-112 C88,-114 104,-84 98,-54 C94,-24 104,4 80,38 C60,66 -20,72 -56,48 C-76,34 -84,20 -86,0 Z",c,'<path d="M-90,30 Q0,86 100,10 V90 H-90 Z" fill="#e8d8c0" opacity=".7"/>')
    o+=forma("M36,-108 C30,-128 44,-134 50,-124 C52,-142 70,-142 70,-126 C80,-136 92,-126 84,-108 Z","#e5383b")+f'<g transform="rotate({w:.1f} -10 -6)">'+forma("M-50,-6 C-40,-24 0,-22 16,-6 C14,20 -8,34 -28,30 C-28,24 -36,24 -42,22 C-40,16 -48,12 -52,8 Z",cla("#f2d8a8",.4))+'</g>'
    o+=E_(92,-52,11,16,"#e5383b",5)+forma("M84,-82 L122,-70 L86,-58 Z","#f2a23a")+olhos(62,-82,17,12,"#7a4a26",expr,look,4)+f'<ellipse cx="60" cy="-60" rx="9" ry="5" fill="#f07a8a" opacity=".5"/>'
    return G_(o,x,y,s*1.15,rot,flip)
def fish(x,y,s=1.0,c="#ff9a2e",flip=False,expr="normal",t=0,look=(0,0),rot=0):
    w=16*sin(2*pi*3*t) if t else 0; l=cla(c,.55)
    o=f'<g transform="translate(-48,0) scale({1-.25*abs(sin(2*pi*3*t)):.2f},1)">'+forma("M6,0 C-14,-14 -34,-46 -56,-44 C-48,-18 -46,-10 -40,0 C-46,10 -48,18 -56,44 C-34,46 -14,14 6,0 Z",esc(c,.12),P_("M-6,0 L-42,-24 M-6,0 L-42,24",w=4,c=esc(c,.35)))+'</g>'
    o+=forma("M-24,-34 C-10,-66 24,-62 34,-34 Z",esc(c,.12))+forma("M-6,32 C-10,54 8,60 22,34 Z",esc(c,.12))
    o+=forma("M-56,0 C-40,-34 -6,-46 24,-42 C54,-38 74,-18 74,2 C74,22 52,40 22,42 C-8,44 -40,32 -56,0 Z",c,f'<ellipse cx="14" cy="36" rx="60" ry="20" fill="{l}"/><path d="M-26,-50 q18,50 0,100 M6,-50 q14,50 0,100" stroke="#fff" stroke-width="12" fill="none" opacity=".85"/>')
    o+=olhos(48,-8,0,14,"#4a7fbf",expr,look).split("</g>")[0]+P_("M62,16 Q54,24 46,18",w=4.5)+'<ellipse cx="38" cy="12" rx="8" ry="5" fill="#f07a8a" opacity=".6"/>'+f'<g transform="rotate({w:.1f} 12 12)">'+forma("M16,8 C-4,6 -14,22 -8,32 C8,34 18,24 18,14 Z",esc(c,.12),w=5)+'</g>'
    return G_(o,x,y,s,rot,flip)
def sperm_whale(x,y,s=1.0,rot=0,dead=False,flip=False,expr="normal",t=0,look=(0,0)):
    c="#5f86b8" if not dead else "#8a8f9a"; w=12*sin(2*pi*1.1*t) if t else 0; expr="fechado" if dead else expr
    o=f'<g transform="rotate({w:.1f} -190 0)">'+forma("M-180,10 C-220,0 -240,-20 -252,-66 C-226,-72 -204,-58 -194,-40 C-184,-60 -160,-76 -132,-70 C-138,-34 -150,-6 -160,6 Z",c)+'</g>'
    o+=forma("M-196,-14 C-150,-10 -110,-100 40,-128 C170,-146 236,-86 236,-6 C236,76 170,112 60,112 C-60,112 -140,70 -196,-14 Z",c,'<path d="M-120,58 C0,60 120,50 250,20 V140 H-140 Z" fill="#eaf2fa"/>'+"".join(f'<path d="M{-30+k*6},{70+k*13} Q100,{74+k*13} 240,{40+k*14}" stroke="#b4c6da" stroke-width="5" fill="none"/>' for k in range(4))+'<path d="M-20,-96 Q70,-122 140,-104" stroke="#fff" stroke-width="14" opacity=".3" fill="none" stroke-linecap="round"/><circle cx="-40" cy="-40" r="9" fill="#fff" opacity=".22"/><circle cx="-8" cy="-60" r="6" fill="#fff" opacity=".22"/><circle cx="-70" cy="-10" r="6" fill="#fff" opacity=".22"/>')
    o+=forma("M20,62 C10,110 -20,140 -56,146 C-60,110 -40,76 -14,58 Z",esc(c,.14))+olhos(168,-14,0,20,"#2f5a94",expr,look)+P_("M136,34 Q176,58 222,28",w=6)+'<ellipse cx="138" cy="14" rx="16" ry="9" fill="#f07a8a" opacity=".55"/>'+P_("M150,-46 Q166,-54 180,-46",w=6)
    if not dead: o+=P_("M56,-130 C50,-170 20,-176 6,-160 M60,-130 C64,-172 96,-178 110,-162 M58,-132 V-172",w=15,c=OL)+P_("M56,-130 C50,-170 20,-176 6,-160 M60,-130 C64,-172 96,-178 110,-162 M58,-132 V-172",w=8,c="#8fd4f7")
    return G_(o,x,y,s*1.05,rot,flip)
def turtle(x,y,s=1.0,rot=0,expr="normal",t=0,look=(0,0),flip=False):
    c="#7cc47a"; w=14*sin(2*pi*1.2*t) if t else 0
    o=forma("M-84,22 C-104,20 -112,34 -104,40 C-92,42 -80,36 -74,32 Z",c)+f'<g transform="rotate({w:.0f} 40 30)">'+forma("M22,26 C30,64 14,86 -6,92 C-14,70 -8,44 -2,26 Z",esc(c,.16))+f'</g><g transform="rotate({-w:.0f} -52 30)">'+forma("M-46,28 C-46,56 -62,70 -78,70 C-80,52 -74,38 -68,28 Z",esc(c,.16))+'</g>'
    o+=forma("M54,-2 C50,-46 74,-58 96,-58 C122,-58 136,-40 134,-18 C132,8 112,18 92,18 C74,18 58,20 50,30 Z",c,'<ellipse cx="96" cy="16" rx="34" ry="14" fill="#d8f0b8"/>')
    o+=forma("M-92,30 C-88,-30 -48,-62 -8,-62 C36,-62 66,-30 70,30 Z","#4a8a4a",'<path d="M-30,-70 L-46,-24 L-10,-4 L26,-24 L12,-70 M-46,-24 L-96,-6 M26,-24 L76,-6 M-10,-4 V40 M-52,40 L-46,-24 M34,40 L26,-24" stroke="#2f6a3a" stroke-width="6" fill="none"/><path d="M-60,-30 Q-36,-54 -8,-54" stroke="#fff" stroke-width="8" opacity=".35" fill="none" stroke-linecap="round"/>')+forma("M-98,26 H76 Q80,44 60,44 H-82 Q-102,44 -98,26 Z","#e8d08a")
    o+=olhos(100,-26,16,12,"#5a3a2a",expr,look,4)+P_("M88,0 Q102,10 116,-2",w=4.5)+boch(102,-6,26,7)
    return G_(o,x,y,s,rot,flip)
def shrimp(x,y,s=1.0,t=0,expr="normal"):
    c="#ff8a6e"; o=P_("M44,-34 C70,-70 90,-76 112,-70 M50,-26 C80,-46 100,-44 116,-32",w=5)
    o+="".join(P_(f"M{a},{b} l{-6+4*sin(8*t+i):.0f},22",w=6) for i,(a,b) in enumerate(((-14,4),(-2,-6),(14,-8))))
    o+=forma("M58,-40 C34,-66 -14,-66 -40,-38 C-66,-8 -58,40 -20,56 C-8,62 6,60 12,50 C-8,44 -26,24 -14,4 C-2,-14 24,-6 46,-6 C64,-8 70,-26 58,-40 Z",c,'<path d="M-2,-70 L-4,-8 M-34,-60 L-12,-2 M-70,-14 L-14,8 M-64,30 L-10,26 M-34,64 L-2,42" stroke="#e0583e" stroke-width="7"/><path d="M-30,-42 Q-8,-58 20,-54" stroke="#fff" stroke-width="7" opacity=".45" fill="none" stroke-linecap="round"/>')
    o+=forma("M8,50 C24,40 40,44 46,54 C38,58 40,64 42,72 C28,74 12,66 8,50 Z","#e0583e")+olhos(42,-28,0,10,"#5a3a2a",expr,(0,0),4)
    return G_(o,x,y,s)
def butterfly(x,y,s=1.0,c="#c88ae8",t=0):
    k=1-.45*abs(sin(2*pi*3*t)) if t else 1; o=""
    as_=forma("M4,-8 C20,-64 78,-76 88,-46 C94,-20 60,4 6,4 Z",c,f'<ellipse cx="64" cy="-44" rx="17" ry="14" fill="{cla(c,.6)}"/><path d="M8,-4 L60,-22" stroke="{esc(c,.3)}" stroke-width="4"/>')+forma("M4,2 C50,0 72,24 56,46 C40,62 14,40 4,12 Z",esc(c,.12),f'<circle cx="42" cy="32" r="10" fill="#ffe08a"/>')
    o+=f'<g transform="scale({k:.2f},1)">{as_}</g><g transform="scale({-k:.2f},1)">{as_}</g>'
    o+=P_("M-3,-32 C-8,-54 -20,-60 -26,-56 M3,-32 C8,-54 20,-60 26,-56",w=4)+forma("M-8,-22 C-8,-34 8,-34 8,-22 L6,34 Q0,44 -6,34 Z","#4a3a52")+E_(0,-30,13,12,"#6a5472",5)+olhos(0,-30,5,4.5,"#fff","normal",(0,0),2)
    return G_(o,x,y,s)
def trex(x,y,s=1.0,flip=False,c="#6ab85a",roar=True,expr="normal",t=0,look=(0,0)):
    l=cla(c,.55); w=6*sin(2*pi*.9*t) if t else 0; j=(6*sin(2*pi*2*t) if t else 0)+(26 if roar else 4)
    pe=lambda X,f:P_(f"M{X-14},120 L{X-24},168 L{X-10},196",w=46)+P_(f"M{X-14},120 L{X-24},168 L{X-10},196",w=34,c=f)+forma(f"M{X-40},206 C{X-44},184 {X-20},178 {X+4},182 C{X+36},184 {X+50},196 {X+48},210 H{X-34} Z",f)+"".join(E_(X+a,207,8,7,"#fff",4) for a in(14,28,42))+f'<path d="M{X-52},30 C{X-62},100 {X-40},146 {X-6},148 C{X+34},144 {X+44},100 {X+34},30 Z" fill="{f}"/>'+P_(f"M{X-55},70 C{X-58},112 {X-40},146 {X-6},148 C{X+34},144 {X+42},104 {X+37},70")
    o=f'<g transform="rotate({w:.1f} -90 20)">'+forma("M-70,-50 C-150,-40 -220,10 -300,-46 C-270,40 -180,90 -60,80 Z",c,f'<path d="M-300,-20 C-220,60 -120,60 -50,60 V110 H-300 Z" fill="{l}"/>')+'</g>'+pe(-50,esc(c,.2))
    o+="".join(forma(f"M{a-20},{b} L{a+2},{b-40} L{a+22},{b-6} Z","#f2c94c",w=5) for a,b in((-110,-38),(-62,-64),(-14,-88),(26,-120),(52,-170)))
    o+=forma("M-120,10 C-120,-60 -50,-84 0,-96 C40,-110 40,-190 90,-210 L170,-120 C150,-60 130,40 90,90 C50,130 -50,130 -96,90 C-116,70 -120,40 -120,10 Z",c,f'<path d="M150,-120 C110,-60 90,20 40,60 C10,90 -40,100 -80,90 V150 H170 Z" fill="{l}"/><circle cx="-60" cy="-20" r="13" fill="{esc(c,.2)}"/><circle cx="-20" cy="-44" r="9" fill="{esc(c,.2)}"/><circle cx="-84" cy="14" r="8" fill="{esc(c,.2)}"/>')
    o+=pe(36,c)+P_("M96,-10 L136,14 L150,0 M136,14 L150,22",w=21)+P_("M96,-10 L136,14 L150,0 M136,14 L150,22",w=10,c=c)
    o+=f'<g transform="rotate({j:.1f} 96 -150)">'+forma("M90,-160 H236 C250,-140 236,-118 210,-116 H120 C96,-120 88,-140 90,-160 Z",c,'<path d="M110,-160 H240 V-146 H110 Z" fill="#8a2630"/><ellipse cx="170" cy="-146" rx="44" ry="9" fill="#f07a8a"/>')+'</g>'
    o+=forma("M62,-190 C62,-250 110,-270 160,-262 C186,-262 200,-246 226,-240 C262,-232 270,-190 252,-168 C236,-158 120,-154 92,-156 C70,-160 62,-172 62,-190 Z",c,f'<path d="M80,-252 Q120,-268 160,-256" stroke="#fff" stroke-width="9" opacity=".35" fill="none" stroke-linecap="round"/>')
    o+="".join(P_(f"M{a},-160 l7,16 l8,-16 Z","#fff",3.5) for a in(130,152,174,196,218))+olhos(132,-214,24,18,"#d89a1a",expr,look)+(P_("M92,-244 L122,-234 M172,-244 L144,-234",w=7) if roar else "")+E_(238,-216,5,4,OL,0)+boch(124,-182,38,10)
    return G_(o,x,y+30,s*.92,0,flip)
# ================================================================ CARROS
def roda(x,y,r=36,giro=0):
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2b2833" stroke="{OL}" stroke-width="6"/><circle cx="{x}" cy="{y}" r="{r*.8:.1f}" fill="none" stroke="#4a4654" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{r*.62:.1f}" fill="#d5dae4" stroke="{OL}" stroke-width="4"/>'
    o+=f'<g transform="translate({x},{y}) rotate({giro:.1f})">'+"".join(f'<path d="M-3.4,-4 L-5,{-r*.54:.1f} H5 L3.4,-4 Z" fill="#8b92a4" transform="rotate({k*72})"/>' for k in range(5))+f'</g><circle cx="{x}" cy="{y}" r="{r*.17:.1f}" fill="#fff" stroke="{OL}" stroke-width="3"/>'
    return o
FORMAS={ # carroceria, vidros, porta(s), roda tras, roda frente, raio
 "hatch":("M-172,2 C-178,-28 -174,-56 -160,-66 C-150,-104 -128,-130 -92,-134 H28 C62,-134 84,-104 106,-76 C142,-72 170,-60 176,-34 C180,-16 178,2 170,6 H-160 Z",["M-140,-72 C-134,-100 -118,-116 -92,-118 H-46 V-72 Z","M-32,-118 H26 C50,-118 66,-96 82,-72 H-32 Z"],[-39],-104,108,37),
 "sedan":("M-186,0 C-192,-34 -188,-58 -168,-66 C-150,-72 -132,-74 -118,-76 C-100,-108 -78,-126 -50,-128 H22 C56,-128 82,-100 104,-74 C146,-70 180,-60 186,-34 C190,-14 188,2 180,6 H-174 Z",["M-98,-74 C-84,-98 -70,-112 -48,-112 H-22 V-74 Z","M-8,-112 H22 C46,-112 62,-94 80,-74 H-8 Z"],[-15],-112,114,36),
 "suv":("M-176,4 C-184,-40 -182,-92 -166,-124 C-160,-142 -146,-150 -124,-150 H34 C66,-150 88,-118 106,-88 C146,-84 176,-74 180,-42 C184,-18 182,6 174,10 H-164 Z",["M-150,-88 C-148,-112 -142,-130 -124,-134 H-88 V-88 Z","M-74,-134 H-16 V-88 H-74 Z","M-2,-134 H32 C54,-134 68,-110 82,-88 H-2 Z"],[-81,-9],-104,108,42),
 "picape":("M-190,4 V-74 H-62 C-54,-110 -40,-140 -8,-142 H44 C74,-142 90,-114 106,-84 C146,-80 178,-72 184,-42 C188,-18 186,6 178,10 H-180 Z",["M-44,-86 C-38,-108 -28,-126 -6,-126 H42 C62,-126 74,-106 86,-86 Z"],[-54],-116,112,42)}
def car_p(x,y,s=1.0,c="#e5484d",modelo="hatch",extra=None,giro=0,flip=False,farol=False,rot=0):
    if extra=="taxi": c,modelo="#f7c531","sedan"
    if extra=="policia": c,modelo="#f4f6fa","sedan"
    d,vid,portas,r1,r2,R=FORMAS[modelo]; ch=8 if R>38 else 0
    inn=f'<path d="M-220,-22 Q0,-10 220,-26 V40 H-220 Z" fill="{esc(c,.24)}"/><path d="M-176,-56 Q0,-68 172,-54" stroke="#fff" stroke-width="8" opacity=".5" fill="none" stroke-linecap="round"/><path d="M-220,-4 H220 V40 H-220 Z" fill="#3a3644"/>'
    if extra=="taxi": inn+="".join(f'<rect x="{-190+k*20}" y="{-44+(k%2)*10}" width="20" height="10" fill="{OL}"/>' for k in range(20))
    if extra=="policia": inn+='<path d="M-220,-46 H220 V-22 H-220 Z" fill="#2f62c4"/><path d="M-220,-22 H220 V-14 H-220 Z" fill="#f2c94c"/>'
    o=""
    if extra=="taxi": o+=f'<rect x="-46" y="-152" width="66" height="26" rx="8" fill="#fff" stroke="{OL}" stroke-width="5"/><text x="-13" y="-132" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="19" fill="{OL}">TÁXI</text>'
    if extra=="policia": o+=f'<rect x="-44" y="-146" width="30" height="20" rx="6" fill="#e5383b" stroke="{OL}" stroke-width="5"/><rect x="-14" y="-146" width="30" height="20" rx="6" fill="#3a8af0" stroke="{OL}" stroke-width="5"/>'
    if modelo=="suv": o+=P_("M-126,-158 H22 M-112,-158 V-148 M10,-158 V-148",w=7)
    o+=forma(d,c,inn,7)
    if modelo=="picape": o+=P_("M-184,-74 H-62",w=12)+P_("M-184,-74 H-62",w=4,c=cla(c,.4))
    for v in vid:
        o+=forma(v,"#a9dcf2",'<path d="M-200,-60 L-120,-160 H-92 L-172,-60 Z M-150,-60 L-70,-160 H-58 L-138,-60 Z M-50,-60 L30,-160 H52 L-28,-60 Z M2,-60 L82,-160 H92 L12,-60 Z" fill="#fff" opacity=".55"/><path d="M-200,-84 H200 V-60 H-200 Z" fill="#2f5a7a" opacity=".22"/>',5)
    for p in portas: o+=P_(f"M{p},-70 V-14",w=4,x='opacity=".65"')
    for p in portas+[portas[-1]+90]:
        if p<70: o+=f'<rect x="{p-30}" y="-60" width="22" height="8" rx="4" fill="{cla(c,.6)}" stroke="{OL}" stroke-width="3"/>'
    e=184 if modelo in("sedan","picape") else 175; t_=-190 if modelo=="picape" else (-186 if modelo=="sedan" else -174)
    o+=forma(f"M{e-34},-56 C{e-16},-54 {e-2},-46 {e+1},-30 H{e-26} C{e-34},-36 {e-38},-46 {e-34},-56 Z","#fff3b0",'<path d="M100,-60 l40,30" stroke="#fff" stroke-width="8"/>',5)
    o+=f'<rect x="{t_-3}" y="-56" width="17" height="27" rx="6" fill="#ff4b3e" stroke="{OL}" stroke-width="5"/>'
    o+=f'<rect x="{e-46}" y="-14" width="56" height="17" rx="8" fill="#c9ced9" stroke="{OL}" stroke-width="5"/><rect x="{t_-10}" y="-14" width="50" height="17" rx="8" fill="#c9ced9" stroke="{OL}" stroke-width="5"/>'
    o+=forma("M74,-84 h20 q8,0 8,9 v5 q0,6 -8,6 h-14 q-8,0 -8,-8 Z",c,w=5)
    for r in (r1,r2): o+=f'<path d="M{r-R-11},{4} A{R+11},{R+11} 0 0 1 {r+R+11},{4} Z" fill="#1c1822"/>'+roda(r,ch-2,R,giro)
    if farol: o+=f'<path d="M{e},-44 L{e+230},-90 V20 Z" fill="#fff6c0" opacity=".45"/>'
    return G_(o,x,y,s,rot,flip)
def bus(x,y,s=1.0,c="#3a8ad8",giro=0,flip=False,txt="CENTRO",rot=0):
    inn=f'<rect x="-320" y="-86" width="640" height="24" fill="#fff"/><rect x="-320" y="-58" width="640" height="10" fill="#f2c94c"/><rect x="-320" y="-12" width="640" height="60" fill="{esc(c,.3)}"/><path d="M-270,-222 H240" stroke="#fff" stroke-width="9" opacity=".45" stroke-linecap="round"/>'
    o=forma("M-290,14 V-206 Q-290,-236 -258,-236 H252 Q288,-236 294,-200 L300,-60 V14 Z",c,inn,8)
    for k in range(4): o+=forma(f"M{-262+k*100},-196 h84 v88 h-84 Z","#a9dcf2",f'<path d="M{-262+k*100},-108 l60,-90 h22 l-60,90 Z" fill="#fff" opacity=".55"/>',6)
    o+=forma("M146,-196 h72 v196 h-72 Z","#a9dcf2",'<path d="M150,-60 l60,-100 h14 l-60,110 Z" fill="#fff" opacity=".5"/>',6)+P_("M182,-196 V0",w=5)+forma("M232,-196 H284 L291,-96 H232 Z","#a9dcf2",'<path d="M236,-110 l40,-80 h12 l-40,90 Z" fill="#fff" opacity=".5"/>',6)
    o+=f'<rect x="-120" y="-230" width="190" height="27" rx="6" fill="#1c1822"/><text x="-25" y="-209" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="21" fill="#ffd640">{txt}</text>'
    o+=E_(284,-36,11,14,"#fff3b0",5)+f'<rect x="-296" y="-54" width="15" height="32" rx="5" fill="#ff4b3e" stroke="{OL}" stroke-width="5"/><rect x="236" y="0" width="74" height="19" rx="8" fill="#c9ced9" stroke="{OL}" stroke-width="5"/>'
    for r in(-190,92): o+=f'<path d="M{r-54},14 A54,54 0 0 1 {r+54},14 Z" fill="#1c1822"/>'+roda(r,12,43,giro)
    return G_(o,x,y,s,rot,flip)
def flying_car(x,y,s=1.0,c="#5ab8e0",t=0,flip=False):
    k=1+.25*sin(2*pi*6*t); o="".join(f'<ellipse cx="{a}" cy="50" rx="{42*k:.0f}" ry="{15*k:.0f}" fill="#8ff0ff" opacity=".55"/><ellipse cx="{a}" cy="44" rx="24" ry="9" fill="#fff" opacity=".8"/>' for a in(-86,86))
    o+=forma("M-150,0 L-196,-54 Q-170,-62 -150,-50 L-104,-30 Z",esc(c,.2))+forma("M-84,-28 C-66,-92 -20,-100 16,-96 C62,-90 88,-58 104,-24 Z","#c8efff",'<path d="M-60,-20 L0,-110 H30 L-30,-20 Z" fill="#fff" opacity=".6"/>')+P_("M10,-96 V-26",w=5)
    o+=forma("M-168,0 C-160,-34 -96,-36 0,-34 C90,-36 156,-26 172,4 C160,36 90,44 0,44 C-90,44 -160,34 -168,0 Z",c,f'<path d="M-180,8 Q0,24 180,6 V60 H-180 Z" fill="{esc(c,.25)}"/><path d="M-130,-18 Q0,-28 120,-18" stroke="#fff" stroke-width="7" opacity=".55" fill="none" stroke-linecap="round"/>',7)
    o+=E_(152,0,13,10,"#fff3b0",5)+E_(-86,40,34,11,"#4a4654",5)+E_(86,40,34,11,"#4a4654",5)+f'<rect x="-164" y="-8" width="15" height="15" rx="5" fill="#ff4b3e" stroke="{OL}" stroke-width="4"/>'
    return G_(o,x,y,s,0,flip)
# ---------------------------------------------------------------- lince e cobra (26/12, Zootopia 2 — visual nosso)
__all__ += ["lince", "cobra", "quepe", "gravata_b"]
def quepe(x, y, s=1.0, c="#2a4a9a", aba="#1e1e2a"):
    """quepe de policial nosso (azul, estrela dourada)"""
    o = forma("M-62,-6 C-60,-46 -30,-60 0,-60 C30,-60 60,-46 62,-6 Z", c, '<path d="M-60,-30 Q0,-50 60,-30" stroke="#fff" stroke-width="7" opacity=".25" fill="none"/>')
    o += forma("M-58,-8 H58 V14 H-58 Z", "#f2f0ea", "", 5) + forma("M-70,12 Q0,34 70,12 Q60,28 0,32 Q-60,28 -70,12 Z", aba, "", 5)
    o += f'<path d="M0,-44 l7,14 15,2 -11,10 3,15 -14,-7 -14,7 3,-15 -11,-10 15,-2 Z" fill="#f2c94c" stroke="{OL}" stroke-width="3"/>'
    return G_(o, x, y, s)
def gravata_b(x, y, s=1.0, c="#8a4ac8"):
    """gravata-borboleta (marca nossa da raposa)"""
    o = forma("M0,0 L-34,-20 L-34,20 Z", c) + forma("M0,0 L34,-20 L34,20 Z", c) + E_(0, 0, 10, 12, cla(c, .2), 5)
    return G_(o, x, y, s)
def lince(x, y, s=1.0, cor="#d9b27a", expr="normal", t=0, run=0, look=(0, 0), flip=False, rot=0, cachecol="#3ab0c8", mau=False):
    """lince: gato grande com tufos nas orelhas, pintas, rabo curto e cachecol (marca nossa)"""
    m = cla(cor, .6); li = esc(cor, .4)
    w = 6 * sin(2 * pi * 1.1 * t) if t else 0
    rabo = forma(f"M-84,-30 C-110,-40 -122,{-60 + w:.0f} -112,{-74 + w:.0f} C-100,-80 -92,-60 -76,-44 Z", cor, f'<circle cx="-114" cy="{-74 + w:.0f}" r="14" fill="{OL}"/>')
    det = "".join(f'<circle cx="{a}" cy="{b}" r="8" fill="{li}" opacity=".7"/>' for a, b in ((-60, -30), (-30, -12), (-4, -34), (24, -14), (50, -30), (-46, 8), (8, 6)))
    H = "M22,-84 C20,-126 56,-140 96,-140 C136,-140 172,-126 170,-84 C168,-40 134,-20 96,-20 C58,-20 24,-40 22,-84 Z"
    ore = forma("M32,-106 C24,-138 28,-166 38,-176 C56,-166 76,-148 82,-132 Z", cor, '<path d="M42,-112 C38,-136 42,-150 46,-156 C56,-148 64,-138 70,-128 Z" fill="#3a2a30"/>') + P_("M38,-176 L30,-214", w=7) + P_("M38,-176 L44,-206", w=5)
    cab = ore + f'<g transform="translate(192,0) scale(-1,1)">{ore}</g>'
    cab += forma(H, cor, f'<path d="M20,-40 L-6,-6 L40,-30 Z M172,-40 L198,-6 L152,-30 Z" fill="{m}"/><ellipse cx="96" cy="-44" rx="40" ry="26" fill="{m}"/><path d="M96,-140 v22 M74,-136 v14 M118,-136 v14" stroke="{li}" stroke-width="8" stroke-linecap="round"/>')
    cab += P_("M18,-46 L-8,-14 L24,-32 M174,-46 L200,-14 L168,-32", "#fff8ec", 5)
    cab += olhos(96, -82, 33, 18, "#c8a020" if not mau else "#e5383b", expr, look) + (P_("M56,-112 L80,-100 M136,-112 L112,-100", w=7) if mau else "") + boch(96, -54, 50)
    cab += f'<path d="M86,-60 h20 l-10,11 Z" fill="#c86a6a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>' + P_("M96,-49 V-44 M78,-44 Q87,-34 96,-44 Q105,-34 114,-44", w=4.5)
    pesc = P_("M40,-34 Q80,4 124,-24", w=26) + P_("M40,-34 Q80,4 124,-24", w=16, c=cachecol) + forma("M60,-10 l-10,46 h22 l6,-40 Z", cachecol, "", 5)
    return G_(quad(cor, m, cab, det, rabo, t, run, m, pescoco=pesc, w=18, lp=50), x, y, s, rot, flip)
def cobra(x, y, s=1.0, cor="#6ac84a", barriga="#f2e27a", expr="normal", t=0, look=(0, 0), flip=False, rot=0, mancha="#3a8a3a", lingua=True):
    """cobra: corpo em S que ondula com t, cabeça larga simpática, língua que sai e entra"""
    ph = 2 * pi * 0.9 * t
    pts = []
    for i in range(15):
        u = i / 14
        pts.append((-220 + 300 * u, 60 - 40 * u + 34 * sin(ph + u * 5.5) * (1 - u * .6)))
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    o = P_(d, w=78) + P_(d, w=64, c=cor) + P_(d, w=20, c=barriga, x='opacity=".8" transform="translate(0,14)"')
    o += "".join(f'<circle cx="{a:.1f}" cy="{b - 10:.1f}" r="9" fill="{mancha}"/>' for a, b in pts[1:-1:2])
    hx, hy = pts[-1][0] + 40, pts[-1][1] - 60
    nk = f"M{pts[-1][0]:.1f},{pts[-1][1]:.1f} Q{hx - 30:.1f},{hy + 40:.1f} {hx:.1f},{hy + 20:.1f}"
    o += P_(nk, w=72) + P_(nk, w=58, c=cor)
    lg = 26 * max(0, sin(2 * pi * 1.6 * t)) if (lingua and t) else 0
    if lg > 3: o += P_(f"M{hx + 58},{hy + 26} h{lg:.0f} l10,-8 M{hx + 58 + lg:.0f},{hy + 26} l10,8", w=5, c="#e5383b")
    H = f"M{hx - 60},{hy} C{hx - 62},{hy - 46} {hx - 24},{hy - 62} {hx + 10},{hy - 60} C{hx + 52},{hy - 58} {hx + 70},{hy - 26} {hx + 66},{hy + 6} C{hx + 62},{hy + 34} {hx + 30},{hy + 44} {hx},{hy + 42} C{hx - 34},{hy + 40} {hx - 58},{hy + 26} {hx - 60},{hy} Z"
    o += forma(H, cor, f'<ellipse cx="{hx + 6}" cy="{hy + 30}" rx="46" ry="16" fill="{barriga}" opacity=".9"/><path d="M{hx - 40},{hy - 40} Q{hx},{hy - 56} {hx + 30},{hy - 46}" stroke="#fff" stroke-width="8" opacity=".3" fill="none" stroke-linecap="round"/>')
    o += olhos(hx + 4, hy - 18, 26, 16, "#e0a020", expr, look) + boch(hx + 4, hy + 8, 36, 9)
    o += P_(f"M{hx - 14},{hy + 22} Q{hx + 6},{hy + 32} {hx + 26},{hy + 22}", w=4.5)
    return G_(o, x, y, s, rot, flip)
