"""Cenários e props de 'E se o mundo ficasse 7 dias sem energia?' (desenhos originais, sem marcas)."""
import math, random
from bg4 import *
from chars import OL


def skyline(lit=1.0, seed=41, sky_top="#0b0e24", sky_bot="#22264e", y=1500):
    return (sky(sky_top, sky_bot) + stars(60 if lit < 0.2 else 20, 900, seed)
            + buildings(y, True, lit, seed=seed) + f'<rect x="0" y="{y}" width="{W}" height="{H-y}" fill="#1e1e2a" stroke="{OL}" stroke-width="5"/>')


def stamp(text, color="#d23b3b", x=540, y=880, fs=130, rot=-12):
    w = len(text) * fs * 0.62 + 80
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x-w/2:.0f}" y="{y-fs*0.85:.0f}" width="{w:.0f}" height="{fs*1.3:.0f}" rx="20" fill="none" stroke="{color}" stroke-width="16"/>'
            f'<text x="{x}" y="{y+fs*0.3:.0f}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{color}">{text}</text></g>')


def day_card(n, sub="", night=True):
    bgc = "#141826" if night else "#f3e3c8"
    fc = "#f8f4ec" if night else OL
    return (f'<rect width="{W}" height="{H}" fill="{bgc}"/>' + (stars(50, H, 40 + len(str(n))) if night else "")
            + f'<text x="540" y="800" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="120" fill="#ffd86a">DIA</text>'
            + f'<text x="540" y="1180" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="420" fill="{fc}" stroke="{OL}" stroke-width="10" paint-order="stroke">{n}</text>'
            + (f'<text x="540" y="1330" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="70" fill="#9aa6c8">{sub}</text>' if sub else ""))


def alarm_clock(x, y, s=1.0, off=True):
    face_c = "#3a3e4e" if off else "#fbf6ea"
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="-130" cy="-200" r="60" fill="#c0504d" stroke="{OL}" stroke-width="7"/><circle cx="130" cy="-200" r="60" fill="#c0504d" stroke="{OL}" stroke-width="7"/>'
            f'<circle cx="0" cy="0" r="230" fill="#c0504d" stroke="{OL}" stroke-width="9"/><circle cx="0" cy="0" r="185" fill="{face_c}" stroke="{OL}" stroke-width="7"/>'
            f'<text x="0" y="40" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="110" fill="{"#555a6a" if off else OL}">{"--:--" if off else "7:00"}</text>'
            f'<path d="M-140,220 L-180,280 M140,220 L180,280" stroke="{OL}" stroke-width="14" stroke-linecap="round"/></g>')


def fridge(x, y, s=1.0, dark=True):
    c = "#c8ccd4" if not dark else "#7a7e8a"
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-600" width="400" height="900" rx="30" fill="{c}" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M-200,-260 H200" stroke="{OL}" stroke-width="8"/><rect x="140" y="-540" width="22" height="200" rx="10" fill="#4a4e5a"/><rect x="140" y="-200" width="22" height="300" rx="10" fill="#4a4e5a"/>'
            f'<circle cx="-140" cy="-560" r="14" fill="{"#555" if dark else "#6ae06a"}" stroke="{OL}" stroke-width="4"/></g>')


def phone(x, y, s=1.0, text="SEM SINAL", screen="#1a1e2e", tc="#ff6a5a"):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-380" width="400" height="760" rx="50" fill="#2a2a34" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="-170" y="-320" width="340" height="620" rx="20" fill="{screen}"/>'
            + "".join(f'<rect x="{-120+i*50}" y="{-200-i*40}" width="34" height="{60+i*40}" rx="6" fill="#4a4e60"/>' for i in range(4))
            + f'<path d="M-140,-300 L120,-100" stroke="{tc}" stroke-width="16" stroke-linecap="round"/>'
            + f'<text x="0" y="80" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="56" fill="{tc}">{text}</text>'
            f'<rect x="-60" y="330" width="120" height="16" rx="8" fill="#4a4a54"/></g>')


def wifi_off(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            + "".join(f'<path d="M{-r},{-r*0.2} A{r},{r} 0 0,1 {r},{-r*0.2}" fill="none" stroke="#6a7088" stroke-width="40" stroke-linecap="round" transform="translate(0,{r*0.6})"/>' for r in (300, 200, 100))
            + f'<circle cx="0" cy="200" r="36" fill="#6a7088"/><path d="M-300,-200 L300,300" stroke="#d23b3b" stroke-width="40" stroke-linecap="round"/></g>')


def chat_icons():
    out = ""
    for i, (x, y, c) in enumerate(((270, 600, "#6ab04c"), (810, 600, "#4a86d9"), (540, 1050, "#e5566b"))):
        out += (f'<g opacity="0.55"><path d="M{x-140},{y-110} H{x+140} Q{x+170},{y-110} {x+170},{y-80} V{y+60} Q{x+170},{y+90} {x+140},{y+90} H{x-40} L{x-110},{y+150} L{x-100},{y+90} H{x-140} Q{x-170},{y+90} {x-170},{y+60} V{y-80} Q{x-170},{y-110} {x-140},{y-110} Z" fill="{c}" stroke="{OL}" stroke-width="8"/>'
                f'<path d="M{x-80},{y-30} H{x+80} M{x-80},{y+20} H{x+40}" stroke="#fff" stroke-width="14" stroke-linecap="round"/></g>'
                f'<path d="M{x-150},{y-130} L{x+150},{y+130}" stroke="#d23b3b" stroke-width="22" stroke-linecap="round"/>')
    return out


def traffic_light(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-20" y="0" width="40" height="700" fill="#3a3e4a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-90" y="-420" width="180" height="440" rx="30" fill="#2a2e3a" stroke="{OL}" stroke-width="8"/>'
            + "".join(f'<circle cx="0" cy="{-340+i*130}" r="50" fill="#14161e" stroke="{OL}" stroke-width="6"/>' for i in range(3)) + '</g>')


def car(x, y, s=1.0, c="#c0504d"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-170,0 V-60 Q-160,-90 -120,-95 L-80,-150 H80 L120,-95 Q160,-90 170,-60 V0 Z" fill="{c}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-70,-140 H-10 V-95 H-105 Z M10,-140 H70 L105,-95 H10 Z" fill="#bfe2f2" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="-100" cy="0" r="38" fill="#2a2230" stroke="{OL}" stroke-width="5"/><circle cx="100" cy="0" r="38" fill="#2a2230" stroke="{OL}" stroke-width="5"/></g>')


def crossing_chaos():
    return (street("day") + traffic_light(880, 900, 0.9) + car(250, 1520, 1.1, "#c0504d") + car(620, 1640, 1.1, "#4a86d9")
            + car(420, 1820, 1.0, "#f2c94c") + f'<text x="160" y="1380" font-family="Poppins" font-weight="700" font-size="90" fill="#d23b3b" stroke="{OL}" stroke-width="8" paint-order="stroke">!</text>')


def tunnel():
    out = f'<rect width="{W}" height="{H}" fill="#06070c"/>'
    for k in range(9, 0, -1):
        s = k / 9
        out += f'<path d="M{540-500*s:.0f},{1700*s+200*(1-s):.0f} V{900-500*s:.0f} A{500*s:.0f},{500*s:.0f} 0 0,1 {540+500*s:.0f},{900-500*s:.0f} V{1700*s+200*(1-s):.0f}" fill="none" stroke="rgb({int(30+30*s)},{int(32+30*s)},{int(44+30*s)})" stroke-width="{int(18*s)+4}"/>'
    out += f'<path d="M420,{H} L520,1100 M660,{H} L560,1100" stroke="#5a5e6e" stroke-width="16"/>'
    out += "".join(f'<path d="M{540-(y-1100)*0.18:.0f},{y} H{540+(y-1100)*0.18:.0f}" stroke="#4a4436" stroke-width="10"/>' for y in range(1150, H, 90))
    return out


def flashlight_beam(x, y, ang=-60, length=700, c="#fff2b0", op=0.22):
    a1, a2 = math.radians(ang - 12), math.radians(ang + 12)
    return f'<path d="M{x},{y} L{x+length*math.cos(a1):.0f},{y+length*math.sin(a1):.0f} L{x+length*math.cos(a2):.0f},{y+length*math.sin(a2):.0f} Z" fill="{c}" opacity="{op}"/>'


def elevator():
    return (wall("#3a3e4e", H) + f'<rect x="200" y="300" width="680" height="1300" fill="#5a5e6e" stroke="{OL}" stroke-width="10"/>'
            + f'<path d="M540,300 V1600" stroke="{OL}" stroke-width="10"/>'
            + f'<rect x="200" y="300" width="680" height="1300" fill="#000" opacity="0.4"/>'
            + f'<rect x="400" y="180" width="280" height="90" rx="12" fill="#1a1a22" stroke="{OL}" stroke-width="6"/><text x="540" y="245" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="60" fill="#ff4a4a">--</text>')


def icu():
    out = wall("#cfe6e2", 1400) + floor("#d8e0e0", 1400)
    out += f'<rect x="80" y="1150" width="620" height="90" rx="16" fill="#fff" stroke="{OL}" stroke-width="6"/><rect x="80" y="1060" width="40" height="340" fill="#9aa6b8" stroke="{OL}" stroke-width="5"/>'
    out += (f'<rect x="760" y="640" width="260" height="200" rx="16" fill="#1a2a2a" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M780,740 h50 l20,-50 l25,100 l20,-50 h40 l15,-30 l15,30 h45" fill="none" stroke="#6ae06a" stroke-width="7"/>'
            f'<path d="M890,840 V1400 M840,1400 H940" stroke="#9aa6b8" stroke-width="10"/>')
    return out


def generator(x, y, s=1.0, level=0.6):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-260" y="-260" width="520" height="300" rx="20" fill="#e0a03a" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="-220" y="-220" width="200" height="140" rx="10" fill="#2a2a34" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<path d="M{40+k*40},-220 V-80" stroke="#b07a2a" stroke-width="16"/>' for k in range(5))
            + f'<circle cx="-200" cy="60" r="40" fill="#2a2230" stroke="{OL}" stroke-width="5"/><circle cx="200" cy="60" r="40" fill="#2a2230" stroke="{OL}" stroke-width="5"/>'
            + f'<text x="-120" y="-130" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="36" fill="#6ae06a">ON</text></g>')


def fuel_gauge(x, y, s=1.0, level=0.15):
    a = math.radians(180 + 180 * level)
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-300,0 A300,300 0 0,1 300,0 Z" fill="#fbf6ea" stroke="{OL}" stroke-width="10"/>'
            f'<path d="M-300,0 A300,300 0 0,1 -212,-212" fill="none" stroke="#d23b3b" stroke-width="40"/>'
            f'<text x="-230" y="-30" font-family="Poppins" font-weight="700" font-size="70" fill="#d23b3b">E</text><text x="200" y="-30" font-family="Poppins" font-weight="700" font-size="70" fill="{OL}">F</text>'
            f'<path d="M0,0 L{260*math.cos(a):.0f},{260*math.sin(a):.0f}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/><circle cx="0" cy="0" r="30" fill="{OL}"/>'
            f'<path d="M-40,120 h80 v120 h-80 Z M40,150 l40,-20 v100" fill="none" stroke="#6a6e7c" stroke-width="14" stroke-linejoin="round"/></g>')


def card_machine(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-220" y="-420" width="440" height="840" rx="50" fill="#3a3e4e" stroke="{OL}" stroke-width="10"/>'
            f'<rect x="-170" y="-360" width="340" height="230" rx="16" fill="#1a2a2a"/>'
            f'<text x="0" y="-220" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="52" fill="#ff6a5a">RECUSADO</text>'
            + "".join(f'<rect x="{-150+c*110}" y="{-80+r*110}" width="90" height="80" rx="14" fill="#5a5e6e" stroke="{OL}" stroke-width="4"/>' for r in range(4) for c in range(3))
            + f'<rect x="-160" y="-480" width="320" height="90" rx="10" fill="#e8e0d0" stroke="{OL}" stroke-width="6"/></g>')


def atm():
    return (wall("#2a2e3e", 1400) + floor("#3a3a46", 1400)
            + f'<rect x="240" y="400" width="600" height="1100" rx="30" fill="#5a6070" stroke="{OL}" stroke-width="10"/>'
            + f'<rect x="320" y="500" width="440" height="320" rx="14" fill="#10121a" stroke="{OL}" stroke-width="7"/>'
            + f'<text x="540" y="690" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="60" fill="#3a3e4e">DESLIGADO</text>'
            + f'<rect x="380" y="900" width="320" height="30" rx="12" fill="#2a2a34"/>'
            + "".join(f'<rect x="{380+c*110}" y="{1000+r*90}" width="90" height="70" rx="12" fill="#3a3e4e" stroke="{OL}" stroke-width="4"/>' for r in range(3) for c in range(3)))


def wallet(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-280" y="-180" width="560" height="360" rx="30" fill="#7a5236" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="-250" y="-260" width="300" height="140" rx="8" fill="#9ad0a0" stroke="{OL}" stroke-width="6" transform="rotate(-8)"/>'
            f'<text x="-110" y="-170" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="60" fill="#3a6a40" transform="rotate(-8)">R$ 10</text>'
            f'<path d="M-280,-60 H280" stroke="#5a3a26" stroke-width="8"/><circle cx="200" cy="40" r="26" fill="#e8c14a" stroke="{OL}" stroke-width="5"/></g>')


def market(empty=True):
    out = wall("#e8e4dc", 1400) + floor("#cfc8bc", 1400)
    for i, y in enumerate((420, 720, 1020, 1320)):
        out += f'<rect x="60" y="{y}" width="960" height="30" fill="#9a9488" stroke="{OL}" stroke-width="6"/>'
        if not empty:
            pass
        else:
            r = random.Random(i)
            for _ in range(2):
                x = r.uniform(100, 940)
                out += f'<rect x="{x:.0f}" y="{y-90}" width="60" height="90" rx="8" fill="{r.choice(["#c0504d", "#4a86d9", "#e0a03a"])}" stroke="{OL}" stroke-width="5"/>'
    out += f'<path d="M60,420 V1350 M1020,420 V1350" stroke="{OL}" stroke-width="10"/>'
    return out


def faucet(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-400" y="-300" width="300" height="120" rx="20" fill="#c8ccd4" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M-100,-280 H120 Q200,-280 200,-200 V-100 H120 V-180 Q120,-200 100,-200 H-100 Z" fill="#c8ccd4" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>'
            f'<rect x="-310" y="-380" width="120" height="80" rx="16" fill="#c8ccd4" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M160,-60 q-26,50 0,80 q26,-30 0,-80 Z" fill="#7ac4ff" stroke="{OL}" stroke-width="5"/></g>')


def water_tank(x, y, s=1.0, level=0.05):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-260" y="-400" width="520" height="520" rx="30" fill="#e8e4dc" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="-230" y="{120-500*level-20:.0f}" width="460" height="{500*level:.0f}" fill="#7ac4ff"/>'
            f'<rect x="-260" y="-400" width="520" height="520" rx="30" fill="none" stroke="{OL}" stroke-width="9"/>'
            f'<ellipse cx="0" cy="-400" rx="260" ry="50" fill="#d8d2c4" stroke="{OL}" stroke-width="8"/></g>')


def river_buckets():
    return (sky("#9ab8d0", "#e8eef4") + f'<rect x="0" y="1150" width="{W}" height="400" fill="#4a86c0" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<path d="M{x},{y} q20,-12 40,0 t40,0" fill="none" stroke="#bcd8ee" stroke-width="5"/>' for x, y in ((100, 1250), (500, 1300), (800, 1220), (300, 1420), (700, 1460)))
            + ground("#8aa868", 1520, "#6a8848"))


def bucket(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,-100 H80 L60,60 H-60 Z" fill="#4a86d9" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-80,-100 Q0,-200 80,-100" fill="none" stroke="{OL}" stroke-width="6"/><ellipse cx="0" cy="-100" rx="80" ry="16" fill="#7ac4ff" stroke="{OL}" stroke-width="5"/></g>')


def gas_station():
    return (sky("#e0b080", "#f6dcb0") + f'<rect x="0" y="380" width="{W}" height="90" fill="#c0504d" stroke="{OL}" stroke-width="7"/>'
            + f'<path d="M140,470 V1400 M940,470 V1400" stroke="#9aa0ac" stroke-width="40"/>'
            + f'<rect x="0" y="1400" width="{W}" height="{H-1400}" fill="#8a8a96" stroke="{OL}" stroke-width="5"/>'
            + f'<g transform="translate(540,1100)"><rect x="-160" y="-420" width="320" height="720" rx="24" fill="#e8e4dc" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="-110" y="-360" width="220" height="140" rx="10" fill="#1a1e2a"/><text x="0" y="-270" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="60" fill="#3a3e4e">0,00</text>'
            f'<path d="M160,-100 Q260,-80 250,60 V200" fill="none" stroke="{OL}" stroke-width="14"/></g>'
            + f'<path d="M330,700 L750,1500 M750,700 L330,1500" stroke="#d23b3b" stroke-width="36" stroke-linecap="round" opacity="0.9"/>')


def night_street():
    return (sky("#05060f", "#10132a") + stars(80, 900, 44) + buildings(1450, True, 0.0, seed=45)
            + f'<rect x="0" y="1450" width="{W}" height="{H-1450}" fill="#14141e" stroke="{OL}" stroke-width="5"/>')


def campfire(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-60" r="380" fill="#ff9a3d" opacity="0.15"/><circle cx="0" cy="-60" r="220" fill="#ff9a3d" opacity="0.18"/>'
            f'<path d="M-140,40 L140,-10 M-140,-10 L140,40" stroke="#6a4a36" stroke-width="40" stroke-linecap="round"/>'
            f'<path d="M-90,10 Q-110,-120 -20,-200 Q-30,-120 20,-110 Q40,-200 90,-150 Q130,-40 90,10 Z" fill="#ff8a3d" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-40,0 Q-50,-80 0,-130 Q10,-70 40,-60 Q60,-20 40,0 Z" fill="#ffe27a"/></g>')


def radio(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M120,-200 L220,-420" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
            f'<rect x="-280" y="-200" width="560" height="340" rx="40" fill="#c0703a" stroke="{OL}" stroke-width="9"/>'
            f'<circle cx="-120" cy="-30" r="110" fill="#5a3a26" stroke="{OL}" stroke-width="7"/>'
            + "".join(f'<circle cx="{-120+dx}" cy="{-30+dy}" r="10" fill="#3a2418"/>' for dx in (-50, 0, 50) for dy in (-50, 0, 50))
            + f'<rect x="40" y="-120" width="190" height="80" rx="10" fill="#f8f0dc" stroke="{OL}" stroke-width="5"/><path d="M60,-80 H210 M130,-115 V-45" stroke="#d23b3b" stroke-width="5"/>'
            f'<circle cx="90" cy="50" r="34" fill="#3a2418" stroke="{OL}" stroke-width="5"/><circle cx="190" cy="50" r="34" fill="#3a2418" stroke="{OL}" stroke-width="5"/></g>')


def sound_waves(x, y):
    return "".join(f'<path d="M{x+r},{y-r*0.8} A{r},{r} 0 0,1 {x+r},{y+r*0.8}" fill="none" stroke="#ffd86a" stroke-width="12" stroke-linecap="round" opacity="{1-r/500:.2f}"/>' for r in (120, 220, 320))


def fake_news_phone():
    return (f'<rect width="{W}" height="{H}" fill="#1e1a2e"/>'
            + phone(540, 900, 1.6, "", "#f4f0e8", "#f4f0e8")
            + f'<rect x="300" y="520" width="480" height="70" rx="10" fill="#d23b3b"/><text x="540" y="572" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="44" fill="#fff">URGENTE!!!</text>'
            + "".join(f'<rect x="300" y="{640+k*80}" width="{480-k*40}" height="34" rx="8" fill="#c8c0b0"/>' for k in range(6))
            + stamp("SEM EVIDÊNCIAS", "#d23b3b", 540, 1000, 100, -14))


def kit():
    return (f'<rect width="{W}" height="{H}" fill="#f3e3c8"/>'
            + f'<g transform="translate(540,1000)"><path d="M-300,-400 Q-300,-520 0,-520 Q300,-520 300,-400 V420 Q300,480 240,480 H-240 Q-300,480 -300,420 Z" fill="#e0703a" stroke="{OL}" stroke-width="10"/>'
            f'<path d="M-120,-520 Q0,-640 120,-520" fill="none" stroke="{OL}" stroke-width="14"/><rect x="-220" y="0" width="440" height="300" rx="30" fill="#c05a2a" stroke="{OL}" stroke-width="8"/>'
            + redcross_card(0, -230, 110) + '</g>'
            + f'<g transform="translate(170,1500)"><rect x="-50" y="-160" width="100" height="220" rx="20" fill="#bfe2f2" stroke="{OL}" stroke-width="6"/><rect x="-30" y="-200" width="60" height="44" fill="#4a86d9" stroke="{OL}" stroke-width="5"/></g>'
            + f'<g transform="translate(910,1500)"><rect x="-80" y="-120" width="160" height="180" rx="14" fill="#c0504d" stroke="{OL}" stroke-width="6"/><ellipse cx="0" cy="-120" rx="80" ry="20" fill="#c8ccd4" stroke="{OL}" stroke-width="5"/></g>'
            + f'<g transform="translate(330,1700) rotate(-20)"><rect x="-140" y="-40" width="280" height="80" rx="20" fill="#3a3e4e" stroke="{OL}" stroke-width="6"/><circle cx="160" cy="0" r="50" fill="#ffe08a" stroke="{OL}" stroke-width="6"/></g>'
            + radio(760, 1760, 0.45))


def interior(night=False, color="#efd9b8"):
    c = "#3f4466" if night else color
    return wall(c, 1400, "#ffffff" if not night else None) + window(680, 380, 260, 300, night=night) + floor("#b08560" if not night else "#4a4060", 1400)
