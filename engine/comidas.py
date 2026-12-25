"""Comidas redesenhadas (dez/2026), no mesmo acabamento dos animais e carros. Origem no centro; ~200 px em s=1."""
__all__=["coffee","cheese","sandwich","hamburguer","icon_food","pizza","coxinha","brigadeiro","pastel","acai","sorvete","bolo","prato_feito","batata_frita","hot_dog","melancia","banana","food","turkey","panettone","rabanada","wine_glass","beer_mug","steak","drumstick","cookies","water_glass","suco","churrasco"]
import math
from bichos import OL,P_,E_,G_,forma,esc,cla,olhos,boch
sin,cos,pi=math.sin,math.cos,math.pi
def _vapor(x,y,n=3,h=70):
    return "".join(P_(f"M{x+(k-(n-1)/2)*34:.0f},{y} q-16,{-h*.3:.0f} 0,{-h*.55:.0f} q16,{-h*.25:.0f} 0,{-h*.5:.0f}",w=9,c="#ffffff",x='opacity=".75"') for k in range(n))
def _prato(y=60,r=150,c="#ffffff"): return E_(0,y+8,r,30,esc(c,.18))+E_(0,y,r,30,c)+E_(0,y-2,r*.72,19,"#eef1f6",3,"#cfd6e2")
def _br(d,w=8,o=.5): return f'<path d="{d}" stroke="#fff" stroke-width="{w}" opacity="{o}" fill="none" stroke-linecap="round"/>'
def _pts(L,r,c): return "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{c}"/>' for a,b in L)
def coffee(x,y,s=1.0,steam=True,c="#ffffff"):
    o=P_("M72,-34 C124,-44 128,34 62,36",w=26)+P_("M72,-34 C124,-44 128,34 62,36",w=13,c=c)
    o+=forma("M-80,-66 H80 L68,58 Q64,82 38,82 H-38 Q-64,82 -68,58 Z",c,f'<path d="M30,-80 H100 V100 H-10 Q50,40 40,-60 Z" fill="{esc(c,.14)}"/><path d="M-90,-6 H90 V20 H-90 Z" fill="#e5484d"/>'+_br("M-58,-36 L-50,40",9,.9))
    o+=E_(0,-66,80,20,c)+E_(0,-63,66,13,"#5a2e18",3)+f'<ellipse cx="-14" cy="-66" rx="28" ry="5" fill="#a8683a"/>'
    return G_(o+(_vapor(0,-92) if steam else ""),x,y,s)
def cheese(x,y,s=1.0):
    o=forma("M-160,-28 L-96,-96 C-20,-92 100,-60 160,-10 V74 Q160,92 142,92 H-142 Q-160,92 -160,74 Z","#f7c93c",'<path d="M-170,-24 L170,-6 V-110 H-170 Z" fill="#ffe07a"/><path d="M-170,60 H170 V100 H-170 Z" fill="#d99a1e" opacity=".45"/>')
    o+=P_("M-158,-26 L158,-8",w=5)+"".join(E_(a,b,p,q,"#d9a01e",4) for a,b,p,q in((-90,36,24,22),(10,56,17,15),(84,26,22,20),(-20,14,11,10),(-60,-62,17,8),(34,-46,13,6)))
    return G_(o,x,y,s)
def sandwich(x,y,s=1.0):
    pao="#e8b566"; o=forma("M-170,60 H170 L156,100 Q152,108 142,108 H-142 Q-152,108 -156,100 Z",pao,'<path d="M-180,56 H180 V72 H-180 Z" fill="#fbe3b0"/>')
    o+=forma("M-172,34 q18,26 38,8 q20,26 40,4 q22,26 44,4 q22,24 44,2 q22,26 46,4 q20,24 42,2 q24,18 50,-12 V16 H-172 Z","#6cc24a")
    o+=forma("M-160,8 H160 V30 Q160,38 150,38 H-150 Q-160,38 -160,30 Z","#e5484d",_br("M-120,20 H60",6,.5))+forma("M-168,-14 H168 L140,10 L100,14 L70,36 L40,14 H-168 Z","#ffd34a")+forma("M-160,-36 H160 Q170,-26 160,-14 H-160 Q-170,-26 -160,-36 Z","#f59aa4")
    o+=forma("M-176,-38 C-176,-58 -40,-138 0,-148 C40,-138 176,-58 176,-38 Z","#fbe3b0",f'<path d="M-190,-34 C-170,-66 -40,-152 0,-162 C40,-152 170,-66 190,-34 L160,-34 C140,-60 40,-120 0,-130 C-40,-120 -140,-60 -160,-34 Z" fill="{pao}"/>'+_pts(((-50,-72),(30,-88),(70,-58),(-10,-60),(-90,-54)),4,"#e8c98a"))
    return G_(o,x,y,s*.95)
def hamburguer(x,y,s=1.0):
    o=forma("M-120,56 H120 V74 Q120,100 92,100 H-92 Q-120,100 -120,74 Z","#e59a3c",'<path d="M-130,86 H130 V110 H-130 Z" fill="#a85e1c" opacity=".5"/>')
    o+=forma("M-128,28 H128 Q136,46 122,58 H-122 Q-136,46 -128,28 Z","#7a4326",_pts(((-80,44),(-30,48),(30,42),(84,48)),5,"#5a2e18"))+forma("M-128,12 H128 L104,30 L76,30 L48,56 L20,30 H-128 Z","#ffc93a")
    o+=forma("M-116,-10 H116 V6 Q116,14 104,14 H-104 Q-116,14 -116,6 Z","#e5484d")+forma("M-136,-22 q20,34 42,12 q22,28 46,4 q24,26 48,2 q22,26 46,2 q24,24 46,-2 q18,14 38,-18 V-34 H-136 Z","#6cc24a")
    o+=forma("M-124,-26 C-128,-96 -70,-128 0,-128 C70,-128 128,-96 124,-26 Q122,-20 110,-20 H-110 Q-122,-20 -124,-26 Z","#f0a845",'<path d="M40,-140 C120,-120 140,-60 130,-10 H70 C100,-50 90,-100 40,-140 Z" fill="#a85e1c" opacity=".28"/>'+_br("M-86,-74 Q-66,-104 -24,-108",10,.55))
    o+="".join(f'<ellipse cx="{a}" cy="{b}" rx="8" ry="5" fill="#fff3cf" stroke="{OL}" stroke-width="2.5" transform="rotate({r} {a} {b})"/>' for a,b,r in((-54,-74,-30),(-8,-94,10),(44,-86,30),(18,-60,-10),(78,-54,40),(-80,-46,-40)))
    return G_(o,x,y,s)
def icon_food(x,y,s=1.0): return hamburguer(x,y,s*.5)
def pizza(x,y,s=1.0):
    o=forma("M-112,-74 C-40,-112 50,-110 116,-70 L14,130 Q4,142 -6,130 Z","#ffd257",'<path d="M20,150 L130,-80 H70 Z" fill="#e59a1e" opacity=".3"/>'+"".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#d9403a" stroke="{OL}" stroke-width="4"/><circle cx="{a-5}" cy="{b-6}" r="{r*.3}" fill="#f58a7a"/>' for a,b,r in((-44,-40,20),(38,-34,22),(-4,24,20),(6,86,13)))+'<path d="M-10,-60 q12,-14 24,0 M44,16 q-4,14 8,20 M-46,8 q12,-2 14,12" stroke="#3f9a3a" stroke-width="8" fill="none" stroke-linecap="round"/>')
    o+=P_("M-114,-76 C-40,-118 50,-116 118,-72",w=44)+P_("M-114,-76 C-40,-118 50,-116 118,-72",w=31,c="#e09a42")+_br("M-90,-92 C-40,-114 20,-116 60,-104",7,.45)+forma("M-62,24 C-58,50 -62,64 -54,66 C-44,64 -46,46 -40,58 L-48,52 Z","#ffd257",w=5)
    return G_(o,x,y,s)
def coxinha(x,y,s=1.0):
    o=forma("M0,-128 C20,-90 92,-40 92,32 C92,84 50,106 0,106 C-50,106 -92,84 -92,32 C-92,-40 -20,-90 0,-128 Z","#dd8a2e",'<path d="M30,-90 C100,-20 100,70 30,120 H110 V-90 Z" fill="#8a4a12" opacity=".3"/>'+_pts([(-40+((i*47)%96),-30+((i*61)%120)) for i in range(18)],4,"#f5b55a")+_pts([(-54+((i*59)%110),-10+((i*37)%104)) for i in range(12)],3.5,"#a85e1c")+_br("M-58,10 C-52,-26 -30,-50 -14,-70",10,.5))
    return G_(o,x,y,s)
def brigadeiro(x,y,s=1.0):
    import random; r=random.Random(4); o=forma("M-84,20 L-64,84 Q-60,92 -50,92 H50 Q60,92 64,84 L84,20 Z","#e5484d","".join(f'<path d="M{a},10 L{a*.8:.0f},100" stroke="#a82a30" stroke-width="6"/>' for a in range(-70,80,28)))
    o+=forma("M-82,18 C-90,-50 -44,-84 0,-84 C44,-84 90,-50 82,18 Q0,48 -82,18 Z","#5a2e1c",_br("M-52,-26 Q-40,-56 -10,-62",10,.3))
    for k in range(26):
        a,b=r.uniform(-66,66),r.uniform(-66,16)
        if a*a/72**2+(b+20)**2/52**2<1: o+=f'<rect x="{a-9:.0f}" y="{b-3:.0f}" width="18" height="7" rx="3.5" fill="{["#8a4a2a","#3a1c10","#a8663a"][k%3]}" transform="rotate({r.uniform(0,180):.0f} {a:.0f} {b:.0f})"/>'
    return G_(o,x,y,s)
def pastel(x,y,s=1.0):
    o=forma("M-130,40 C-130,-40 -60,-84 20,-80 C96,-76 134,-30 130,40 Q126,66 96,68 H-96 Q-126,66 -130,40 Z","#eeb04a","".join(f'<path d="M{-118+k*24},70 l8,-20" stroke="#a8661c" stroke-width="6" stroke-linecap="round"/>' for k in range(11))+_pts(((-60,-10),(-10,-40),(40,-14),(70,-34),(0,10),(-86,20),(88,10)),9,"#f9cf7e")+_pts(((-30,-22),(56,16),(20,-56)),6,"#c67f24")+_br("M-92,-10 C-76,-42 -40,-58 0,-62",9,.5))
    return G_(o,x,y,s)
def acai(x,y,s=1.0):
    o=forma("M-116,-14 H116 C112,60 70,96 0,96 C-70,96 -112,60 -116,-14 Z","#f7f4ee",'<path d="M40,-20 H130 V110 H0 C70,70 80,30 40,-20 Z" fill="#c9c2d6" opacity=".6"/><path d="M-120,20 Q0,50 120,20 V36 Q0,66 -120,36 Z" fill="#8a4ad8"/>')+E_(0,-14,116,34,"#4a1f5c")+forma("M-86,-20 C-80,-62 -30,-72 6,-66 C50,-70 84,-50 88,-18 Q0,14 -86,-20 Z","#5e2a74",_br("M-54,-38 Q-30,-56 0,-54",8,.3))
    o+="".join(f'<g transform="translate({a},{b}) rotate({r})">'+E_(0,0,21,16,"#ffeeb0",5)+'<circle r="4" fill="#d9b45a"/></g>' for a,b,r in((-54,-34,-10),(-16,-46,8),(22,-42,-6)))+forma("M54,-34 C46,-58 62,-70 74,-68 C90,-70 96,-52 86,-34 Q72,-18 54,-34 Z","#e5484d",_pts(((66,-50),(78,-44),(72,-32)),3,"#ffd257"),5)+_pts([(-70+((i*43)%130),-8-((i*17)%14)) for i in range(16)],4.5,"#d99a4a")
    return G_(o,x,y,s)
def sorvete(x,y,s=1.0):
    o=forma("M-58,10 H58 L8,140 Q0,152 -8,140 Z","#e8a552",'<path d="M-80,40 L40,150 M-60,10 L60,120 M-20,0 L80,90 M80,40 L-40,150 M60,10 L-60,120 M20,0 L-80,90" stroke="#a8661c" stroke-width="5"/>')
    for a,b,c in((-32,-22,"#ff9ac0"),(34,-22,"#8fe0c0"),(0,-78,"#fff0c8")): o+=forma(f"M{a-50},{b+18} C{a-62},{b-34} {a-26},{b-52} {a},{b-52} C{a+26},{b-52} {a+62},{b-34} {a+50},{b+18} q-12,18 -24,4 q-12,18 -26,2 q-14,16 -26,-2 q-14,12 -24,-4 Z",c,_br(f"M{a-30},{b-14} q6,-20 22,-24",8,.7))
    return G_(o+E_(6,-140,17,17,"#e5383b")+P_("M8,-156 q4,-20 22,-24",w=5),x,y,s)
def bolo(x,y,s=1.0,vela=True):
    o=_prato(86,150)+forma("M-112,-14 H112 V70 Q112,90 90,90 H-90 Q-112,90 -112,70 Z","#f5c98a",'<path d="M-120,26 H120 V46 H-120 Z" fill="#8a4a2a"/><path d="M60,-20 H130 V100 H60 Z" fill="#a8661c" opacity=".25"/>')
    o+=forma("M-118,-20 C-120,-52 -80,-60 0,-60 C80,-60 120,-52 118,-20 V8 q-14,24 -28,2 q-14,30 -30,2 q-14,22 -30,0 q-14,34 -30,2 q-16,22 -30,-2 q-14,30 -30,2 q-14,22 -28,-2 q-12,14 -12,-8 Z","#ff9ac0",_br("M-88,-40 Q-40,-50 20,-48",9,.6))+"".join(f'<rect x="{a}" y="{b}" width="14" height="6" rx="3" fill="{c}" transform="rotate({r} {a} {b})"/>' for a,b,c,r in((-70,-24,"#6ad0ff",20),(-30,-34,"#ffe45c",-30),(14,-24,"#5ad07a",40),(58,-36,"#fff",-10),(84,-20,"#6ad0ff",60)))
    if vela: o+=f'<rect x="-8" y="-116" width="16" height="58" rx="5" fill="#6ad0ff" stroke="{OL}" stroke-width="5"/>'+forma("M0,-160 C16,-142 16,-122 0,-120 C-16,-122 -16,-142 0,-160 Z","#ffb52e",E_(0,-128,6,8,"#fff3b0",0),5)
    return G_(o,x,y,s)
def prato_feito(x,y,s=1.0):
    o=_prato(40,176)+forma("M-140,36 C-140,-10 -100,-34 -62,-30 C-26,-28 -8,0 -10,38 Q-70,60 -140,36 Z","#ffffff",_pts([(-126+((i*37)%110),-16+((i*23)%56)) for i in range(20)],4,"#d9dde6"))+forma("M-22,42 C-20,4 14,-14 48,-8 C76,-4 84,20 80,44 Q28,62 -22,42 Z","#4a2418",_pts([(-8+((i*29)%78),4+((i*19)%40)) for i in range(12)],8,"#6e3a28")+_br("M4,8 q14,-10 30,-8",6,.35))
    o+=forma("M66,30 C74,-4 116,-14 138,6 C156,22 150,44 130,48 C104,54 72,52 66,30 Z","#b5613a",'<path d="M84,14 l40,24 M100,2 l36,26" stroke="#6e3418" stroke-width="6"/>')+E_(-10,-34,44,24,"#fff")+E_(-8,-36,18,14,"#ffb52e",4)+f'<circle cx="-13" cy="-41" r="4" fill="#fff" opacity=".8"/>'+forma("M88,-6 C92,-40 128,-44 142,-22 C140,0 112,6 88,-6 Z","#6cc24a")
    return G_(o+_vapor(-60,-54,2,60),x,y,s)
def batata_frita(x,y,s=1.0):
    o="".join(f'<g transform="translate({-60+k*17},{-6-((k*31)%44)}) rotate({-16+k*4.4:.0f})"><rect x="-10" y="-78" width="20" height="130" rx="4" fill="{["#ffd34a","#f7bb2e"][k%2]}" stroke="{OL}" stroke-width="5"/></g>' for k in range(8))
    return G_(o+forma("M-84,-12 Q0,34 84,-12 L64,104 Q62,114 50,114 H-50 Q-62,114 -64,104 Z","#e5383b",'<path d="M30,-10 H100 V120 H20 Z" fill="#8a1420" opacity=".3"/><circle cx="0" cy="58" r="26" fill="#ffd34a"/>'),x,y,s)
def hot_dog(x,y,s=1.0):
    o=forma("M-150,10 C-160,-40 -120,-54 0,-54 C120,-54 160,-40 150,10 Z","#d98f3c")+P_("M-140,-8 H140",w=62)+P_("M-140,-8 H140",w=49,c="#c8452e")+_br("M-130,-22 H120",7,.45)+P_("M-120,-14 q20,-22 40,0 t40,0 t40,0 t40,0 t40,0 t40,0",w=19)+P_("M-120,-14 q20,-22 40,0 t40,0 t40,0 t40,0 t40,0 t40,0",w=9,c="#ffd34a")
    return G_(o+forma("M-156,8 C-120,24 120,24 156,8 C166,60 130,78 0,78 C-130,78 -166,60 -156,8 Z","#eba84e",'<path d="M-170,58 H170 V90 H-170 Z" fill="#8a4a12" opacity=".3"/>'),x,y,s)
def melancia(x,y,s=1.0):
    return G_(forma("M-140,-44 H140 C136,50 80,100 0,100 C-80,100 -136,50 -140,-44 Z","#3f9a3a",'<path d="M-124,-60 H124 C120,40 70,84 0,84 C-70,84 -120,40 -124,-60 Z" fill="#eaf7c8"/><path d="M-110,-60 H110 C106,30 62,70 0,70 C-62,70 -106,30 -110,-60 Z" fill="#f2505a"/>'+"".join(f'<ellipse cx="{a}" cy="{b}" rx="6" ry="10" fill="{OL}" transform="rotate({-a*.3:.0f} {a} {b})"/>' for a,b in((-70,-14),(-30,-20),(12,-14),(56,-18),(-48,20),(-6,26),(34,20),(-4,-40)))),x,y,s)
def banana(x,y,s=1.0):
    return G_(forma("M-116,-44 C-90,30 -10,70 92,24 L104,40 C40,116 -90,96 -132,-28 Z","#ffdb3d",'<path d="M-130,-20 C-90,80 30,90 110,34 V120 H-140 Z" fill="#e59a1e" opacity=".45"/>'+_br("M-100,-6 C-70,40 -10,56 50,42",7,.6))+forma("M-116,-44 L-132,-28 L-142,-56 L-122,-66 Z","#8a5a2a",w=5)+forma("M92,24 L104,40 L116,30 L106,16 Z","#5a3a1e",w=5),x,y,s)
def food(x,y,s=1.0): return G_(banana(-120,-10,.55)+brigadeiro(0,0,.62)+acai(124,6,.6),x,y,s)
def turkey(x,y,s=1.0,steam=True,guilty=False):
    o=_prato(128,250)+"".join(E_(a,122,30,17,c,5) for a,c in((-190,"#6cc24a"),(-150,"#6cc24a"),(190,"#6cc24a"),(152,"#e5484d"),(-112,"#e5484d")))
    o+=forma("M-196,60 C-200,-50 -110,-104 0,-104 C110,-104 200,-50 196,60 C190,120 120,136 0,136 C-120,136 -190,120 -196,60 Z","#c9702a",'<path d="M60,-120 C200,-90 220,60 190,150 H40 C140,90 140,-40 60,-120 Z" fill="#6e3210" opacity=".3"/>'+_br("M-140,-10 C-120,-54 -70,-76 -20,-80",15,.45)+_pts([(-120+((i*67)%240),-50+((i*41)%130)) for i in range(16)],5,"#8a4214"))
    for k in(-1,1): o+=f'<g transform="scale({k},1)">'+P_("M196,-54 L226,-108",w=32)+P_("M196,-54 L226,-108",w=19,c="#fff6e6")+E_(222,-116,15,13,"#fff6e6",5)+E_(238,-104,14,12,"#fff6e6",5)+forma("M96,20 C96,-40 150,-86 200,-64 C226,-46 214,10 176,42 C142,66 100,60 96,20 Z","#d9803a",_br("M130,-6 Q144,-36 172,-44",10,.45))+'</g>'
    if guilty: o+=olhos(0,-10,44,24,"#5a3a2a","normal",(0,4))+P_("M-26,52 Q0,34 26,52",w=8)+P_("M-74,-56 L-30,-48 M74,-56 L30,-48",w=8)
    return G_(o+(_vapor(0,-124,3,90) if steam else ""),x,y,s)
def panettone(x,y,s=1.0):
    o=forma("M-104,-20 C-160,-60 -110,-170 0,-170 C110,-170 160,-60 104,-20 Z","#b8662e",'<path d="M40,-180 C140,-150 150,-60 100,0 H40 C90,-60 90,-130 40,-180 Z" fill="#5a2a10" opacity=".3"/>'+_br("M-94,-90 Q-70,-136 -20,-146",12,.45)+"".join(f'<rect x="{a}" y="{b}" width="18" height="13" rx="4" fill="{c}" stroke="{OL}" stroke-width="3" transform="rotate({r} {a} {b})"/>' for a,b,c,r in((-60,-80,"#e5484d",20),(-10,-116,"#6cc24a",-20),(44,-90,"#ffb52e",40),(10,-60,"#e5484d",0),(-84,-46,"#6cc24a",-30),(74,-50,"#e5484d",15))))
    return G_(o+forma("M-110,-28 q14,-16 28,0 q14,-16 28,0 q14,-16 28,0 q14,-16 28,0 q14,-16 28,0 q14,-16 28,0 q14,-16 28,0 q14,-16 24,0 L98,116 Q96,128 84,128 H-84 Q-96,128 -98,116 Z","#f7d27a","".join(f'<path d="M{a},-30 L{a*.88:.0f},130" stroke="#d9a03c" stroke-width="6"/>' for a in range(-84,100,28))+'<path d="M-120,40 H120 V76 H-120 Z" fill="#e5383b"/>'),x,y,s)
def rabanada(x,y,s=1.0):
    o=_prato(56,210)
    for a,b,r in((-88,-8,-12),(0,-22,4),(84,-6,10)): o+=f'<g transform="translate({a},{b}) rotate({r})">'+forma("M-64,-30 Q-64,-50 -44,-50 H44 Q64,-50 64,-30 V24 Q64,42 44,42 H-44 Q-64,42 -64,24 Z","#d98a34",'<path d="M-50,-36 H50 V26 H-50 Z" fill="#f5bb62"/>'+_pts([(-40+((i*31)%84),-30+((i*17)%52)) for i in range(16)],3.6,"#fff")+_pts([(-44+((i*37)%88),-28+((i*23)%52)) for i in range(9)],4,"#a85e1c"))+'</g>'
    return G_(o,x,y,s)
def wine_glass(x,y,s=1.0,c="#9a1e42"):
    o=P_("M0,14 V136",w=18)+P_("M0,14 V136",w=7,c="#eaf4fa")+E_(0,142,58,13,"#eaf4fa")+forma("M-66,-146 C-78,-60 -50,16 0,16 C50,16 78,-60 66,-146 Z","#e6f3fa",f'<path d="M-90,-74 Q-40,-86 0,-74 T90,-74 V30 H-90 Z" fill="{c}"/><path d="M-90,-74 Q-40,-86 0,-74 T90,-74 V-62 Q40,-52 0,-62 T-90,-62 Z" fill="{cla(c,.25)}"/>'+_br("M-46,-126 C-52,-80 -42,-40 -26,-18",10,.7))+E_(0,-146,66,12,"#f6fbff",5)
    return G_(o,x,y,s)
def beer_mug(x,y,s=1.0):
    o=P_("M78,-66 C150,-76 150,72 78,60",w=34)+P_("M78,-66 C150,-76 150,72 78,60",w=20,c="#eaf4fa")+forma("M-84,-110 H84 V110 Q84,126 66,126 H-66 Q-84,126 -84,110 Z","#f7b52e",'<path d="M30,-120 H100 V130 H30 Z" fill="#c67a10" opacity=".35"/><path d="M-100,96 H100 V130 H-100 Z" fill="#eaf4fa" opacity=".7"/>'+"".join(f'<rect x="{a}" y="-60" width="18" height="140" rx="9" fill="#ffd97a"/>' for a in(-56,-10,36))+_pts(((-34,40),(14,0),(-30,-20),(60,30),(20,64)),5,"#fff3cf"))
    return G_(o+forma("M-94,-96 C-120,-124 -92,-154 -66,-144 C-56,-174 -14,-176 0,-154 C18,-178 62,-170 66,-142 C96,-150 116,-118 92,-96 C92,-72 66,-74 62,-92 C40,-70 10,-74 4,-92 C-14,-70 -40,-40 -46,-88 C-60,-74 -90,-74 -94,-96 Z","#ffffff",'<path d="M-100,-92 H110 V-60 H-100 Z" fill="#dfe6f0"/>'),x,y,s)
def steak(x,y,s=1.0):
    o=forma("M-150,10 C-160,-60 -100,-92 -20,-88 C60,-90 150,-70 158,0 C164,70 100,100 40,84 C-20,72 -60,96 -100,80 C-134,70 -148,44 -150,10 Z","#fbe0d0",'<path d="M-134,8 C-140,-48 -90,-74 -18,-72 C58,-74 134,-56 140,2 C146,56 96,82 40,68 C-20,56 -60,80 -96,64 C-122,56 -132,36 -134,8 Z" fill="#c8443a"/><path d="M-90,-20 Q-40,-50 10,-30 M20,20 Q60,0 104,16 M-80,34 Q-50,16 -20,30" stroke="#f0a090" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return G_(o+E_(76,-26,30,23,"#fff6e6")+E_(76,-26,12,9,"#f0b8a0",4),x,y,s)
def drumstick(x,y,s=1.0,rot=-20):
    o=P_("M60,40 L128,92",w=36)+P_("M60,40 L128,92",w=23,c="#fff6e6")+E_(140,84,18,16,"#fff6e6")+E_(126,108,18,16,"#fff6e6")+f'<path d="M100,64 L126,92" stroke="#fff6e6" stroke-width="20"/>'+forma("M-116,-40 C-110,-100 -30,-112 20,-70 C62,-34 92,10 84,46 C74,72 30,66 -20,58 C-84,50 -122,10 -116,-40 Z","#cf7a30",'<path d="M-120,0 C-60,70 40,60 90,20 V90 H-120 Z" fill="#6e3210" opacity=".3"/>'+_br("M-86,-46 Q-66,-76 -26,-78",12,.5)+_pts(((-40,-20),(0,-34),(-10,14),(34,8),(-66,4)),5,"#8a4214"))
    return G_(o,x,y,s,rot+20)
def cookies(x,y,s=1.0,n=3):
    o=_prato(50,220)
    for k in range(n):
        a=(k-(n-1)/2)*104-(20 if n>2 else 0); o+=E_(a,4-10*(k%2),60,58,"#dd9a4c")+f'<circle cx="{a}" cy="{4-10*(k%2)}" r="46" fill="#efb46a"/>'+"".join(f'<ellipse cx="{a+p}" cy="{4-10*(k%2)+q}" rx="9" ry="8" fill="#5a2e1c"/>' for p,q in((-20,-18),(16,-24),(24,8),(-8,8),(-28,18),(8,30)))+_br(f"M{a-38},{-10} q8,-24 26,-30",7,.5)
    return G_(o+forma("M146,-150 H222 L214,34 Q212,46 200,46 H168 Q156,46 154,34 Z","#f0f6fb",'<path d="M130,-112 Q184,-100 240,-112 V60 H130 Z" fill="#fff"/><path d="M200,-160 H240 V60 H196 Z" fill="#c9d6e4" opacity=".6"/>'),x,y,s)
def water_glass(x,y,s=1.0,tip=0):
    return G_(forma("M-72,-112 H72 L56,104 Q54,116 42,116 H-42 Q-54,116 -56,104 Z","#eaf5fb",'<path d="M-90,-40 Q-40,-54 0,-40 T90,-40 V130 H-90 Z" fill="#62c0f2"/><path d="M-90,-40 Q-40,-54 0,-40 T90,-40 V-26 Q40,-16 0,-26 T-90,-26 Z" fill="#a8e0fa"/>'+_br("M-50,-88 L-40,70",10,.75))+E_(0,-112,72,12,"#f6fbff",5),x,y,s,tip)
def suco(x,y,s=1.0,c="#ff9a2e"):
    return G_(P_("M18,-60 L46,-176 H84",w=20)+P_("M18,-60 L46,-176 H84",w=9,c="#e5484d")+forma("M-70,-108 H70 L54,104 Q52,116 40,116 H-40 Q-52,116 -54,104 Z","#eaf5fb",f'<path d="M-90,-74 H90 V130 H-90 Z" fill="{c}"/><path d="M-90,-74 H90 V-60 H-90 Z" fill="{cla(c,.4)}"/><rect x="-34" y="-40" width="36" height="36" rx="7" fill="#fff" opacity=".45" transform="rotate(14 -20 -20)"/><rect x="8" y="0" width="34" height="34" rx="7" fill="#fff" opacity=".4" transform="rotate(-16 20 20)"/>'+_br("M-48,-84 L-38,70",9,.6))+E_(-66,-104,34,34,"#ffc23a")+E_(-66,-104,23,23,"#ffe79a",0)+P_("M-66,-126 V-82 M-88,-104 H-44",w=3,c="#ffb01e"),x,y,s)
def churrasco(x,y,s=1.0):
    o=P_("M-190,0 H196",w=13,c=OL)+P_("M-190,0 H196",w=5,c="#c9ced9")+P_("M-190,0 H-150",w=24)+P_("M-190,0 H-150",w=13,c="#a8663a")
    for k,(a,c) in enumerate(((-104,"#8a3e22"),(-46,"#6cc24a"),(4,"#a84a28"),(62,"#e5484d"),(116,"#8a3e22"))): o+=(forma(f"M{a-32},-30 Q{a},-44 {a+30},-30 Q{a+40},0 {a+30},32 Q{a},44 {a-32},32 Q{a-40},0 {a-32},-30 Z",c,f'<path d="M{a-20},-20 l30,40 M{a+2},-26 l24,32" stroke="#3a1810" stroke-width="7" opacity=".6"/>') if k%2==0 else E_(a,0,17,34,c)+_br(f"M{a-6},-18 V6",5,.6))
    return G_(o+_vapor(0,-58,3,60),x,y,s)
