"""Cenários em camadas (dez/2026): mais detalhe e profundidade (parallax) quando a câmera anda.
Cada função devolve um Cen: funciona como texto SVG comum (bg=praca()) e guarda as camadas em .camadas =
[(svg, profundidade 0..1.3, animação None|"nuvem"|"mar"|"balanco")] e .frente (na frente dos personagens)."""
import math, random
from bichos import OL,P_,E_,G_,forma,esc,cla,_mix,car_p,bus
from comidas import hamburguer,coffee,bolo,suco,coxinha,pastel,batata_frita,melancia
__all__=["Cen","CENARIOS","praca","city","rua_bairro","beach_day","floresta","fundo_mar","espaco","montanha_neve","parque_diversoes","cozinha_retro","kitchen","sala_estar","quarto","lanchonete","sala_aula","nuvem","arvore","moita","predio","poste","banco"]
W,H=1080,1920; sin,cos,pi=math.sin,math.cos,math.pi
class Cen(str):
    def __new__(c,camadas,frente=""):
        o=str.__new__(c,"".join(x[0] for x in camadas)+frente); o.camadas=list(camadas); o.frente=frente; return o
    def __add__(a,b): return Cen(a.camadas+[(str(b),1,None)],a.frente)
_k=[0]
def _gr(c1,c2,y0=-100,y1=2020,c3=None):
    _k[0]+=1; i=f"gr{_k[0]}"; return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'+(f'<stop offset=".55" stop-color="{c3}"/>' if c3 else "")+f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect x="-300" y="{y0}" width="1680" height="{y1-y0}" fill="url(#{i})"/>'
def R_(x,y,w,h,f,r=0,sw=6,o=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{OL if sw else "none"}" stroke-width="{sw}" opacity="{o}"/>'
def nuvem(x,y,s=1,c="#ffffff",o=1): return f'<g opacity="{o}">'+G_(forma("M-130,40 C-180,40 -176,-14 -128,-16 C-124,-66 -62,-84 -34,-52 C-10,-104 74,-96 78,-42 C122,-56 164,-20 142,14 C150,34 136,40 120,40 Z",c,f'<path d="M-190,16 Q0,40 190,10 V60 H-190 Z" fill="#9cc4e4" opacity=".45"/><path d="M-200,40 H200 V60 H-200 Z" fill="#9cc4e4"/>',5),x,y,s)+'</g>'
def solz(x,y,r=80,c="#ffe07a"): return "".join(f'<circle cx="{x}" cy="{y}" r="{r*k}" fill="{c}" opacity="{o}"/>' for k,o in((2.6,.12),(1.9,.18),(1.35,.3)))+f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff3b8"/>'
def lua(x,y,r=80): return f'<circle cx="{x}" cy="{y}" r="{r*2.2}" fill="#fff" opacity=".07"/><circle cx="{x}" cy="{y}" r="{r*1.5}" fill="#fff" opacity=".1"/>'+E_(x,y,r,r,"#fbf4dc",0)+"".join(f'<circle cx="{x+a*r}" cy="{y+b*r}" r="{q*r}" fill="#e2d8b8"/>' for a,b,q in((-.35,-.2,.2),(.3,.3,.26),(.25,-.45,.12),(-.2,.5,.13)))
def estrelas(n=80,seed=2,y1=1300):
    r=random.Random(seed); return "".join(f'<circle cx="{r.uniform(-150,1230):.0f}" cy="{r.uniform(-60,y1):.0f}" r="{r.choice((2,2.5,3,4.5))}" fill="{r.choice(("#fff","#fff","#ffe9a8","#bfe2ff"))}" opacity="{r.uniform(.4,1):.2f}"/>' for _ in range(n))
def arvore(x,y,s=1,c="#58b04c",t="#8a5a36"):
    o=forma("M-24,10 C-14,-40 -18,-90 -22,-150 H22 C18,-90 16,-40 28,10 Z",t,f'<path d="M4,-150 H40 V20 H12 Z" fill="{esc(t)}"/>')
    o+=forma("M-120,-170 C-170,-190 -160,-270 -108,-276 C-112,-340 -30,-372 6,-330 C50,-372 128,-330 116,-272 C168,-256 160,-180 106,-168 C80,-136 30,-140 4,-156 C-30,-136 -90,-140 -120,-170 Z",c,f'<path d="M-180,-190 Q0,-120 180,-210 V-100 H-180 Z" fill="{esc(c,.24)}"/><path d="M-90,-270 Q-70,-320 -20,-322 M20,-250 q26,-22 52,-6 M-60,-220 q24,-20 48,-4" stroke="{cla(c,.35)}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return G_(o,x,y,s)
def moita(x,y,s=1,c="#4aa04a",flor=None):
    o=forma("M-120,20 C-150,-30 -96,-70 -62,-50 C-50,-96 24,-100 38,-54 C80,-80 136,-40 118,20 Z",c,f'<path d="M-160,0 Q0,40 160,-6 V40 H-160 Z" fill="{esc(c,.26)}"/><path d="M-70,-34 q20,-24 44,-12 M20,-46 q18,-14 34,-4" stroke="{cla(c,.35)}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    if flor: o+="".join(f'<g transform="translate({a},{b})">'+"".join(f'<circle cx="{9*cos(k*1.257):.1f}" cy="{9*sin(k*1.257):.1f}" r="7" fill="{flor}"/>' for k in range(5))+'<circle r="5" fill="#ffd34a"/></g>' for a,b in((-70,-16),(-10,-52),(56,-22),(10,-8),(94,-2)))
    return G_(o,x,y,s)
def capim(y,c="#3f8f3c",n=22,seed=1,x0=-150,x1=1230):
    r=random.Random(seed); return "".join(P_(f"M{a:.0f},{b:.0f} q-10,-18 -16,-26 M{a:.0f},{b:.0f} q0,-22 2,-34 M{a:.0f},{b:.0f} q10,-16 18,-24",w=6,c=c) for a,b in((r.uniform(x0,x1),y+r.uniform(0,380)) for _ in range(n)))
def predio(x,w,h,c,base=1250,noite=False,seed=1,topo=0,ac=OL,sw=6):
    r=random.Random(seed*97+x); y=base-h; o=R_(x,y,w,h,c,0,sw)+f'<rect x="{x+w*.74:.0f}" y="{y+3}" width="{w*.26-3:.0f}" height="{h-6}" fill="{esc(c,.2)}"/>'+R_(x-8,y-14,w+16,22,cla(c,.25),4,sw)
    if topo==1: o+=R_(x+w*.2,y-64,60,50,"#a86a44",8,5)+P_(f"M{x+w*.2+4:.0f},{y-14} v12 M{x+w*.2+54:.0f},{y-14} v12",w=5)
    if topo==2: o+=P_(f"M{x+w*.6:.0f},{y-14} v-70 M{x+w*.6-26:.0f},{y-64} h52 M{x+w*.6-16:.0f},{y-46} h32",w=5)
    n=max(2,int((w-20)//62)); gx=(w-n*40)/(n+1)
    for j in range(int((h-60)//92)):
        for k in range(n):
            a,b=x+gx+k*(40+gx),y+36+j*92; on=r.random()<.55
            o+=R_(round(a),b,40,52,("#ffdf7a" if on else "#2e3360") if noite else "#cdeefc",5,4)+('' if noite else f'<path d="M{a+6:.0f},{b+44} l22,-36 h8 l-22,36 Z" fill="#fff" opacity=".7"/>')
            if not noite and r.random()<.18: o+=R_(round(a)-4,b+50,48,16,cla(c,.5),3,4)
    return o
def _linha(seed,cs,base,hmin,hmax,noite=False):
    r=random.Random(seed); x=-200; o=""; i=0
    while x<1260:
        w=r.choice((150,180,210,240)); o+=predio(x,w,r.randint(hmin,hmax),cs[i%len(cs)],base,noite,seed+i,r.choice((0,1,2,0))); x+=w+r.choice((0,8,18)); i+=1
    return o
def _silh(seed,c,base,hmin,hmax):
    r=random.Random(seed); x=-200; o=""
    while x<1280: w=r.choice((90,120,160)); h=r.randint(hmin,hmax); o+=f'<rect x="{x}" y="{base-h}" width="{w+2}" height="{h}" fill="{c}"/>'+"".join(f'<rect x="{x+16+k*30}" y="{base-h+24+j*46}" width="14" height="20" fill="#fff" opacity=".16"/>' for j in range(int(h//60)) for k in range(max(1,(w-20)//30))); x+=w
    return o
def poste(x,y,s=1,noite=False): return G_((f'<circle cx="0" cy="-440" r="170" fill="#ffe28a" opacity=".22"/><circle cx="0" cy="-440" r="100" fill="#ffe28a" opacity=".3"/>' if noite else "")+R_(-26,-14,52,22,"#454a63",5)+R_(-8,-400,16,390,"#5a6080",3)+forma("M-34,-400 H34 L24,-470 H-24 Z","#ffe9a0" if noite else "#eef8fc",'<path d="M4,-480 h30 v90 h-30 Z" fill="#000" opacity=".08"/>')+forma("M-34,-468 H34 L0,-500 Z","#454a63"),x,y,s)
def banco(x,y,s=1): return G_(P_("M-110,10 V60 M110,10 V60",w=16)+"".join(R_(-140,-90+k*30,280,20,c,6) for k,c in((0,"#c9824a"),(1,"#b8713c")))+R_(-150,-10,300,24,"#d8905a",7)+P_("M-116,-90 V0 M116,-90 V0",w=10),x,y,s)
# =================================================================== externas
def praca(t="day"):
    n=t=="night"; ceu=_gr("#141a48","#5a4a8a") if n else _gr("#4fb4f5","#dff5ff",-100,1300)
    a=ceu+(estrelas(90)+lua(830,300,80) if n else solz(850,280,86))
    nv="" if n else nuvem(200,330,1.1)+nuvem(640,470,.75)+nuvem(1010,560,.9)
    pr=_linha(5,["#5a4a96","#4a5aa0","#6a4a8a"] if n else ["#c58ae8","#8fb0f5","#f5a58a","#7fd0c0","#f2c56a"],1260,430,860,n)
    g="#2c5a3e" if n else "#6cc24a"; g2=esc(g,.2); c="#8a7a78" if n else "#f0d9a4"
    ch=forma("M-320,1240 C0,1210 300,1250 540,1232 C800,1214 1100,1250 1400,1226 V2100 H-320 Z",g,f'<path d="M-320,1500 C100,1440 700,1560 1400,1470 V2100 H-320 Z" fill="{g2}" opacity=".55"/><path d="M-320,1290 C200,1260 800,1310 1400,1270" stroke="{cla(g,.3)}" stroke-width="16" fill="none" opacity=".6"/>')
    ch+=forma("M470,1236 C500,1330 330,1480 240,2100 H880 C800,1500 620,1340 606,1234 Z",c,f'<path d="M560,1230 C590,1400 700,1500 800,2100 H900 V1230 Z" fill="{esc(c,.14)}"/>'+"".join(f'<path d="M{430-k*36},{1400+k*140} q120,24 {240+k*66},0" stroke="{esc(c,.18)}" stroke-width="7" fill="none"/>' for k in range(5)))
    f="#3a6a4a" if n else "#58b04c"
    ch+=arvore(30,1330,1.15,f)+arvore(1030,1340,1.25,esc(f,.08))+arvore(250,1280,.72,cla(f,.12))+arvore(830,1276,.7,cla(f,.12))+moita(140,1360,.8,f,None if n else "#ff9ac0")+moita(940,1370,.75,f,None if n else "#fff")
    ch+=banco(170,1500,.95)+poste(900,1520,1,n)+capim(1420,esc(g,.25),16,3)
    return Cen([(a,.05,None),(nv,.2,"nuvem"),(pr,.55,None),(ch,1,None)],moita(-10,1940,2.0,esc(f,.2))+moita(1100,1950,2.1,esc(f,.2)))
def city(t="day",snow=False):
    n=t in("night",); d=t in("dusk","tarde")
    a=(_gr("#141a48","#6a4a92")+estrelas(80)+lua(230,320,76)) if n else ((_gr("#7a5ad0","#ffc98a",-100,1300,"#ff9a86")+solz(540,900,120,"#ffd08a")) if d else (_gr("#48aef2","#dcf4ff",-100,1300)+solz(840,290,84)))
    nv="" if n else nuvem(180,300,1.0,"#ffe0d8" if d else "#ffffff")+nuvem(700,440,.8,"#ffe0d8" if d else "#ffffff")
    fu=_silh(3,"#3a3a7a" if n else ("#b86a9a" if d else "#a8d0f0"),1300,420,980)
    pr=_linha(9,["#4a4a90","#5a4a8a","#3f5a98"] if n else ["#ff9a86","#7fb4f5","#f7cb6a","#a98af0","#78d0b4"],1320,360,760,n)
    lj=""
    for k,(x,cor,tx) in enumerate(((-190,"#e5484d","PADARIA"),(180,"#3a8ad8","LIVROS"),(550,"#2fa58a","CAFÉ"),(920,"#8a5ad8","FLORES"))):
        lj+=R_(x,1070,352,260,_mix("#fff1dc","#4a4a80",.55 if n else 0),0)+R_(x+20,1150,190,140,"#ffe9a0" if n else "#bfe9fa",6)+f'<path d="M{x+40},1280 l80,-120 h30 l-80,120 Z" fill="#fff" opacity=".5"/>'+R_(x+236,1150,86,180,esc(cor,.3),6)+f'<circle cx="{x+250}" cy="1244" r="6" fill="#ffd34a"/>'
        lj+=R_(x+20,1078,312,46,"#2b2833",8)+f'<text x="{x+176}" y="1113" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="32" fill="#ffe9a0">{tx}</text>'
        lj+="".join(forma(f"M{x+6+j*42.5:.0f},1128 h42.5 v34 q-21,24 -42.5,0 Z",cor if j%2==0 else "#ffffff",w=4) for j in range(8))
    s="#e8edf5" if snow else ("#7a76a0" if n else "#d9d4dc"); r="#cfd8e6" if snow else ("#35335a" if n else "#6a6880")
    ch=R_(-320,1326,1720,120,s,0)+"".join(f'<path d="M{x},1330 l-30,112" stroke="{esc(s,.2)}" stroke-width="5"/>' for x in range(-250,1400,150))+R_(-320,1440,1720,22,esc(s,.28),0)+R_(-320,1462,1720,700,r,0)
    ch+="".join(f'<path d="M{x},1690 h170 l-14,26 h-170 Z" fill="#ffe07a"/>' for x in range(-260,1400,320))+f'<path d="M-320,1480 H1400" stroke="{cla(r,.18)}" stroke-width="10"/>'
    ch+=poste(110,1430,1.0,n)+poste(990,1430,1.0,n)+R_(840,1366,56,64,"#e5484d",8)+R_(834,1356,68,16,"#e5484d",6)
    ch+=G_(R_(-34,-70,68,80,"#a8663a",6)+moita(0,-74,.5),300,1426)
    return Cen([(a,.05,None),(nv,.2,"nuvem"),(fu,.35,None),(pr,.6,None),(lj+ch,1,None)],"")
def rua_bairro(t="tarde"):
    d=t!="day"; a=(_gr("#6a62d8","#ffd59a",-100,1250,"#ff9a8a")+solz(300,960,110,"#ffd08a")) if d else (_gr("#48aef2","#dcf4ff",-100,1250)+solz(240,300,80))
    nv=nuvem(760,360,1.1,"#ffe2d4" if d else "#fff")+nuvem(200,520,.7,"#ffe2d4" if d else "#fff")
    mo="".join(R_(x,y,w,150,c,4,5)+R_(x+24,y+36,40,44,"#ffe9a0" if d else "#cdeefc",4,4)+R_(x+w-62,y+50,38,100,esc(c,.4),4,4)+R_(x+w*.5,y-44,46,38,"#3a8ad8",6,4) for x,y,w,c in((-160,950,190,"#e08a5a"),(20,900,170,"#d9705a"),(170,960,200,"#f0b06a"),(360,880,180,"#c8604a"),(530,940,200,"#e5985a"),(720,890,180,"#d9705a"),(890,950,210,"#f0b06a"),(1090,900,180,"#c8604a"),(-60,790,180,"#f0b06a"),(260,770,170,"#d9705a"),(620,780,180,"#e08a5a"),(980,780,190,"#d9805a"),(120,670,160,"#c8604a"),(460,650,170,"#e5985a"),(800,660,170,"#f0b06a")))
    def casa(x,c,p,j): return R_(x,1010,360,360,c,0)+f'<rect x="{x+280}" y="1013" width="77" height="354" fill="{esc(c,.16)}"/>'+forma(f"M{x-24},1014 L{x+40},930 H{x+320} L{x+384},1014 Z","#c8604a","".join(f'<path d="M{x-24+k*26},930 v90" stroke="#8a3a2a" stroke-width="6"/>' for k in range(17)))+R_(x+40,1130,96,240,p,6)+f'<circle cx="{x+120}" cy="1256" r="7" fill="#ffd34a"/>'+R_(x+186,1120,124,110,"#ffe9a0" if d else "#cdeefc",5)+P_(f"M{x+248},1120 V1230 M{x+186},1174 H{x+310}",w=5)+R_(x+176,1232,144,20,"#a8663a",4)+"".join(G_(moita(0,0,.24,"#4aa04a",j),x+206+k*42,1234) for k in range(3))
    ch=R_(-320,1040,1720,330,"#c8a08a",0)+casa(-150,"#ffd34a","#3a7ad8","#ff7ab0")+casa(240,"#6ac8e8","#e5484d","#fff")+casa(630,"#ff9ab0","#2fa58a","#ffd34a")+casa(1020,"#a8e08a","#8a5ad8","#ff7ab0")
    ch+=R_(-320,1366,1720,90,"#d9d2cc",0)+R_(-320,1450,1720,20,"#a8a0a4",0)+R_(-320,1470,1720,700,"#8a8494",0)
    r=random.Random(5); ch+="".join(f'<path d="M{x+(j%2)*46},{1500+j*46} h70 v26 h-70 Z" fill="#9a94a4" stroke="#6e687a" stroke-width="4"/>' for j in range(10) for x in range(-300,1400,92))
    ch+=P_("M930,1440 V560",w=30)+P_("M930,1440 V560",w=18,c="#a89a94")+P_("M860,620 H1000 M876,680 H984",w=12)+R_(946,700,50,86,"#7a8296",10)
    fi=P_("M-300,560 Q300,700 890,618 M-300,620 Q320,760 900,680 M970,618 Q1200,680 1400,600 M960,680 Q1200,740 1400,670",w=4)
    band="".join(f'<path d="M{-40+k*62},{604+34*sin((k/14)*pi):.0f} h40 l-20,44 Z" fill="{("#ffd34a","#3aa85a","#3a7ad8","#ff7ab0")[k%4]}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>' for k in range(15))
    return Cen([(a,.05,None),(nv,.2,"nuvem"),(mo,.45,None),(ch+fi+band,1,None)],"")
def beach_day(sea_y=1050,shore=1350):
    a=_gr("#38a8f0","#e6f8ff",-100,sea_y+10)+solz(840,280,90); nv=nuvem(220,300,1.15)+nuvem(640,480,.8)+nuvem(980,620,.6)
    il=forma(f"M560,{sea_y+4} C620,{sea_y-90} 700,{sea_y-150} 780,{sea_y-110} C860,{sea_y-190} 980,{sea_y-90} 1060,{sea_y-60} C1160,{sea_y-90} 1260,{sea_y-20} 1400,{sea_y+4} Z","#5aa86a",f'<path d="M560,{sea_y+4} Q900,{sea_y-60} 1400,{sea_y+4} Z" fill="#3a7a58"/>',5)
    m=_gr("#1f8fd8","#5ad0e8",sea_y,shore+60)+P_(f"M-300,{sea_y} H1400",w=5)+"".join(f'<path d="M{x},{y} q22,-14 44,0 q22,14 44,0" stroke="#d8f6ff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>' for x,y in((90,sea_y+60),(420,sea_y+100),(760,sea_y+54),(960,sea_y+130),(230,sea_y+160),(620,sea_y+190)))
    m+=G_(forma("M-70,0 H70 L50,36 H-50 Z","#e5484d",'<path d="M-80,14 H80 V40 H-80 Z" fill="#fff"/>',5)+P_("M0,0 V-120",w=7)+forma("M8,-116 L70,-16 H8 Z","#fff",w=5)+forma("M-8,-96 L-52,-16 H-8 Z","#ffd34a",w=5),250,sea_y+16)
    q=f"M-320,{shore-14} C-160,{shore-50} 0,{shore+22} 180,{shore-10} C360,{shore-44} 540,{shore+24} 740,{shore-6} C920,{shore-38} 1120,{shore+20} 1400,{shore-20}"
    ch=f'<path d="{q} V{shore+60} H-320 Z" fill="#ffffff"/>'+P_(q,w=6,c="#a8e4f4")+forma(q.replace(str(shore-14),str(shore+26),1)+" V2100 H-320 Z","#f8dc9a",f'<path d="M-320,{shore} H1400 V{shore+54} H-320 Z" fill="#e0b878"/><path d="M-320,{shore+230} C200,{shore+180} 800,{shore+300} 1400,{shore+210} V2100 H-320 Z" fill="#ecc67c" opacity=".7"/>'+"".join(f'<circle cx="{(k*197)%1300-100}" cy="{shore+90+(k*83)%430}" r="5" fill="#c89a58"/>' for k in range(34)))
    ch+=G_(P_("M0,40 L-30,-250",w=18)+P_("M0,40 L-30,-250",w=8,c="#fff")+forma("M-200,-176 C-180,-300 60,-340 140,-240 Q100,-250 76,-216 Q30,-250 -20,-206 Q-70,-226 -110,-180 Q-150,-200 -200,-176 Z","#ff5a5f",'<path d="M-130,-150 Q-120,-280 -30,-300 Q-40,-240 -10,-190 Z M60,-190 Q70,-270 -10,-310 Q120,-310 150,-220 Z" fill="#fff"/>'),210,shore+140)
    ch+=G_(forma("M-90,-20 H90 L110,30 H-110 Z","#6ad0ff",'<path d="M-60,-40 h30 v90 h-40 Z M20,-40 h30 v90 h-26 Z" fill="#fff" opacity=".8"/>'),230,shore+196)+G_(E_(0,0,46,46,"#ffffff")+forma("M0,-46 A46,46 0 0 1 40,-23 L0,0 Z","#e5484d",w=4)+forma("M40,23 A46,46 0 0 1 0,46 L0,0 Z","#3a8ad8",w=4)+forma("M-40,23 A46,46 0 0 1 -40,-23 L0,0 Z","#ffd34a",w=4),880,shore+190)
    cq=lambda x,y,s,f:G_(P_("M0,60 C-20,-80 30,-240 90,-360",w=44)+P_("M0,60 C-20,-80 30,-240 90,-360",w=30,c="#b8804a")+"".join(f'<path d="M{-12+k*k*2.4:.0f},{20-k*60} l28,8" stroke="#7a4e2a" stroke-width="6"/>' for k in range(6))+"".join(f'<g transform="translate(92,-366) rotate({r})">'+forma("M0,0 C50,-60 140,-60 200,10 C150,-10 110,-4 90,14 C70,-6 30,-2 0,0 Z","#3fa04e",'<path d="M0,2 Q100,-50 190,6" stroke="#2a7038" stroke-width="5" fill="none"/>')+'</g>' for r in(-170,-130,-80,-34,8,48))+E_(84,-340,18,18,"#7a4a26",5)+E_(112,-338,18,18,"#7a4a26",5),x,y,s,0,f)
    return Cen([(a,.05,None),(nv,.2,"nuvem"),(il,.4,None),(m,.7,None),(ch,1,None)],cq(1060,1600,1.5,True))
def floresta(t="day"):
    n=t=="night"; a=(_gr("#0c1a3a","#2a4a6a")+estrelas(70,4,900)+lua(300,300,74)) if n else _gr("#9ae0f0","#f4ffd8",-100,1300)+solz(760,300,90)
    def k(c,passo,b,h,r,seed):
        q=random.Random(seed); o=f'<path d="M-320,{b} H1400 V{b-60} Q540,{b-130} -320,{b-50} Z" fill="{c}"/>'
        for i in range(int(1700//passo)):
            x=-260+i*passo+q.uniform(-24,24); hh=h*q.uniform(.75,1.15); rr=r*q.uniform(.85,1.15); y=b-hh
            o+=f'<path d="M{x-rr*.13:.0f},{b} L{x-rr*.08:.0f},{y:.0f} H{x+rr*.08:.0f} L{x+rr*.15:.0f},{b} Z" fill="{esc(c,.18)}"/>'+"".join(f'<circle cx="{x+dx*rr:.0f}" cy="{y+dy*rr:.0f}" r="{rr*k_:.0f}" fill="{c}"/>' for dx,dy,k_ in((0,-.5,.72),(-.6,.05,.62),(.6,.05,.62),(0,.2,.75)))+f'<path d="M{x-rr*.5:.0f},{y-rr*.5:.0f} q{rr*.3:.0f},{-rr*.4:.0f} {rr*.7:.0f},{-rr*.3:.0f}" stroke="{cla(c,.22)}" stroke-width="12" fill="none" stroke-linecap="round"/>'
        return o
    f1=k("#1e3a56" if n else "#bfe6b4",150,1310,430,120,1); f2=k("#18304a" if n else "#8fd08c",230,1330,300,140,2)
    g="#22483e" if n else "#6fbf4a"; tr="#4a3a4a" if n else "#9a6438"
    def tronco(x,w,fl=False): return G_(forma(f"M-{w},260 C-{w*.6:.0f},60 -{w*.7:.0f},-400 -{w*.8:.0f},-1700 H{w*.7:.0f} C{w*.6:.0f},-400 {w*.6:.0f},60 {w*1.2:.0f},260 Z",tr,f'<path d="M{w*.2:.0f},-1700 H{w*2} V300 H{w*.3:.0f} Z" fill="{esc(tr,.25)}"/><path d="M-{w*.4:.0f},-900 v160 M-{w*.2:.0f},-500 v220 M-{w*.45:.0f},-120 v140" stroke="{esc(tr,.35)}" stroke-width="9" stroke-linecap="round"/>')+E_(-w*.1,-360,w*.26,w*.36,esc(tr,.5),5),x,1300,1,0,fl)
    ch=tronco(60,70)+tronco(1010,84,True)+forma("M-320,1310 C-60,1270 240,1330 520,1296 C820,1262 1120,1330 1400,1290 V2100 H-320 Z",g,f'<path d="M-320,1560 C200,1480 700,1640 1400,1520 V2100 H-320 Z" fill="{esc(g,.2)}" opacity=".7"/>')
    ch+=forma("M430,1300 C520,1420 260,1560 160,2100 H820 C780,1640 640,1440 590,1296 Z","#6a5a5a" if n else "#e0b878",f'<path d="M560,1290 C640,1460 760,1600 800,2100 H900 V1290 Z" fill="#000" opacity=".08"/>')
    cg=lambda x,y,s,c:G_(forma("M-20,40 C-14,10 -16,-10 -20,-20 H20 C16,-10 14,10 22,40 Z","#fff4e0")+forma("M-70,-10 C-70,-70 -30,-90 0,-90 C30,-90 70,-70 70,-10 Q0,14 -70,-10 Z",c,'<circle cx="-30" cy="-44" r="12" fill="#fff"/><circle cx="14" cy="-62" r="14" fill="#fff"/><circle cx="42" cy="-28" r="10" fill="#fff"/>'),x,y,s)
    ch+=moita(-20,1400,1.0,esc(g,.08))+moita(1080,1420,1.1,esc(g,.08))+moita(300,1330,.7,cla(g,.1),None if n else "#fff")+cg(190,1520,.9,"#e5484d")+cg(262,1548,.55,"#ff9a3a")+cg(900,1540,.8,"#b86ae8")+capim(1400,esc(g,.3),18,7)
    lz="" if n else "".join(f'<path d="M{700-k*150},-100 h90 L{520-k*240},1500 h-170 Z" fill="#fffbd0" opacity=".16"/>' for k in range(4))
    cp=forma("M-320,-200 H1400 V120 C1300,200 1240,110 1160,170 C1080,250 1000,120 900,160 C840,60 700,90 640,40 C520,90 420,30 340,120 C260,190 180,100 100,190 C20,260 -60,150 -140,220 C-220,230 -280,160 -320,190 Z","#1a3a34" if n else "#4a9a44",f'<path d="M-320,60 C100,180 700,-60 1400,60 V300 H-320 Z" fill="#000" opacity=".12"/>')
    return Cen([(a,.05,None),(f1,.35,None),(f2,.55,None),(ch+lz,1,None)],cp+moita(-20,1950,2.0,esc(g,.35))+moita(1110,1960,2.0,esc(g,.35)))
def fundo_mar():
    a=_gr("#2ab4e0","#0c3a78",-100,2020,"#1a7ac0")+"".join(f'<path d="M{160+k*220},-100 h110 L{60+k*250},1500 h-200 Z" fill="#d8fbff" opacity=".12"/>' for k in range(5))
    f="".join(f'<path d="M{x},1500 C{x+30},{1500-h} {x+140},{1470-h} {x+190},1500 Z" fill="#14589a"/>' for x,h in((-200,560),(60,300),(330,700),(640,380),(880,640),(1120,360)))
    cor=lambda x,y,s,c:G_(P_("M0,40 V-60 M0,-20 C-60,-30 -70,-80 -64,-130 M0,-40 C60,-50 70,-100 60,-150 M0,-60 C-10,-110 6,-150 0,-190 M-64,-80 l-34,-30 M62,-100 l32,-34",w=42)+P_("M0,40 V-60 M0,-20 C-60,-30 -70,-80 -64,-130 M0,-40 C60,-50 70,-100 60,-150 M0,-60 C-10,-110 6,-150 0,-190 M-64,-80 l-34,-30 M62,-100 l32,-34",w=29,c=c),x,y,s)
    alg=lambda x,y,h,c:forma(f"M{x-16},{y} C{x-60},{y-h*.3:.0f} {x+40},{y-h*.5:.0f} {x-14},{y-h} C{x+60},{y-h*.55:.0f} {x-10},{y-h*.3:.0f} {x+22},{y} Z",c,f'<path d="M{x},{y} C{x-30},{y-h*.3:.0f} {x+40},{y-h*.55:.0f} {x},{y-h*.9:.0f}" stroke="{cla(c,.3)}" stroke-width="6" fill="none"/>')
    ch="".join(alg(x,1440,h,c) for x,h,c in((70,520,"#2f9a6a"),(150,360,"#3fb07a"),(960,560,"#2f9a6a"),(1040,380,"#3fb07a"),(870,300,"#58c08a")))
    ch+=forma("M-320,1420 C-80,1370 200,1450 480,1410 C760,1370 1060,1450 1400,1400 V2100 H-320 Z","#f2d08a",'<path d="M-320,1600 C200,1540 800,1680 1400,1580 V2100 H-320 Z" fill="#c89a5a" opacity=".5"/>'+"".join(f'<path d="M{(k*230)%1300-100},{1480+(k*97)%360} q40,-16 80,0 t80,0" stroke="#c89a5a" stroke-width="7" fill="none" stroke-linecap="round"/>' for k in range(12)))
    ch+=cor(240,1460,1.0,"#ff6a8a")+cor(800,1450,1.15,"#ff9a3a")+cor(930,1500,.7,"#b86ae8")+cor(110,1510,.7,"#ffd34a")
    ch+=G_(forma("M0,-60 L16,-20 L58,-18 L25,8 L38,50 L0,26 L-38,50 L-25,8 L-58,-18 L-16,-20 Z","#ff8a4a","".join(f'<circle cx="{26*sin(k*1.257):.0f}" cy="{-26*cos(k*1.257):.0f}" r="6" fill="#ffd0a0"/>' for k in range(5))),640,1640,1.0,14)+G_(forma("M-70,20 C-90,-20 -60,-60 0,-60 C60,-60 90,-20 70,20 Q0,40 -70,20 Z","#7a8aa0",'<path d="M-80,10 Q0,40 80,0 V40 H-80 Z" fill="#4a5a78"/>'),400,1530,1.1)
    bo="".join(E_((k*173)%1100,120+(k*331)%1250,r,r,"none",4,"#d8fbff",'opacity=".7"')+f'<circle cx="{(k*173)%1100-r*.3:.0f}" cy="{120+(k*331)%1250-r*.3:.0f}" r="{r*.25:.1f}" fill="#fff" opacity=".9"/>' for k,r in enumerate((14,22,10,18,28,12,16,24,11,20,13,17)))
    return Cen([(a,.05,None),(f,.45,None),(ch,1,None),(bo,.8,"balanco")],alg(20,2000,620,"#1f7a5a")+alg(1070,2000,700,"#1f7a5a"))
def espaco(planeta=True):
    a=_gr("#0a0a2a","#3a1a5a",-100,2020,"#1a1448")+'<ellipse cx="300" cy="700" rx="620" ry="260" fill="#6a3ab0" opacity=".22" transform="rotate(-24 300 700)"/><ellipse cx="800" cy="1100" rx="560" ry="220" fill="#2a6ac0" opacity=".2" transform="rotate(-24 800 1100)"/>'+estrelas(170,8,1950)
    b="".join(f'<path d="M{x},{y-r} Q{x},{y} {x+r},{y} Q{x},{y} {x},{y+r} Q{x},{y} {x-r},{y} Q{x},{y} {x},{y-r} Z" fill="#fff"/>' for x,y,r in((180,340,34),(900,620,26),(120,1180,22),(960,1420,36),(560,190,20)))
    m=G_(E_(0,0,130,130,"#f0a05a")+forma("M-130,0 A130,130 0 1 1 130,0 A130,130 0 1 1 -130,0 Z","#f0a05a",'<path d="M-140,-60 Q0,-20 140,-70 V-30 Q0,20 -140,-20 Z M-140,30 Q0,70 140,20 V60 Q0,110 -140,70 Z" fill="#d9783a"/><path d="M40,-140 C160,-60 140,100 20,140 H160 V-140 Z" fill="#2a1838" opacity=".25"/>')+P_("M-126,34 C-250,70 -240,120 -60,84 C90,54 250,-20 236,-58 C226,-80 180,-70 128,-44",w=26)+P_("M-126,34 C-250,70 -240,120 -60,84 C90,54 250,-20 236,-58 C226,-80 180,-70 128,-44",w=14,c="#ffe0a0"),840,360,.95)
    m+=G_(forma("M-80,0 A80,80 0 1 1 80,0 A80,80 0 1 1 -80,0 Z","#8ad0c8",'<circle cx="-24" cy="-20" r="18" fill="#5aa8a0"/><circle cx="26" cy="24" r="24" fill="#5aa8a0"/><circle cx="20" cy="-40" r="11" fill="#5aa8a0"/><path d="M20,-90 C100,-40 90,60 10,90 H100 V-90 Z" fill="#2a1838" opacity=".25"/>'),190,820,.9)
    ch="" if not planeta else forma("M-320,1470 C0,1380 300,1350 540,1350 C800,1350 1100,1390 1400,1480 V2100 H-320 Z","#c8c4dc",'<path d="M-320,1700 C200,1600 900,1640 1400,1740 V2100 H-320 Z" fill="#8a84b0" opacity=".6"/>')+"".join(E_(x,y,r,r*.36,"#9a94bc",6)+f'<path d="M{x-r*.7:.0f},{y+r*.1:.0f} Q{x},{y+r*.34:.0f} {x+r*.7:.0f},{y+r*.1:.0f}" stroke="#ece8fa" stroke-width="6" fill="none"/>' for x,y,r in((150,1520,90),(880,1500,110),(520,1690,140),(1010,1730,80),(120,1780,100),(420,1420,46),(700,1416,34)))
    return Cen([(a,.03,None),(b,.12,None),(m,.3,"balanco"),(ch,1,None)],"")
def montanha_neve():
    a=_gr("#4aa4ee","#e8f8ff",-100,1300)+solz(230,270,80); nv=nuvem(760,330,1.0)+nuvem(300,560,.7)
    mt=lambda x,w,h,c:forma(f"M{x-w},1320 L{x-w*.3:.0f},{1320-h*.66:.0f} L{x},{1320-h} L{x+w*.36:.0f},{1320-h*.58:.0f} L{x+w},1320 Z",c,f'<path d="M{x},{1320-h-20} L{x+w*.1:.0f},{1320-h*.5:.0f} L{x-w*.1:.0f},{1320-h*.3:.0f} L{x+w*.2:.0f},1330 H{x+w+20} V{1320-h} Z" fill="{esc(c,.22)}"/><path d="M{x},{1320-h-20} L{x-w*.36:.0f},{1320-h*.62:.0f} L{x-w*.2:.0f},{1320-h*.68:.0f} L{x-w*.08:.0f},{1320-h*.58:.0f} L{x+w*.08:.0f},{1320-h*.7:.0f} L{x+w*.24:.0f},{1320-h*.6:.0f} L{x+w*.4:.0f},{1320-h*.56:.0f} Z" fill="#fff"/>')
    p=lambda x,y,s:G_(R_(-14,-20,28,40,"#8a5a36",0)+"".join(forma(f"M{-w},{y0} L0,{y0-120} L{w},{y0} Q0,{y0+22} {-w},{y0} Z","#2f8a5a",f'<path d="M0,{y0-130} L{w*.5:.0f},{y0-58} L{w*.2:.0f},{y0-66} L0,{y0-52} L{-w*.24:.0f},{y0-68} L{-w*.5:.0f},{y0-56} Z" fill="#fff"/>') for w,y0 in((96,-16),(78,-86),(58,-152))),x,y,s)
    ch=forma("M-320,1300 C0,1240 260,1330 540,1290 C820,1250 1100,1330 1400,1270 V2100 H-320 Z","#f8fcff",'<path d="M-320,1520 C200,1440 760,1600 1400,1480 V2100 H-320 Z" fill="#cfe2f5" opacity=".8"/><path d="M200,1400 q90,-30 180,0 M760,1440 q80,-26 170,0" stroke="#cfe2f5" stroke-width="10" fill="none" stroke-linecap="round"/>')+p(80,1370,1.15)+p(210,1340,.75)+p(1000,1390,1.25)+p(860,1346,.7)
    ch+=G_(E_(0,40,64,58,"#fff")+E_(0,-46,44,42,"#fff")+f'<circle cx="-14" cy="-54" r="6" fill="{OL}"/><circle cx="14" cy="-54" r="6" fill="{OL}"/>'+forma("M0,-46 L44,-38 L0,-32 Z","#ff9a3a",w=4)+P_("M-40,-12 Q0,10 40,-12",w=20)+P_("M-40,-12 Q0,10 40,-12",w=11,c="#e5484d")+P_("M-60,20 L-116,-14 M60,20 L116,-14",w=8,c="#7a4a26")+R_(-34,-94,68,14,"#2b2833",4,5)+R_(-22,-130,44,40,"#2b2833",4,5),230,1500,.95)
    return Cen([(a,.05,None),(nv,.2,"nuvem"),(mt(180,420,560,"#9ab4d8")+mt(980,460,620,"#9ab4d8"),.4,None),(mt(560,520,800,"#7a96c8"),.6,None),(ch,1,None)],"")
def parque_diversoes(t="night"):
    a=_gr("#1a1450","#ff7a9a",-100,1350,"#6a3aa0")+estrelas(80,6,800); r=300; X,Y=720,800
    rg=P_(f"M{X},{Y} L{X-170},1330 M{X},{Y} L{X+170},1330",w=28)+P_(f"M{X},{Y} L{X-170},1330 M{X},{Y} L{X+170},1330",w=16,c="#8a5ad8")+f'<circle cx="{X}" cy="{Y}" r="{r}" fill="none" stroke="{OL}" stroke-width="26"/><circle cx="{X}" cy="{Y}" r="{r}" fill="none" stroke="#ff6a8a" stroke-width="14"/>'+"".join(f'<path d="M{X},{Y} L{X+r*sin(k*pi/5):.0f},{Y-r*cos(k*pi/5):.0f}" stroke="#ffd34a" stroke-width="8"/>' for k in range(10))+"".join(f'<circle cx="{X+r*sin(k*pi/15):.0f}" cy="{Y-r*cos(k*pi/15):.0f}" r="8" fill="#fff6c0"/>' for k in range(30))+E_(X,Y,34,34,"#ffd34a")
    rg+="".join(G_(P_("M0,0 V20",w=6)+forma("M-40,50 H40 Q38,94 0,94 Q-38,94 -40,50 Z",c)+P_("M-34,50 V24 M34,50 V24",w=6)+forma("M-48,26 Q0,-10 48,26 Z",cla(c,.3)),X+r*sin(k*pi/5),Y-r*cos(k*pi/5),.86) for k,c in enumerate(["#3a8ad8","#e5484d","#2fa58a","#ff9a3a","#8a5ad8"]*2))
    tenda=lambda x,c:forma(f"M{x-190},1090 L{x},940 L{x+190},1090 Z",c,"".join(f'<path d="M{x},930 L{x-200+k*100},1100 h50 Z" fill="#fff"/>' for k in range(4)))+R_(x-170,1090,340,260,_mix(c,"#ffffff",.75),0)+"".join(forma(f"M{x-190+j*47.5:.0f},1086 h47.5 v30 q-24,24 -47.5,0 Z",c if j%2 else "#fff",w=4) for j in range(8))+R_(x-150,1250,300,100,esc(c,.2),6)+P_(f"M{x},940 v-60",w=7)+forma(f"M{x},880 l54,18 l-54,20 Z","#ffd34a",w=5)
    ch=tenda(140,"#e5484d")+tenda(960,"#3a8ad8")+G_(hamburguer(0,0,.42),80,1220)+G_(batata_frita(0,0,.42),190,1212)+G_(suco(0,0,.4),930,1214)+G_(bolo(0,0,.42),1030,1212)
    ch+=R_(-320,1346,1720,800,"#5a4a86",0)+"".join(f'<path d="M{540+(k-4)*60},1350 L{540+(k-4)*330},2100" stroke="#4a3a72" stroke-width="6"/>' for k in range(9))+"".join(f'<path d="M-320,{y} H1400" stroke="#4a3a72" stroke-width="6"/>' for y in(1410,1500,1630,1810))
    lz=P_("M-300,560 Q100,760 540,600 T1400,560",w=5)+"".join(f'<circle cx="{x}" cy="{640+56*sin((x+300)/270):.0f}" r="24" fill="{c}" opacity=".35"/>'+E_(x,round(640+56*sin((x+300)/270)),12,15,c,4) for x,c in((-60+k*110,("#ffe45c","#ff8ab0","#6ad0ff","#8af0a0")[k%4]) for k in range(11)))
    return Cen([(a,.05,None),(_silh(12,"#4a2a80",1360,120,330),.35,None),(rg,.6,None),(ch+lz,1,None)],"")
# =================================================================== internas
def _janela(x,y,w,h,noite=False,cort=None):
    _k[0]+=1;i=f"jn{_k[0]}"; o=f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{i})">'+(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1c2458"/>'+lua(x+w*.7,y+h*.3,h*.1)+"".join(f'<circle cx="{x+(k*53)%w}" cy="{y+(k*37)%h}" r="3" fill="#fff"/>' for k in range(12)) if noite else f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#8adcf8"/>'+nuvem(x+w*.35,y+h*.35,w/520)+f'<path d="M{x},{y+h*.72} q{w*.25},{-h*.16} {w*.5},0 t{w*.5},0 V{y+h} H{x} Z" fill="#6cc24a"/><path d="M{x+w*.1},{y+h} l{w*.4},{-h} h{w*.12} l{-w*.4},{h} Z" fill="#fff" opacity=".3"/>')+'</g>'
    o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{OL}" stroke-width="30"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#fff" stroke-width="18"/>'+P_(f"M{x+w/2},{y} V{y+h} M{x},{y+h/2} H{x+w}",w=16)+P_(f"M{x+w/2},{y} V{y+h} M{x},{y+h/2} H{x+w}",w=7,c="#fff")
    if cort: o+=P_(f"M{x-70},{y-44} H{x+w+70}",w=20)+P_(f"M{x-70},{y-44} H{x+w+70}",w=9,c="#d9a05a")+"".join(forma(f"M{x+w/2+k*(w/2+56):.0f},{y-44} H{x+w/2+k*(w/2-40):.0f} C{x+w/2+k*(w/2-30):.0f},{y+h*.5:.0f} {x+w/2+k*(w/2+10):.0f},{y+h*.6:.0f} {x+w/2+k*(w/2+4):.0f},{y+h+60} H{x+w/2+k*(w/2+66):.0f} Z",cort,f'<path d="M{x+w/2+k*(w/2+34):.0f},{y-50} V{y+h+70} M{x+w/2+k*(w/2+4):.0f},{y-50} L{x+w/2+k*(w/2+22):.0f},{y+h+70}" stroke="{esc(cort)}" stroke-width="7"/>') for k in(-1,1))
    return o
def _luz(x,w,y): return f'<path d="M{x},{y} h{w} L{x+w+260},1960 h{-w-200} Z" fill="#fff6c8" opacity=".13"/>'
def cozinha_retro():
    pa=_gr("#ffe6b0","#ffd08a",-100,1400)+"".join(f'<rect x="{x}" y="{y}" width="58" height="58" rx="6" fill="{("#fff3d8","#bfeae0")[((x+300)//66+(y//66))%2]}" stroke="#e8c890" stroke-width="3"/>' for x in range(-300,1400,66) for y in range(858,1130,66))
    pa+=_janela(330,400,340,330,cort="#ff8a7a")
    pr=R_(-60,470,290,24,"#a8663a",5)+"".join(R_(x,470-h,w,h,c,8,5)+R_(x-3,470-h-14,w+6,18,"#a8663a",4,5) for x,w,h,c in((-30,54,74,"#ffd34a"),(40,54,92,"#e5484d"),(110,54,66,"#6cc24a")))+moita(196,470,.42)
    ex=forma("M740,380 H1000 L960,300 V-100 H780 V300 Z","#d8dee8",'<path d="M900,-100 h120 v500 h-70 Z" fill="#9aa4b8" opacity=".5"/>')+R_(720,376,300,34,"#b8c2d2",6)
    fo=R_(730,1130,300,330,"#f4f6fa",12)+R_(756,1216,248,190,"#3a3644",12)+f'<path d="M776,1380 l110,-150 h40 l-110,150 Z" fill="#fff" opacity=".25"/>'+P_("M770,1192 H990",w=14)+P_("M770,1192 H990",w=6,c="#c9ced9")+"".join(E_(x,1160,12,12,"#e5484d",4) for x in(770,820,940,990))+R_(720,1104,320,30,"#c9ced9",6)
    pan=G_(P_("M100,-10 H196",w=20)+P_("M100,-10 H196",w=9,c="#5a3a2a")+forma("M-100,-50 H100 V20 Q100,40 80,40 H-80 Q-100,40 -100,20 Z","#e5484d",'<path d="M-110,16 H110 V50 H-110 Z" fill="#8a1a24" opacity=".5"/><path d="M-76,-30 V14" stroke="#fff" stroke-width="10" opacity=".6"/>')+E_(0,-52,104,16,"#c93038")+E_(0,-74,14,11,"#2b2833",4),850,1064,.9)
    ba=R_(-320,1130,1720,330,"#2fb8a8",0)+R_(1036,1100,360,40,"#fff6e4",6)+"".join(R_(x,1170,190,250,"#48cabb",12)+R_(x+22,1192,146,206,"#2fb8a8",8,4)+E_(x+(160 if k%2 else 30),1290,9,9,"#ffd34a",4) for k,x in enumerate((-280,-70,140,350)))+R_(570,1170,130,250,"#48cabb",12)+"".join(P_(f"M600,{y} h70",w=10) for y in(1220,1290,1360))+R_(-320,1100,1050,40,"#fff6e4",6)+f'<rect x="-320" y="1138" width="1040" height="16" fill="#1a8a7e"/>'
    ob=G_(coffee(0,0,.6),120,1052)+G_(forma("M-90,0 H90 C84,60 40,70 0,70 C-40,70 -84,60 -90,0 Z","#fff",'<path d="M-100,20 H100 V34 H-100 Z" fill="#3a8ad8"/>'),340,1036)+"".join(E_(x,y,28,27,c,5) for x,y,c in((300,1024,"#e5484d"),(350,1012,"#ff9a3a"),(394,1026,"#6cc24a")))
    gl=R_(-250,640,250,480,"#ff6a72",30)
    ch=R_(-320,1454,1720,700,"#fff6e8",0)+"".join(f'<path d="M{540+(x-540)*(1+j*.16):.0f},{1458+j*72+j*j*5} H{540+(x+120-540)*(1+j*.16):.0f} L{540+(x+120-540)*(1+(j+1)*.16):.0f},{1458+(j+1)*72+(j+1)**2*5} H{540+(x-540)*(1+(j+1)*.16):.0f} Z" fill="#ff9a86"/>' for j in range(7) for x in range(-300+(j%2)*120,1400,240))+P_("M-320,1457 H1400",w=6)
    return Cen([(pa+pr+ex,.8,None),(ba+fo+pan+ob+ch+_luz(370,240,1470),1,None)],"")
def kitchen(dark=False):
    c=cozinha_retro(); return c if not dark else Cen(c.camadas+[('<rect x="-320" y="-200" width="1720" height="2400" fill="#0a1040" opacity=".62"/>',1,None)])
def sala_estar(noite=False):
    p="#5a6ab0" if noite else "#8ad0c0"; pa=_gr(p,esc(p,.12),-100,1400)+"".join(f'<path d="M{x},-100 V1300" stroke="{cla(p,.16)}" stroke-width="34"/>' for x in range(-280,1400,110))+_janela(130,420,320,400,noite,"#ffb04a")
    q=lambda x,y,w,h,d:R_(x,y,w,h,"#a8663a",6)+R_(x+16,y+16,w-32,h-32,"#fff",2,4)+d
    pa+=q(610,430,180,220,G_(P_("M-40,40 L0,-30 L40,40 Z",f="#6cc24a",w=4)+E_(30,-40,14,14,"#ffd34a",4),700,550))+q(830,480,160,160,f'<path d="M910,592 C870,566 876,530 900,534 Q910,538 910,548 Q910,538 922,534 C946,530 950,566 910,592 Z" fill="#e5484d" stroke="{OL}" stroke-width="4"/>')
    ch=R_(-320,1330,1720,34,"#fff",0)+R_(-320,1362,1720,800,"#d99a5a",0)+"".join(f'<path d="M-320,{y} H1400" stroke="#a86a34" stroke-width="5"/>' for y in(1420,1500,1600,1730,1880))+"".join(f'<path d="M{(k*313)%1500-200},{(1362,1420,1500,1600,1730)[k%5]} v{(58,80,100,130,150)[k%5]}" stroke="#a86a34" stroke-width="5"/>' for k in range(16))
    ch+=f'<ellipse cx="540" cy="1640" rx="520" ry="130" fill="#e5484d" stroke="{OL}" stroke-width="7"/><ellipse cx="540" cy="1640" rx="430" ry="100" fill="none" stroke="#ffd34a" stroke-width="14"/><ellipse cx="540" cy="1640" rx="330" ry="70" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="26 20"/>'
    so="#5a7ae0"; ch+=P_("M250,1450 V1490 M830,1450 V1490",w=22)+forma("M190,1110 Q190,1030 270,1030 H810 Q890,1030 890,1110 V1400 H190 Z",so,f'<path d="M540,1020 V1300" stroke="{esc(so)}" stroke-width="8"/><path d="M250,1064 H480 M600,1064 H820" stroke="#fff" stroke-width="12" opacity=".3" stroke-linecap="round"/>')+R_(230,1250,304,100,cla(so,.18),30)+R_(546,1250,304,100,cla(so,.18),30)+R_(200,1340,680,110,so,16)
    ch+="".join(forma(f"M{x},1200 Q{x},1140 {x+60},1140 Q{x+120},1140 {x+120},1200 V1450 H{x} Z",esc(so,.06),f'<path d="M{x+30},1170 q30,-14 56,0" stroke="#fff" stroke-width="9" opacity=".35" fill="none" stroke-linecap="round"/>') for x in(120,840))+G_(R_(-60,-60,120,120,"#ffd34a",22)+P_("M-30,-30 L30,30 M30,-30 L-30,30",w=6,c="#e59a1e"),340,1230,1,-14)+G_(R_(-56,-56,112,112,"#ff8ab0",22),750,1236,1,12)
    lu=G_((('<circle cx="0" cy="-520" r="260" fill="#ffe28a" opacity=".28"/>') if noite else "")+E_(0,10,60,14,"#454a63")+R_(-7,-480,14,490,"#454a63",3)+forma("M-90,-440 H90 L56,-580 H-56 Z","#ffe9a0",'<path d="M20,-590 h90 v160 h-60 Z" fill="#e5a84a" opacity=".4"/>'),1010,1440)
    pl=G_(forma("M0,-60 C-110,-120 -130,-240 -90,-300 C-50,-240 -20,-160 0,-60 C-10,-180 20,-290 80,-330 C100,-250 60,-140 0,-60 C40,-130 100,-170 150,-170 C140,-110 80,-70 0,-60 Z","#3fa04e",'<path d="M-4,-70 C-40,-150 -70,-220 -88,-280 M0,-70 C10,-170 50,-260 76,-310 M6,-66 C50,-110 100,-140 140,-160" stroke="#2a7038" stroke-width="6" fill="none"/>')+forma("M-70,-66 H70 L50,50 H-50 Z","#ff8a4a",'<path d="M20,-70 H80 V60 H14 Z" fill="#a84a1a" opacity=".35"/>')+R_(-80,-84,160,30,"#ff8a4a",6),40,1440)
    return Cen([(pa,.8,None),(ch+lu+pl+("" if noite else _luz(170,240,1370)),1,None)],"")
def quarto(noite=False):
    p="#3f4a9a" if noite else "#b8a0f0"; pa=_gr(p,esc(p,.1),-100,1400)+"".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{cla(p,.3)}"/>' for x in range(-280,1400,120) for y in range(40+(((x+280)//120)%2)*70,1300,140))+_janela(600,420,320,340,noite,"#ff8ab0")
    pa+=R_(120,470,220,280,"#2a2a6a",8)+G_(forma("M0,-90 C40,-50 40,20 30,60 H-30 C-40,20 -40,-50 0,-90 Z","#fff",'<circle cx="0" cy="-14" r="16" fill="#6ad0ff"/>',5)+forma("M-30,30 L-60,76 L-24,60 Z","#e5484d",w=4)+forma("M30,30 L60,76 L24,60 Z","#e5484d",w=4)+forma("M-18,62 Q0,130 18,62 Z","#ffb52e",w=4),230,610,1,14)
    pa+=R_(-120,860,420,24,"#a8663a",5)+"".join(R_(-90+k*38,860-h,32,h,c,3,5) for k,(h,c) in enumerate(((120,"#e5484d"),(140,"#3a8ad8"),(110,"#ffd34a"),(130,"#2fa58a"),(118,"#ff8a4a"),(140,"#8a5ad8"))))+G_(E_(0,0,46,46,"#6ad0ff")+f'<path d="M-30,-20 q20,-20 40,-6 q-4,24 -24,24 Z M0,14 q24,-10 34,6 q-14,20 -30,18 Z" fill="#6cc24a"/>'+P_("M-20,50 H20",w=10),226,808)
    ch=R_(-320,1330,1720,30,"#fff",0)+R_(-320,1358,1720,800,"#e0a870",0)+"".join(f'<path d="M-320,{y} H1400" stroke="#b07a44" stroke-width="5"/>' for y in(1430,1520,1640,1790))+f'<ellipse cx="420" cy="1690" rx="420" ry="110" fill="#6ad0ff" stroke="{OL}" stroke-width="7"/><ellipse cx="420" cy="1690" rx="330" ry="78" fill="#a8e6ff"/>'
    ca=R_(980,1040,70,440,"#a8663a",16)+R_(300,1160,50,320,"#a8663a",14)+R_(330,1290,680,130,"#fff",10)+forma("M330,1250 H820 Q850,1250 850,1290 V1430 H330 Z","#5a8af0","".join(f'<path d="M{360+((k*97)%470)},{1282+((k*53)%130)} l7,14 15,2 -11,11 3,15 -14,-7 -14,7 3,-15 -11,-11 15,-2 Z" fill="#ffe45c"/>' for k in range(11)))+forma("M826,1210 Q900,1180 976,1210 Q990,1260 972,1296 H830 Q812,1250 826,1210 Z","#fff",'<path d="M810,1270 Q900,1300 1000,1260 V1310 H810 Z" fill="#d0d8ea"/>')+R_(320,1420,700,36,"#8a5230",6)
    cm=R_(70,1250,190,230,"#c98a52",8)+R_(90,1276,150,76,"#dba06a",6,4)+R_(90,1372,150,76,"#dba06a",6,4)+E_(165,1314,8,8,"#ffd34a",4)+E_(165,1410,8,8,"#ffd34a",4)+G_((f'<circle cx="0" cy="-110" r="170" fill="#ffe28a" opacity=".32"/>' if noite else "")+R_(-8,-70,16,70,"#454a63",3)+E_(0,0,36,10,"#454a63")+forma("M-54,-66 H54 L32,-150 H-32 Z","#ffe9a0"),165,1244)
    return Cen([(pa,.8,None),(ch+ca+cm+("" if noite else _luz(640,240,1370)),1,None)],"")
def lanchonete():
    pa=_gr("#ffe9c8","#ffcf9a",-100,1400)+"".join(f'<rect x="{x}" y="{y}" width="60" height="60" fill="{("#e5484d","#ffffff")[((x+300)//60+(y//60))%2]}"/>' for x in range(-300,1400,60) for y in range(1000,1120,60))+P_("M-320,1000 H1400 M-320,1120 H1400",w=6)
    pa+=R_(120,330,840,330,"#2b2833",16)+f'<text x="540" y="402" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="54" fill="#ffd34a">LANCHES</text>'+"".join(G_(F(0,0,.52),x,490)+f'<text x="{x}" y="620" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="36" fill="#fff">{v}</text>' for F,x,v in((hamburguer,230,"R$ 18"),(coxinha,440,"R$ 7"),(pastel,640,"R$ 9"),(suco,850,"R$ 8")))
    lz="".join(P_(f"M{x},-100 V{y}",w=6)+forma(f"M{x-70},{y+60} C{x-66},{y} {x-30},{y-14} {x},{y-14} C{x+30},{y-14} {x+66},{y} {x+70},{y+60} Z","#2fb8a8")+f'<path d="M{x-60},{y+62} L{x-190},{y+640} H{x+190} L{x+60},{y+62} Z" fill="#fff3b0" opacity=".10"/>'+E_(x,y+64,30,17,"#fff3b0",5) for x,y in((60,130),(1020,130)))
    ba=R_(-320,1150,1720,330,"#e5484d",0)+"".join(f'<path d="M{x},1190 V1450" stroke="#b02a34" stroke-width="10"/>' for x in range(-280,1400,70))+f'<rect x="-320" y="1186" width="1720" height="16" fill="#fff"/>'+R_(-320,1116,1720,50,"#fff6e4",8)+R_(60,900,330,220,"#dff4fb",10,6,.75)+"".join(G_(bolo(0,0,.44,False),x,1056) for x in(150,300))+G_(coffee(0,0,.55),560,1072)+G_(R_(-90,-90,180,120,"#5a6080",10)+R_(-66,-70,132,50,"#a8f0c0",4,4)+R_(-104,24,208,26,"#454a63",6),840,1070)
    ch=R_(-320,1474,1720,700,"#d8dce8",0)+"".join(f'<path d="M{540+(x-540)*(1+j*.18):.0f},{1478+j*76+j*j*6} H{540+(x+130-540)*(1+j*.18):.0f} L{540+(x+130-540)*(1+(j+1)*.18):.0f},{1478+(j+1)*76+(j+1)**2*6} H{540+(x-540)*(1+(j+1)*.18):.0f} Z" fill="#4a4e6a"/>' for j in range(6) for x in range(-300+(j%2)*130,1400,260))+P_("M-320,1476 H1400",w=6)
    ch+="".join(G_(P_("M0,-30 V120",w=22)+P_("M0,-30 V120",w=11,c="#c9ced9")+E_(0,124,64,16,"#9aa4b8")+R_(-76,-70,152,44,"#ffd34a",20),x,1440) for x in(130,950))
    return Cen([(pa,.8,None),(lz,.9,None),(ba+ch,1,None)],"")
def sala_aula():
    pa=_gr("#fff0c8","#ffdc9a",-100,1400)+R_(150,440,780,430,"#a8663a",10)+R_(176,466,728,378,"#2f7a5a",4)+'<g font-family="Poppins" font-weight="700" fill="#f4fff4" opacity=".92"><text x="220" y="560" font-size="64">2 + 2 = 4</text><text x="220" y="650" font-size="44">E = m · c²</text></g>'+G_('<path d="M-90,0 A90,90 0 1 1 90,0 A90,90 0 1 1 -90,0 M-90,0 H90 M0,-90 V90 M-60,-66 Q0,-30 60,-66 M-60,66 Q0,30 60,66" stroke="#f4fff4" stroke-width="7" fill="none" opacity=".9"/>',740,650)+R_(420,866,240,22,"#c9824a",4)+R_(450,850,60,14,"#fff",3,4)
    pa+=G_(E_(0,0,70,70,"#fff",8)+P_("M0,0 V-44 M0,0 H30",w=8)+f'<circle r="8" fill="#e5484d"/>',540,300)+"".join(forma(f"M{x},{140+20*sin(x):.0f} h56 l-28,62 Z",c) for x,c in((-100+k*82,("#e5484d","#ffd34a","#3a8ad8","#6cc24a")[k%4]) for k in range(15)))
    ch=R_(-320,1290,1720,30,"#c9824a",0)+R_(-320,1318,1720,800,"#d8a468",0)+"".join(f'<path d="M-320,{y} H1400" stroke="#a87038" stroke-width="5"/>' for y in(1390,1480,1600,1750))
    ch+=R_(90,1090,360,34,"#c9824a",6)+R_(116,1124,308,190,"#e0a060",4)+R_(140,1150,120,60,"#c9824a",4,4)+"".join(R_(120,1090-20*(k+1),110-k*8,20,c,4,4) for k,c in enumerate(("#e5484d","#3a8ad8","#ffd34a")))+G_(E_(0,0,42,40,"#e5484d",5)+P_("M0,-36 q4,-20 16,-24",w=6)+forma("M4,-44 q22,-20 38,-4 q-16,16 -38,4 Z","#6cc24a",w=4),360,1050)
    cr=lambda x,y,s:G_(P_("M-110,20 L-130,190 M110,20 L130,190 M-80,20 V150 M80,20 V150",w=18)+P_("M-110,20 L-130,190 M110,20 L130,190",w=7,c="#c9ced9")+R_(-150,-20,300,42,"#ffb84a",8)+f'<rect x="-90" y="-46" width="90" height="28" rx="3" fill="#fff" stroke="{OL}" stroke-width="5"/><rect x="24" y="-34" width="80" height="12" rx="4" fill="#3a8ad8" stroke="{OL}" stroke-width="4"/>',x,y,s)
    ch+=cr(860,1230,.8)
    return Cen([(pa,.8,None),(ch,1,None)],cr(120,1800,1.5)+cr(970,1800,1.5))
CENARIOS=dict(praca=praca,city=city,rua_bairro=rua_bairro,beach_day=beach_day,floresta=floresta,fundo_mar=fundo_mar,espaco=espaco,montanha_neve=montanha_neve,parque_diversoes=parque_diversoes,cozinha_retro=cozinha_retro,sala_estar=sala_estar,quarto=quarto,lanchonete=lanchonete,sala_aula=sala_aula)
