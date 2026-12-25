from scene_base import *
from bg5 import stamp
LOOK="vivo"
AM,VM,AZ,VD,RS="#ffd23a","#ff4a4a","#5ad0ff","#6ae07a","#ff8ad0"
def pr(svg,cx,cy,w,h,t=0.3,**k): return propP(svg,cx,cy,w,h,t_in=t,**k)
def lb(t,c=AM,fs=120,y=360): return label(t,y,fs,c)
SCENES=[
 dict(at="E se os bichos",musica="divertido",bg=praca(),actors=[B(lambda t: dog(0,0,1.9,t=t,expr="feliz"),640,1290,w=760,h=640),A("leo","apavorado",230,1500,1.4)],fg=lb("E SE...?",AM,170),fg_delay=0,fg_enter=False,flash=True,cam="punch",sfx=[("impact",0,.5)]),
 dict(at="mandassem no mundo",bg=city("day"),actors=[B(lambda t: cat(0,0,2.0,t=t,expr="feliz"),540,1270,w=760,h=700)],fg=lb("OS BICHOS",VM,140,300)+lb("MANDAM!",AM,140,450),fg_delay=.1,cam="orbit",fx="confetti",sfx=[("whoosh",0,.4)]),
 dict(at="O despertador toca.",bg=quarto(noite=False),actors=[L("carla","dormindo",600,1190,1.15,rot=90)],fg=lb("TRIIIM!",AM,150),fg_delay=.2,shake=True,cam="in",sfx=[("ding",.2,.5)]),
 dict(at="Quem acorda você",bg=quarto(noite=False),actors=[B(lambda t: chicken(0,0,2.0,t=t),760,1300,w=520,h=600),A("carla","gritando",300,1500,1.5,anim="panico")],fg=lb("COCORICÓ!",VM,130),fg_delay=.3,cam="dolly",sfx=[("pop",.3,.5)]),
 dict(at="Na rua,",bg=rua_bairro(),actors=[B(lambda t: dog(-60+t*60,0,1.6,t=t,run=1,expr="feliz"),700,1330,w=760,h=560),A("beto","confuso",250,1500,1.45,anim="corre")],fg=lb("PASSEANDO",AZ,130,300)+lb("O DONO",AM,130,440),fg_delay=.3,cam="pan_r",sfx=[("whoosh",0,.4)]),
 dict(at="O gato, claro,",bg=sala_estar(),actors=[B(lambda t: cat(0,0,2.0,t=t,tipo="cinza",expr="fechado"),560,1180,w=760,h=700)],fg=lb("MEU SOFÁ",RS,140),fg_delay=.2,cam="in",sfx=[("pop",.2,.4)]),
 dict(at="sofá inteiro.",bg=sala_estar(),actors=[A("malu","furioso",540,1500,2.0)],fg="",cam="punch",shake=True,sfx=[("impact",0,.4)]),
 dict(at="Na lanchonete,",bg=lanchonete(),actors=[B(lambda t: cow(0,0,1.7,t=t),380,1300,w=760,h=640),pr(pizza(0,0,1.5),820,1000,420,420,.45)],fg=lb("UMA PIZZA!",VM,130,860),fg_delay=.4,cam="dolly",sfx=[("pop",.45,.5)]),
 dict(at="E o ônibus?",bg=city("day"),actors=[B(lambda t: bus(-700+min(t,1.1)*640,0,1.25,giro=min(t,1.1)*600),560,1380,w=1500,h=560)],fg="",cam="pan_l",sfx=[("whoosh",0,.5)]),
 dict(at="Só entra quem latir!",bg=city("day"),actors=[A("seu_tonho","encantado",300,1500,1.5,anim="pula"),A("vovo_lu","gargalhada",780,1500,1.5)],fg=stamp("AU AU!",VD,540,480,150,-8),fg_delay=.4,cam="in",sfx=[("impact",.4,.4)]),
 dict(at="De repente,",musica="tensao",bg=city("night"),actors=[B(lambda t: trex(0,0,1.7,t=t),560,1180,w=1000,h=1000)],fg="",flash=True,shake=True,cam="zoom_out_fast",sfx=[("boom",0,.6)]),
 dict(at="Todo mundo corre!",bg=city("night"),actors=[A("fe","gritando",220,1500,1.4,anim="corre"),A("gui","apavorado",540,1520,1.4,anim="panico"),A("caio","gritando",860,1500,1.4,anim="corre")],fg=lb("CORRE!",VM,180),fg_delay=.1,cam="pan_r",fx="speed",shake=True,sfx=[("whoosh",0,.5)]),
 dict(at="O Léo tropeça",bg=praca("night"),actors=[A("leo","gritando",540,1450,1.5,anim="gira",vel=(30,-420))],fg=lb("OPA!",AM,170),fg_delay=.2,cam="up",sfx=[("whoosh",.1,.6)]),
 dict(at="Sobe tanto,",musica="espaco",bg=espaco(),actors=[A("leo","encantado",540,1200,1.6,anim="flutua")],fg="",cam="out",fx="stars",sfx=[("sparkle",.2,.5)]),
 dict(at="Lá em cima,",bg=espaco(),actors=[A("leo","apaixonado",540,1300,2.2,anim="flutua"),pr(heart(0,0,1.5),860,560,300,300,.4),pr(heart(0,0,1.0),200,700,240,240,.6)],fg="",cam="in",sfx=[("sparkle",.3,.5)]),
 dict(at="E cai direto",bg=beach_day(),actors=[A("leo","gritando",460,700,1.5,anim="cai",vel=(0,560))],fg=lb("SPLASH!",AZ,150),fg_delay=.6,cam="down",sfx=[("swoosh_down",0,.6)]),
 dict(at="A baleia dá risada.",bg=fundo_mar(),actors=[B(lambda t: sperm_whale(0,40*math.sin(t*3),1.7,t=t,expr="feliz"),560,760,w=1080,h=800),A("leo","tonto",300,1520,1.3,anim="flutua"),B(lambda t: fish(-250+t*260,0,1.2,t=t),540,1330,w=900,h=300)],fg="",cam="orbit",sfx=[("pop",.2,.4)]),
 dict(at="No fim,",musica="sambinha",bg=parque_diversoes(),actors=[B(lambda t: dog(0,0,1.3,t=t,tipo="malhado",expr="feliz"),760,1370,w=600,h=500),A("dani","piscadinha",320,1500,1.5)],fg=lb("FESTA!",AM,170),fg_delay=.1,cam="in",fx="confetti",sfx=[("sparkle",0,.5)]),
 dict(at="e todo mundo dança.",bg=parque_diversoes(),actors=[A("fe","rindo",230,1500,1.4,anim="danca"),A("leo","gargalhada",540,1520,1.5,anim="danca"),A("caio","encantado",860,1500,1.4,anim="pula")],fg="",cam="punch",fx="confetti",sfx=[("pop",.1,.4)]),
 dict(at="E aí, você ia",bg=praca(),actors=[A("joana","desconfiado",540,1500,1.7,expr2=("pensativo"))],fg=lb("E VOCÊ?",AZ,150),fg_delay=.1,cam="dolly",sfx=[("whoosh",0,.4)]),
 dict(at="o cachorro ou o gato?",bg=rua_bairro(),actors=[B(lambda t: dog(0,0,1.35,t=t,expr="feliz"),290,1330,w=560,h=560),B(lambda t: cat(0,0,1.35,t=t,flip=True),800,1330,w=560,h=560)],fg=lb("CACHORRO",AM,140,340)+lb("OU GATO?",AZ,140,490),fg_delay=.1,cam="in",sfx=[("ding",.2,.5)]),
]
