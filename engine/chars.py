import math as _m
import zlib as _zl
"""Personagens chibi em vetor (SVG), parametrizados por tipo e expressão.
Cada personagem cabe numa caixa 300x520, origem no canto superior esquerdo."""

OL = "#221c22"   # contorno
SW = 6           # espessura do contorno

import re as _re
CHARS = {
    "desmond": dict(skin="#f2c6a0", hair="#7a4a2a", hair_style="spiky", shirt="#6f7f45",
                    shirt2="#5c6a38", pants="#5c6a38", shoes="#4a3324", armband=True,
                    helmet=False, cap=None, age="adult", label="Desmond"),
    "desmond_helmet": dict(skin="#f2c6a0", hair="#7a4a2a", hair_style="spiky", shirt="#6f7f45",
                    shirt2="#5c6a38", pants="#5c6a38", shoes="#4a3324", armband=True,
                    helmet=True, cap=None, age="adult", label="Desmond (combate)"),
    "desmond_kid": dict(skin="#f2c6a0", hair="#7a4a2a", hair_style="spiky", shirt="#e9d9a8",
                    shirt2="#cdbb85", pants="#5b6f8f", shoes="#4a3324", armband=False,
                    helmet=False, cap=None, age="kid", label="Desmond criança"),
    "hal": dict(skin="#f2c6a0", hair="#c08a4a", hair_style="side", shirt="#c0504d",
                    shirt2="#9e3e3c", pants="#5b6f8f", shoes="#4a3324", armband=False,
                    helmet=False, cap=None, age="kid", label="Hal (irmão)"),
    "dorothy": dict(skin="#f5cfae", hair="#3d2a22", hair_style="bun", shirt="#ffffff",
                    shirt2="#dfe7ee", pants=None, dress="#8fb6d6", shoes="#ffffff", armband=False,
                    helmet=False, cap="nurse", age="adult", label="Dorothy"),
    "pai": dict(skin="#e8b896", hair="#8a8078", hair_style="messy", shirt="#9a7d55",
                    shirt2="#7f6644", pants="#7f6644", shoes="#3b2a20", armband=False,
                    helmet=False, cap=None, age="old", stubble=True, label="Tom (pai)"),
    "sargento": dict(skin="#e0aa86", hair="#3a2a20", hair_style="short", shirt="#7b8650",
                    shirt2="#636d3f", pants="#636d3f", shoes="#2e221a", armband=False,
                    helmet=False, cap="drill", age="adult", label="Sargento"),
    "desmond_civil": dict(skin="#f2c6a0", hair="#7a4a2a", hair_style="spiky", shirt="#5d8fc4",
                    shirt2="#4a77a8", pants="#6b5a48", shoes="#4a3324", armband=False,
                    helmet=False, cap=None, age="adult", label="Desmond"),
    "soldado": dict(skin="#f0c09a", hair="#4a3020", hair_style="short", shirt="#6f7f45",
                    shirt2="#5c6a38", pants="#5c6a38", shoes="#3b2a20", armband=False,
                    helmet=True, helmet_cross=False, cap=None, age="adult", label="Soldado"),
    "soldado2": dict(skin="#b97a55", hair="#2a1a12", hair_style="short", shirt="#6f7f45",
                    shirt2="#5c6a38", pants="#5c6a38", shoes="#3b2a20", armband=False,
                    helmet=True, helmet_cross=False, cap=None, age="adult", label="Soldado"),
    "soldado3": dict(skin="#e8b48c", hair="#c89a5a", hair_style="short", shirt="#6f7f45",
                    shirt2="#5c6a38", pants="#5c6a38", shoes="#3b2a20", armband=False,
                    helmet=True, helmet_cross=False, cap=None, age="adult", label="Soldado"),
    "general": dict(skin="#e8b896", hair="#d8d2cc", hair_style="short", shirt="#8a7650",
                    shirt2="#6f5e3e", pants="#6f5e3e", shoes="#2e221a", armband=False,
                    helmet=False, cap="officer", age="old", medal=True, label="Comandante"),
    "juiz": dict(skin="#e8b896", hair="#bdb6ae", hair_style="short", shirt="#7b8650",
                    shirt2="#636d3f", pants="#636d3f", shoes="#2e221a", armband=False,
                    helmet=False, cap="officer", age="old", label="Oficial"),
    "presidente": dict(skin="#efc3a0", hair="#cfc8c0", hair_style="short", shirt="#2f3446",
                    shirt2="#23283a", pants="#2f3446", shoes="#1e1e24", armband=False,
                    helmet=False, cap=None, age="old", glasses=True, tie=True, label="Presidente"),
    "menino": dict(skin="#f2c6a0", hair="#5a3420", hair_style="spiky", shirt="#f08a3c", shirt2="#d0702a",
                    pants="#4a6a9a", shoes="#3b2a20", armband=False, helmet=False, cap=None, age="kid", label="Menino"),
    "menina": dict(skin="#c98a62", hair="#2a1a12", hair_style="bun", shirt="#7fc4a8", shirt2="#5fa488",
                    pants="#6a4a8a", shoes="#3b2a20", armband=False, helmet=False, cap=None, age="kid", label="Menina"),
    "mae": dict(skin="#f0c2a0", hair="#4a2a1a", hair_style="bun", shirt="#a98ad0", shirt2="#8a6ab0",
                    pants="#3f4f7a", shoes="#3b2a20", armband=False, helmet=False, cap=None, age="adult", label="Mãe"),
    "homem": dict(skin="#b97a55", hair="#1e1410", hair_style="short", shirt="#5d8fc4", shirt2="#4a77a8",
                    pants="#3a3a48", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", tie=True, label="Homem"),
    "vovo": dict(skin="#efc6a8", hair="#e0dcd6", hair_style="bun", shirt="#d0607a", shirt2="#b04a62",
                    pants="#5a4a6a", shoes="#3b2a20", armband=False, helmet=False, cap=None, age="old", glasses=True, label="Vovó"),
    "menino_frio": dict(skin="#f2c6a0", hair="#5a3420", hair_style="short", shirt="#d24a3c", shirt2="#b03a2e",
                    pants="#3a4a6a", shoes="#3b2a20", armband=False, helmet=False, cap="beanie", scarf=True, age="kid", label="Menino (frio)"),
    "mae_frio": dict(skin="#f0c2a0", hair="#4a2a1a", hair_style="short", shirt="#4a7a9a", shirt2="#3a6a8a",
                    pants="#3f4f7a", shoes="#3b2a20", armband=False, helmet=False, cap="beanie", scarf=True, age="adult", label="Mãe (frio)"),
    "menina_frio": dict(skin="#c98a62", hair="#2a1a12", hair_style="short", shirt="#e0a03a", shirt2="#c0862a",
                    pants="#6a4a8a", shoes="#3b2a20", armband=False, helmet=False, cap="beanie", scarf=True, age="kid", label="Menina (frio)"),
    "satoru": dict(skin="#f2c6a0", hair="#4a3426", hair_style="spiky", shirt="#7a8494", shirt2="#636c7a",
                    pants="#3a3f52", shoes="#2a2230", armband=False, helmet=False, cap=None, age="adult", label="Satoru"),
    "satoru_pizza": dict(skin="#f2c6a0", hair="#4a3426", hair_style="spiky", shirt="#e06a3a", shirt2="#c0542a",
                    pants="#3a3f52", shoes="#2a2230", armband=False, helmet=False, cap=None, age="adult", label="Satoru"),
    "satoru_kid": dict(skin="#f2c6a0", hair="#4a3426", hair_style="spiky", shirt="#4a78b8", shirt2="#3a62a0",
                    pants="#3a3f52", shoes="#2a2230", armband=False, helmet=False, cap=None, scarf=True, age="kid", label="Satoru criança"),
    "satoru_hosp": dict(skin="#efc8aa", hair="#4a3426", hair_style="messy", shirt="#cfe0ea", shirt2="#b0c8d8",
                    pants="#cfe0ea", shoes="#e8e8e8", armband=False, helmet=False, cap=None, age="adult", label="Satoru (hospital)"),
    "sachiko": dict(skin="#f0c2a0", hair="#5a3a2a", hair_style="bun", shirt="#d8a03a", shirt2="#b8862a",
                    pants="#4a4a62", shoes="#3b2a20", armband=False, helmet=False, cap=None, age="adult", label="Sachiko"),
    "sachiko_old": dict(skin="#efc6a8", hair="#a8a29a", hair_style="bun", shirt="#d8a03a", shirt2="#b8862a",
                    pants="#4a4a62", shoes="#3b2a20", armband=False, helmet=False, cap=None, age="old", label="Sachiko"),
    "kayo": dict(skin="#f5d0b4", hair="#6a4430", hair_style="bun", shirt="#3a9a8a", shirt2="#2e7e70",
                    pants="#5a4a6a", shoes="#3b2a20", armband=False, helmet=False, cap=None, scarf=True, age="kid", label="Kayo"),
    "kayo_adult": dict(skin="#f5d0b4", hair="#6a4430", hair_style="bun", shirt="#9ad0c0", shirt2="#7ab8a8",
                    pants="#5a4a6a", shoes="#3b2a20", armband=False, helmet=False, cap=None, age="adult", label="Kayo adulta"),
    "hiromi": dict(skin="#f0c09a", hair="#2a1a12", hair_style="side", shirt="#8a6ab0", shirt2="#6e5294",
                    pants="#3a3a48", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", label="Hiromi"),
    "airi": dict(skin="#f5cfae", hair="#a0502a", hair_style="side", shirt="#e06a3a", shirt2="#c0542a",
                    pants="#3a3f52", shoes="#2a2230", armband=False, helmet=False, cap=None, age="adult", label="Airi"),
    "yashiro": dict(skin="#efc3a0", hair="#2e2620", hair_style="short", shirt="#8a6a48", shirt2="#6e5436",
                    pants="#4a4038", shoes="#2a2230", armband=False, helmet=False, cap=None, age="adult", glasses=True, tie=True, label="Yashiro"),
    "yashiro_pol": dict(skin="#efc3a0", hair="#5a5450", hair_style="short", shirt="#2f3446", shirt2="#23283a",
                    pants="#2f3446", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="old", glasses=True, tie=True, label="Político"),
    "amigo1": dict(skin="#f2c6a0", hair="#1e1410", hair_style="short", shirt="#c0504d", shirt2="#9e3e3c",
                    pants="#3a4a6a", shoes="#3b2a20", armband=False, helmet=False, cap=None, scarf=True, age="kid", label="Amigo"),
    "amigo2": dict(skin="#c98a62", hair="#2a1a12", hair_style="spiky", shirt="#e0a03a", shirt2="#c0862a",
                    pants="#3a4a6a", shoes="#3b2a20", armband=False, helmet=False, cap="beanie", age="kid", label="Amigo"),
    "amigo3": dict(skin="#f0c09a", hair="#2a1a12", hair_style="side", shirt="#8a6ab0", shirt2="#6e5294",
                    pants="#3a4a6a", shoes="#3b2a20", armband=False, helmet=False, cap=None, age="kid", label="Amigo"),
    "policial": dict(skin="#e0aa86", hair="#2a1a12", hair_style="short", shirt="#2c4a7a", shirt2="#22385e",
                    pants="#22385e", shoes="#1e1e24", armband=False, helmet=False, cap="police", age="adult", label="Policial"),
    "silhueta": dict(skin="#14121e", hair="#14121e", hair_style="short", shirt="#14121e", shirt2="#14121e",
                    pants="#14121e", shoes="#14121e", armband=False, helmet=False, cap=None, age="adult", label="?"),
    "goreng": dict(skin="#efc3a0", hair="#3a2a20", hair_style="messy", shirt="#a8a090", shirt2="#8a8474",
                    pants="#8a8474", shoes="#4a4440", armband=False, helmet=False, cap=None, age="adult", stubble=True, label="Goreng"),
    "trimagasi": dict(skin="#e8b896", hair="#c8c2ba", hair_style="short", shirt="#a8a090", shirt2="#8a8474",
                    pants="#8a8474", shoes="#4a4440", armband=False, helmet=False, cap=None, age="old", stubble=True, label="Trimagasi"),
    "miharu": dict(skin="#f2cfb0", hair="#1e1610", hair_style="bun", shirt="#9a9488", shirt2="#7e786c",
                    pants="#7e786c", shoes="#4a4440", armband=False, helmet=False, cap=None, age="adult", label="Miharu"),
    "imoguiri": dict(skin="#efc6a8", hair="#9a948e", hair_style="short", shirt="#b0a898", shirt2="#948c7c",
                    pants="#948c7c", shoes="#4a4440", armband=False, helmet=False, cap=None, age="old", glasses=True, label="Imoguiri"),
    "baharat": dict(skin="#8a5a3c", hair="#140e0a", hair_style="short", shirt="#a8a090", shirt2="#8a8474",
                    pants="#8a8474", shoes="#4a4440", armband=False, helmet=False, cap=None, age="adult", label="Baharat"),
    "menina_poco": dict(skin="#f2cfb0", hair="#1e1610", hair_style="side", shirt="#b8b0a0", shirt2="#9a9284",
                    pants="#9a9284", shoes="#4a4440", armband=False, helmet=False, cap=None, age="kid", label="Menina"),
    "chef": dict(skin="#efc3a0", hair="#3a2a20", hair_style="short", shirt="#f8f8f4", shirt2="#dcdcd4",
                    pants="#2a2a30", shoes="#1e1e24", armband=False, helmet=False, cap="chef", age="adult", label="Chef"),
    "medico": dict(skin="#e8b896", hair="#3a2a20", hair_style="short", shirt="#f0f6f6", shirt2="#d0dede",
                    pants="#4a8a9a", shoes="#e8e8e8", armband=False, helmet=False, cap=None, age="adult", glasses=True, label="Médico"),
    "heroina": dict(skin="#f5d0b4", hair="#4a2a1e", hair_style="bun", shirt="#6ab07a", shirt2="#4e9060",
                    pants="#3f4f7a", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="kid", label="Emma"),
    "genio": dict(skin="#f2c6a0", hair="#a07a4a", hair_style="spiky", shirt="#5d8fc4", shirt2="#4a77a8",
                    pants="#3f4f7a", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="kid", label="Norman"),
    "espiao": dict(skin="#e8b896", hair="#2a1e1a", hair_style="side", shirt="#d8a03a", shirt2="#b8862a",
                    pants="#3f4f7a", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="kid", label="Ray"),
    "cuidadora": dict(skin="#f0c2a0", hair="#7a4a3a", hair_style="bun", shirt="#5a6a8a", shirt2="#4a5a78",
                    pants=None, dress="#5a6a8a", shoes="#2a2230", armband=False, helmet=False, cap=None, age="adult", label="Mamãe"),
    "pequena": dict(skin="#f2cfb0", hair="#c08a4a", hair_style="bun", shirt="#e58aa0", shirt2="#c86e84",
                    pants="#6a4a8a", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="kid", label="Conny"),
    "crianca1": dict(skin="#c98a62", hair="#1e1410", hair_style="spiky", shirt="#e0703a", shirt2="#c0582a",
                    pants="#3f4f7a", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="kid", label="Criança"),
    "crianca2": dict(skin="#f2c6a0", hair="#3a2a20", hair_style="side", shirt="#9a7ad0", shirt2="#7e60b0",
                    pants="#3f4f7a", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="kid", label="Criança"),
    "pai_fam": dict(skin="#e8b896", hair="#5a3a26", hair_style="short", shirt="#a8503a", shirt2="#8a3e2c",
                    pants="#4a5a6a", shoes="#5a4030", armband=False, helmet=False, cap=None, age="adult", stubble=True, label="Pai"),
    "mae_fam": dict(skin="#f0c8a8", hair="#6a4a30", hair_style="bun", shirt="#7a9aaa", shirt2="#5e7e8e",
                    pants=None, dress="#7a9aaa", shoes="#5a4030", armband=False, helmet=False, cap=None, age="adult", label="Mãe"),
    "regan": dict(skin="#f5d0b4", hair="#c8a060", hair_style="side", shirt="#d8a83a", shirt2="#b88a2a",
                    pants="#4a5a6a", shoes="#5a4030", armband=False, helmet=False, cap=None, age="kid", label="Regan"),
    "marcus": dict(skin="#f2c6a0", hair="#4a3020", hair_style="spiky", shirt="#5a8a6a", shirt2="#46705a",
                    pants="#4a5a6a", shoes="#5a4030", armband=False, helmet=False, cap=None, age="kid", label="Marcus"),
    "caçula": dict(skin="#f5d0b4", hair="#8a6040", hair_style="messy", shirt="#6aa0d8", shirt2="#4e84bc",
                    pants="#4a5a6a", shoes="#5a4030", armband=False, helmet=False, cap=None, age="kid", label="Caçula"),
    "heroi_t": dict(skin="#efc3a0", hair="#1e1610", hair_style="spiky", shirt="#4a5a7a", shirt2="#3a4866",
                    pants="#d8ccb0", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", label="Eren"),
    "heroi_kid": dict(skin="#efc3a0", hair="#1e1610", hair_style="spiky", shirt="#c8b890", shirt2="#a89870",
                    pants="#5a4a3a", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="kid", label="Eren criança"),
    "amiga_t": dict(skin="#f2d2b8", hair="#5a3a2a", hair_style="bun", shirt="#4a5a7a", shirt2="#3a4866",
                    pants="#d8ccb0", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", label="Mikasa"),
    "amigo_t": dict(skin="#f2c6a0", hair="#8a4a2a", hair_style="messy", shirt="#4a5a7a", shirt2="#3a4866",
                    pants="#d8ccb0", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", label="Armin"),
    "colega1": dict(skin="#e8b896", hair="#3a2a20", hair_style="short", shirt="#4a5a7a", shirt2="#3a4866",
                    pants="#d8ccb0", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", label="Colega"),
    "colega2": dict(skin="#c98a62", hair="#140e0a", hair_style="side", shirt="#4a5a7a", shirt2="#3a4866",
                    pants="#d8ccb0", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", label="Colega"),
    "mae_t": dict(skin="#f0c2a0", hair="#4a2a1a", hair_style="bun", shirt="#b8805a", shirt2="#9a6a48",
                    pants=None, dress="#b8805a", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", label="Mãe"),
    "heroi_dark": dict(skin="#d8b090", hair="#1e1610", hair_style="messy", shirt="#2a2a34", shirt2="#1e1e26",
                    pants="#2a2a34", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", stubble=True, label="Eren mais velho"),
    "estudante": dict(skin="#f2c6a0", hair="#4a3426", hair_style="side", shirt="#6a8a6a", shirt2="#567456",
                    pants="#3a3f52", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", glasses=True, label="Kaneki"),
    "estudante_branco": dict(skin="#e8c4a8", hair="#e8e8ec", hair_style="messy", shirt="#2a2a34", shirt2="#1e1e26",
                    pants="#2a2a34", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", label="Kaneki depois"),
    "garota_g": dict(skin="#f5d0b4", hair="#2a5a5a", hair_style="bun", shirt="#b8323a", shirt2="#9a2a30",
                    pants=None, dress="#b8323a", shoes="#2a2230", armband=False, helmet=False, cap=None, age="adult", label="Rize"),
    "amigo_g": dict(skin="#e8b896", hair="#d8a040", hair_style="spiky", shirt="#e0703a", shirt2="#c0582a",
                    pants="#3a3f52", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", label="Melhor amigo"),
    "barista": dict(skin="#efc3a0", hair="#a8a29a", hair_style="short", shirt="#f8f4ec", shirt2="#dcd6cc",
                    pants="#2a2a30", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="old", tie=True, label="Gerente"),
    "garcom": dict(skin="#f2d2b8", hair="#2a3a6a", hair_style="side", shirt="#f8f4ec", shirt2="#dcd6cc",
                    pants="#2a2a30", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", tie=True, label="Garçonete"),
    "cacador": dict(skin="#e0aa86", hair="#3a3430", hair_style="short", shirt="#6a6e7c", shirt2="#565a68",
                    pants="#3a3e4a", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", tie=True, label="Investigador"),
    "bear": dict(skin="#f0c8a4", hair="#6a4a32", hair_style="messy", shirt="#a8453a", shirt2="#8a3630",
                    pants="#3a4a6a", shoes="#2a2a30", armband=False, helmet=False, cap="beanie", age="adult", label="Bear"),
    "nikki": dict(skin="#f2cdb2", hair="#2a1e1a", hair_style="long", shirt="#7a9ad0", shirt2="#6a88bc",
                    pants=None, dress="#7a9ad0", shoes="#3a2a30", armband=False, helmet=False, cap=None, age="adult", flowers=True, label="Nikki"),
    "sarah": dict(skin="#f5d6be", hair="#e8c060", hair_style="pony", shirt="#5aa078", shirt2="#4a8866",
                    pants="#3a3f52", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", label="Sarah"),
    "ian": dict(skin="#d9a27c", hair="#1e1610", hair_style="spiky", shirt="#3a6a9a", shirt2="#2e5880",
                    pants="#4a4a52", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", stubble=True, label="Ian"),
    "onoda": dict(skin="#e8c39e", hair="#1a1410", hair_style="short", shirt="#6a7440", shirt2="#58612f",
                    pants="#5e6838", shoes="#3a2a20", armband=False, helmet=False, cap="field", flaps=True, age="adult", label="Onoda"),
    "onoda_selva": dict(skin="#d8ae86", hair="#1a1410", hair_style="short", shirt="#5a5e36", shirt2="#4a4e2a",
                    pants="#4e5430", shoes="#3a2a20", armband=False, helmet=False, cap="field", cap_c="#5a5e36", flaps=True, age="adult", stubble=True, label="Onoda na selva"),
    "onoda_civil": dict(skin="#e8c39e", hair="#1a1410", hair_style="short", shirt="#2a2a34", shirt2="#1e1e26",
                    pants="#2a2a34", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", tie=True, label="Onoda de terno"),
    "onoda_velho": dict(skin="#e2b994", hair="#c8c4bc", hair_style="short", shirt="#b8503a", shirt2="#9a4030",
                    pants="#4a5a7a", shoes="#5a3a26", armband=False, helmet=False, cap="straw", age="old", glasses=True, label="Onoda fazendeiro"),
    "soldado_j1": dict(skin="#e2b48e", hair="#1a1410", hair_style="short", shirt="#6a7440", shirt2="#58612f",
                    pants="#5e6838", shoes="#3a2a20", armband=False, helmet=False, cap="field", age="adult", label="Soldado"),
    "soldado_j2": dict(skin="#d4a47c", hair="#1a1410", hair_style="short", shirt="#6a7440", shirt2="#58612f",
                    pants="#5e6838", shoes="#3a2a20", armband=False, helmet=False, cap="field", age="adult", stubble=True, label="Soldado 2"),
    "suzuki": dict(skin="#ecc6a2", hair="#1a1410", hair_style="messy", shirt="#e0803a", shirt2="#c0682a",
                    pants="#3a4a6a", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="adult", label="Suzuki"),
    "comandante": dict(skin="#e2b994", hair="#9a968e", hair_style="side", shirt="#6a5a4a", shirt2="#584a3c",
                    pants="#3a3430", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="old", glasses=True, tie=True, label="Comandante"),
    "teddy": dict(skin="#efc6a2", hair="#c89a5a", hair_style="side", shirt="#8a7458", shirt2="#74604a",
                    pants="#4a4038", shoes="#2a2220", armband=False, helmet=False, cap="fedora", age="adult", tie=True, label="Teddy"),
    "chuck": dict(skin="#e8bc96", hair="#2a1a12", hair_style="short", shirt="#4a5468", shirt2="#3c4456",
                    pants="#3a3e4a", shoes="#1e1e24", armband=False, helmet=False, cap="fedora", cap_c="#6a6a72", age="adult", tie=True, label="Chuck"),
    "teddy_pac": dict(skin="#efc6a2", hair="#c89a5a", hair_style="side", shirt="#e8e4d8", shirt2="#d2cdbf",
                    pants="#d2cdbf", shoes="#8a8478", armband=False, helmet=False, cap=None, age="adult", stubble=True, label="Paciente 67"),
    "diretor": dict(skin="#e2b994", hair="#8a8680", hair_style="short", shirt="#f0f6f6", shirt2="#d0dede",
                    pants="#3a3a44", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="old", glasses=True, tie=True, label="Diretor"),
    "psiquiatra": dict(skin="#e8bc96", hair="#2a1a12", hair_style="short", shirt="#f0f6f6", shirt2="#d0dede",
                    pants="#3a3e4a", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", tie=True, label="Chuck psiquiatra"),
    "dolores": dict(skin="#f2d0b6", hair="#e0b860", hair_style="long", shirt="#a88ac8", shirt2="#9478b4",
                    pants=None, dress="#a88ac8", shoes="#5a3a4a", armband=False, helmet=False, cap=None, age="adult", label="Dolores"),
    "rachel": dict(skin="#e8c0a0", hair="#2a1a12", hair_style="long", shirt="#bcd4dc", shirt2="#a4bcc6",
                    pants=None, dress="#bcd4dc", shoes="#8a8478", armband=False, helmet=False, cap=None, age="adult", label="Rachel"),
    "light": dict(skin="#f2cdb0", hair="#8a5a32", hair_style="side", shirt="#3a4a6a", shirt2="#2e3c58",
                    pants="#3a4a6a", shoes="#2a2220", armband=False, helmet=False, cap=None, age="adult", tie=True, label="Light"),
    "detetive": dict(skin="#f0d8c8", hair="#14121a", hair_style="messy", shirt="#8a8a94", shirt2="#74747e",
                    pants="#4a5a7a", shoes="#e8d8c8", armband=False, helmet=False, cap=None, age="adult", bags=True, label="L"),
    "misa": dict(skin="#f5d6c2", hair="#f0a8c8", hair_style="long", shirt="#2a2230", shirt2="#1e1824",
                    pants=None, dress="#2a2230", shoes="#2a2230", armband=False, helmet=False, cap=None, age="adult", label="Misa"),
    "pai_light": dict(skin="#e2b994", hair="#3a3430", hair_style="short", shirt="#5a5a64", shirt2="#4a4a54",
                    pants="#3a3a44", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="old", glasses=True, tie=True, label="Pai"),
    "near": dict(skin="#f5e2d4", hair="#e8e8ee", hair_style="messy", shirt="#f0f0f4", shirt2="#d8d8e0",
                    pants="#e0e0e8", shoes="#c8c8d0", armband=False, helmet=False, cap=None, age="adult", label="Near"),
    "mello": dict(skin="#f2d0b4", hair="#f0d060", hair_style="side", shirt="#1e1e24", shirt2="#141418",
                    pants="#1e1e24", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", label="Mello"),
    "cooper": dict(skin="#e8bc96", hair="#6a4a32", hair_style="side", shirt="#4a6a8a", shirt2="#3c5a78",
                    pants="#5a5040", shoes="#4a3424", armband=False, helmet=False, cap=None, age="adult", stubble=True, label="Cooper"),
    "cooper_astro": dict(skin="#e8bc96", hair="#6a4a32", hair_style="side", shirt="#e8e8ec", shirt2="#d0d0d8",
                    pants="#d8d8e0", shoes="#8a8a94", armband=False, helmet=False, cap="astro", age="adult", stubble=True, medal=False, label="Cooper astronauta"),
    "murph_kid": dict(skin="#f2cdb2", hair="#6a3a22", hair_style="bob", shirt="#c8803a", shirt2="#b0702e",
                    pants="#4a5a7a", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="kid", label="Murph criança"),
    "murph": dict(skin="#f2cdb2", hair="#6a3a22", hair_style="long", shirt="#5a7a5a", shirt2="#4a6a4a",
                    pants="#3a3a44", shoes="#2a2220", armband=False, helmet=False, cap=None, age="adult", label="Murph adulta"),
    "murph_velha": dict(skin="#ecc8ae", hair="#e0dcd4", hair_style="bun", shirt="#c8d8e8", shirt2="#b0c4d8",
                    pants="#a8b8c8", shoes="#8a8a94", armband=False, helmet=False, cap=None, age="old", label="Murph idosa"),
    "tom_kid": dict(skin="#efc6a2", hair="#8a5a32", hair_style="short", shirt="#8a3a3a", shirt2="#742e2e",
                    pants="#4a5a7a", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="kid", label="Tom"),
    "professor": dict(skin="#ecc8ae", hair="#e8e4dc", hair_style="side", shirt="#4a4a54", shirt2="#3c3c46",
                    pants="#3a3a44", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="old", glasses=True, tie=True, label="Professor"),
    "astronauta2": dict(skin="#f2d0b6", hair="#d8b060", hair_style="bob", shirt="#e8e8ec", shirt2="#d0d0d8",
                    pants="#d8d8e0", shoes="#8a8a94", armband=False, helmet=False, cap="astro", age="adult", label="Cientista"),
    "voce": dict(skin="#e8b896", hair="#3a2a20", hair_style="spiky", shirt="#e0703a", shirt2="#c0582a",
                    pants="#3a4a6a", shoes="#2a2a30", armband=False, helmet=False, cap=None, age="adult", label="Você"),
    "amigo_ad": dict(skin="#c98a62", hair="#1e1410", hair_style="messy", shirt="#5aa0c8", shirt2="#4886ac",
                    pants="#4a4038", shoes="#2a2220", armband=False, helmet=False, cap=None, age="adult", stubble=True, label="Amigo"),
    "par": dict(skin="#f5d0b4", hair="#7a3a2a", hair_style="long", shirt="#c86a9a", shirt2="#b05a86",
                    pants=None, dress="#c86a9a", shoes="#5a3a4a", armband=False, helmet=False, cap=None, age="adult", label="Namorada"),
    "juiz_toga": dict(skin="#e8bc96", hair="#cfc8c0", hair_style="short", shirt="#1e1e26", shirt2="#14141a",
                    pants="#1e1e26", shoes="#141418", armband=False, helmet=False, cap=None, age="old", glasses=True, tie=True, label="Juiz"),
    "rafa": {'skin': '#c98a62', 'hair': '#1e1410', 'hair_style': 'curly', 'shirt': '#2a8a7a', 'shirt2': '#227066', 'pants': '#2a2a34', 'shoes': '#f0f0f0', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'build': 'slim', 'label': 'Rafa (jovem, cacheado)'},
    "bia": {'skin': '#f5d6be', 'hair': '#c8401e', 'hair_style': 'long_curly', 'shirt': '#f2c94c', 'shirt2': '#d8ae36', 'pants': None, 'shoes': '#5a3a26', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'dress': '#f2c94c', 'freckles': True, 'label': 'Bia (ruiva, sardas)'},
    "duda": {'skin': '#8a5a3c', 'hair': '#140e0a', 'hair_style': 'afro', 'shirt': '#e5566b', 'shirt2': '#c84a5c', 'pants': '#3a4a6a', 'shoes': '#f0f0f0', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'earrings': True, 'label': 'Duda (black power)'},
    "jorge": {'skin': '#e8b896', 'hair': '#5a5450', 'hair_style': 'bald', 'shirt': '#7a8a5a', 'shirt2': '#66744a', 'pants': '#5a4a3a', 'shoes': '#3a2a20', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'build': 'wide', 'mustache': True, 'beard_c': '#6a625a', 'label': 'Jorge (careca, bigode)'},
    "marcao": {'skin': '#a8704a', 'hair': '#1e1410', 'hair_style': 'buzz', 'shirt': '#2f3446', 'shirt2': '#23283a', 'pants': '#2f3446', 'shoes': '#141418', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'build': 'wide', 'beard': True, 'label': 'Marcão (barba, forte)'},
    "lia": {'skin': '#f0c8a4', 'hair': '#141418', 'hair_style': 'fringe', 'shirt': '#8a6ab0', 'shirt2': '#6e5294', 'pants': '#2a2a34', 'shoes': '#1e1e24', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'glasses': True, 'label': 'Lia (franja, óculos)'},
    "theo": {'skin': '#f5d6be', 'hair': '#e8c060', 'hair_style': 'messy', 'shirt': '#4a8ad0', 'shirt2': '#3a72b4', 'pants': '#e8d8b0', 'shoes': '#8a5a3a', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'freckles': True, 'build': 'slim', 'label': 'Theo (loiro)'},
    "nina": {'skin': '#d9a27c', 'hair': '#3a2a20', 'hair_style': 'pony', 'shirt': '#f08a3c', 'shirt2': '#d0702a', 'pants': '#2a3a5a', 'shoes': '#f0f0f0', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'label': 'Nina (rabo de cavalo)'},
    "kenji": {'skin': '#efc6a2', 'hair': '#141418', 'hair_style': 'fringe', 'shirt': '#3a3a44', 'shirt2': '#2a2a34', 'pants': '#3a3a44', 'shoes': '#141418', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'build': 'slim', 'label': 'Kenji (franja preta)'},
    "yumi": {'skin': '#f2d2b8', 'hair': '#1e1610', 'hair_style': 'long', 'shirt': '#e8a0c0', 'shirt2': '#d088a8', 'pants': None, 'shoes': '#5a3a4a', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'dress': '#e8a0c0', 'label': 'Yumi (cabelo longo)'},
    "rocky": {'skin': '#c98a62', 'hair': '#1a1410', 'hair_style': 'mohawk', 'shirt': '#1e1e24', 'shirt2': '#141418', 'pants': '#3a3a44', 'shoes': '#141418', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'earrings': True, 'label': 'Rocky (moicano)'},
    "dona_cida": {'skin': '#efc6a8', 'hair': '#e0dcd6', 'hair_style': 'curly', 'shirt': '#c86a9a', 'shirt2': '#b05a86', 'pants': None, 'shoes': '#5a3a4a', 'armband': False, 'helmet': False, 'cap': None, 'age': 'old', 'dress': '#c86a9a', 'glasses': True, 'label': 'Dona Cida (vovó)'},
    "seu_ze": {'skin': '#d9a27c', 'hair': '#e8e4dc', 'hair_style': 'bald', 'shirt': '#8a6a48', 'shirt2': '#745838', 'pants': '#4a4038', 'shoes': '#3a2a20', 'armband': False, 'helmet': False, 'cap': None, 'age': 'old', 'mustache': True, 'beard_c': '#e8e4dc', 'glasses': True, 'label': 'Seu Zé (vovô)'},
    "dra_ana": {'skin': '#e8b896', 'hair': '#4a2a1a', 'hair_style': 'bun', 'shirt': '#f0f6f6', 'shirt2': '#d0dede', 'pants': '#3a4a6a', 'shoes': '#1e1e24', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'glasses': True, 'label': 'Dra. Ana (médica/cientista)'},
    "detetive2": {'skin': '#d9a27c', 'hair': '#2a1e1a', 'hair_style': 'side', 'shirt': '#8a7458', 'shirt2': '#74604a', 'pants': '#4a4038', 'shoes': '#2a2220', 'armband': False, 'helmet': False, 'cap': 'fedora', 'age': 'adult', 'beard': True, 'tie': True, 'label': 'Detetive'},
    "policial2": {'skin': '#a8704a', 'hair': '#140e0a', 'hair_style': 'buzz', 'shirt': '#2c4a7a', 'shirt2': '#22385e', 'pants': '#22385e', 'shoes': '#141418', 'armband': False, 'helmet': False, 'cap': 'police', 'age': 'adult', 'label': 'Policial'},
    "chef2": {'skin': '#f0c8a4', 'hair': '#7a4a2a', 'hair_style': 'short', 'shirt': '#f8f8f4', 'shirt2': '#dcdcd4', 'pants': '#3a3a44', 'shoes': '#1e1e24', 'armband': False, 'helmet': False, 'cap': 'chef', 'age': 'adult', 'mustache': True, 'label': 'Cozinheiro'},
    "atleta": {'skin': '#6e4630', 'hair': '#0e0a08', 'hair_style': 'buzz', 'shirt': '#e8202a', 'shirt2': '#c01a22', 'pants': '#1e1e24', 'shoes': '#f0f0f0', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'build': 'wide', 'label': 'Atleta'},
    "gamer": {'skin': '#f5d6be', 'hair': '#5a8ad0', 'hair_style': 'messy', 'shirt': '#3a3a44', 'shirt2': '#2a2a34', 'pants': '#2a3a5a', 'shoes': '#e0703a', 'armband': False, 'helmet': False, 'cap': 'beanie', 'age': 'adult', 'cap_c': '#e0703a', 'build': 'slim', 'label': 'Gamer'},
    "empresaria": {'skin': '#c98a62', 'hair': '#2a1a12', 'hair_style': 'long', 'shirt': '#2a2a34', 'shirt2': '#1e1e26', 'pants': '#2a2a34', 'shoes': '#1e1e24', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'tie': False, 'earrings': True, 'label': 'Empresária'},
    "fazendeiro": {'skin': '#d9a27c', 'hair': '#5a3a22', 'hair_style': 'short', 'shirt': '#b8503a', 'shirt2': '#9a4030', 'pants': '#4a5a7a', 'shoes': '#5a3a26', 'armband': False, 'helmet': False, 'cap': 'straw', 'age': 'adult', 'beard': True, 'label': 'Fazendeiro'},
    "cientista": {'skin': '#f0c8a4', 'hair': '#e8e4dc', 'hair_style': 'messy', 'shirt': '#f0f6f6', 'shirt2': '#d0dede', 'pants': '#4a4a52', 'shoes': '#1e1e24', 'armband': False, 'helmet': False, 'cap': None, 'age': 'old', 'glasses': True, 'mustache': True, 'beard_c': '#e8e4dc', 'label': 'Cientista maluco'},
    "vilao": {'skin': '#e8c4a8', 'hair': '#14121a', 'hair_style': 'side', 'shirt': '#1e1e24', 'shirt2': '#141418', 'pants': '#1e1e24', 'shoes': '#141418', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'tie': True, 'mustache': True, 'build': 'slim', 'label': 'Vilão'},
    "estudante2": {'skin': '#8a5a3c', 'hair': '#140e0a', 'hair_style': 'curly', 'shirt': '#f2c94c', 'shirt2': '#d8ae36', 'pants': '#3a4a6a', 'shoes': '#e8e8ec', 'armband': False, 'helmet': False, 'cap': None, 'age': 'adult', 'glasses': True, 'build': 'slim', 'label': 'Estudante'},
    "truman": dict(skin="#f0c8a4", hair="#7a5232", hair_style="side", shirt="#8ab4d8", shirt2="#76a0c4",
                    pants="#5a5a64", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", tie=True, label="Truman"),
    "esposa_tv": dict(skin="#f5d6be", hair="#f0d070", hair_style="long", shirt="#f0a8b8", shirt2="#e094a6",
                    pants=None, dress="#f0a8b8", shoes="#c86a7a", armband=False, helmet=False, cap=None, age="adult", label="Esposa"),
    "amigo_tv": dict(skin="#d9a27c", hair="#2a1a12", hair_style="short", shirt="#c8a060", shirt2="#b08a4e",
                    pants="#4a4a52", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", label="Amigo"),
    "diretor_tv": dict(skin="#ecc8ae", hair="#d8d4cc", hair_style="short", shirt="#2a2a34", shirt2="#1e1e26",
                    pants="#2a2a34", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="old", glasses=True, stubble=True, label="Diretor"),
    "garota_campo": dict(skin="#f5d6c2", hair="#2a1a22", hair_style="long", shirt="#f8f4ec", shirt2="#e4ded2",
                    pants=None, dress="#3a4a7a", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="adult", label="Garota do interior"),
    "garoto_cidade": dict(skin="#f0c8a4", hair="#2a2430", hair_style="spiky", shirt="#f8f4ec", shirt2="#e4ded2",
                    pants="#2a3a5a", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", tie=False, label="Garoto de Tóquio"),
    "futurista": dict(skin="#e8c39e", hair="#5ac8e0", hair_style="side", shirt="#d8dce8", shirt2="#c0c6d6",
                    pants="#9aa4b8", shoes="#e8ecf4", armband=False, helmet=False, cap=None, age="adult", label="Pessoa do futuro"),
    "futurista2": dict(skin="#c88a62", hair="#f0a8c8", hair_style="bob", shirt="#a8e0d0", shirt2="#90ccbc",
                    pants="#7aa4b8", shoes="#e8ecf4", armband=False, helmet=False, cap=None, age="adult", label="Pessoa do futuro 2"),
    "dorminhoco": dict(skin="#f0c8a4", hair="#5a3a22", hair_style="messy", shirt="#5a7a9a", shirt2="#4a6a8a",
                    pants="#3a4a5a", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", stubble=True, label="Viajante do tempo"),
    "orfa": dict(skin="#f2cfb0", hair="#3a2a20", hair_style="bun", shirt="#9ad0c0", shirt2="#7ab8a8",
                    pants="#5a4a6a", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="kid", label="Menina"),
    # Thunderbolts (visual original nosso, só inspirado no papel)
    "yel": dict(skin="#f2d0b6", hair="#6a2a4a", hair_style="pony", shirt="#4a6a4a", shirt2="#3c5a3c",
                    pants="#3a3a44", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", label="Yelena (nossa)"),
    "valen": dict(skin="#e8c0a0", hair="#c8c4cc", hair_style="bob", shirt="#8a2a3a", shirt2="#741e2e",
                    pants="#8a2a3a", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Valentina (nossa)"),
    "agente_am": dict(skin="#e8b896", hair="#4a3020", hair_style="buzz", shirt="#5a6a7a", shirt2="#4a5a6a",
                    pants="#3a4450", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Agente (nosso)"),
    "fantasma_c": dict(skin="#d9a27c", hair="#1e1410", hair_style="long", shirt="#6a5a8a", shirt2="#584a78",
                    pants="#4a3e64", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", label="Fantasma (nossa)"),
    "treina_c": dict(skin="#e8bc96", hair="#2a4a4a", hair_style="short", shirt="#2a4a4a", shirt2="#1e3a3a",
                    pants="#1e2a2a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", label="Treinadora (nossa)"),
    "bob_c": dict(skin="#f0c8a4", hair="#c8a060", hair_style="curly", shirt="#e8dcc0", shirt2="#d4c6a8",
                    pants="#8a8478", shoes="#5a4a3a", armband=False, helmet=False, cap=None, age="adult", stubble=True, label="Bob (nosso)"),
    "sentinela_c": dict(skin="#f0c8a4", hair="#f0d070", hair_style="curly", shirt="#f2c94c", shirt2="#d8ae36",
                    pants="#e8e4dc", shoes="#f2c94c", armband=False, helmet=False, cap=None, age="adult", label="Sentinela (nosso)"),
    "bucky_c": dict(skin="#e8bc96", hair="#3a2a20", hair_style="side", shirt="#2a3a5a", shirt2="#1e2e4a",
                    pants="#2a3a5a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", tie=True, beard=True, label="Bucky (nosso)"),
    "guardiao_c": dict(skin="#e8b896", hair="#8a7a6a", hair_style="bald", shirt="#b8642a", shirt2="#9a5222",
                    pants="#4a3a2a", shoes="#2a1a12", armband=False, helmet=False, cap=None, age="adult", build="wide", beard=True, beard_c="#8a7a6a", label="Guardião (nosso)"),
    # Attack on Titan (visual original nosso)
    "eren_c": dict(skin="#efc6a2", hair="#1e2440", hair_style="messy", shirt="#2a6a6a", shirt2="#1e5656",
                    pants="#e8dcc0", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Eren (nosso)"),
    "eren_frio": dict(skin="#e8bc96", hair="#1e2440", hair_style="long", shirt="#1e1e26", shirt2="#14141a",
                    pants="#2a2a34", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="slim", stubble=True, label="Eren adulto (nosso)"),
    "mika_c": dict(skin="#f2d0b6", hair="#8a3a22", hair_style="pony", shirt="#5a6a8a", shirt2="#4a5a78",
                    pants="#e8dcc0", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="adult", label="Mikasa (nossa)"),
    "armin_c": dict(skin="#f5d6be", hair="#6a4a2a", hair_style="curly", shirt="#c8a040", shirt2="#b08a30",
                    pants="#e8dcc0", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Armin (nosso)"),
    "reiner_c": dict(skin="#e8b896", hair="#3a2a20", hair_style="buzz", shirt="#6a7440", shirt2="#58612f",
                    pants="#e8dcc0", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Reiner (nosso)"),
    "berth_c": dict(skin="#d9a27c", hair="#7a3a22", hair_style="side", shirt="#6a7440", shirt2="#58612f",
                    pants="#e8dcc0", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Bertholdt (nosso)"),
    "mae_eren": dict(skin="#f0c2a0", hair="#3a2a20", hair_style="bun", shirt="#c8806a", shirt2="#b06a56",
                    pants=None, dress="#c8806a", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="adult", label="Mãe (nossa)"),
    # Duna: Parte Dois (visual original nosso, só inspirado no papel)
    "paul_c": dict(skin="#efc6a2", hair="#6a3a1e", hair_style="messy", shirt="#8a7a5a", shirt2="#74664a",
                    pants="#5a4e3a", shoes="#3a2e22", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Paul (nosso)"),
    "chani_c": dict(skin="#c98a62", hair="#1e1410", hair_style="long_curly", shirt="#a0563a", shirt2="#86462e",
                    pants="#5a3e2e", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Chani (nossa)"),
    "jessica_c": dict(skin="#f2d0b6", hair="#c8a86a", hair_style="bun", shirt="#2a2230", shirt2="#1e1824",
                    pants=None, dress="#2a2230", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", label="Jessica (nossa)"),
    "feyd_c": dict(skin="#ece8e4", hair="#ece8e4", hair_style="bald", shirt="#1a1a1e", shirt2="#101014",
                    pants="#1a1a1e", shoes="#0a0a0c", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Feyd (nosso)"),
    "barao_c": dict(skin="#e4e0dc", hair="#e4e0dc", hair_style="bald", shirt="#2a2a30", shirt2="#1e1e24",
                    pants="#2a2a30", shoes="#0a0a0c", armband=False, helmet=False, cap=None, age="old", build="wide", label="Barão (nosso)"),
    "imperador_c": dict(skin="#e8c4a4", hair="#b8b2aa", hair_style="short", shirt="#c8a040", shirt2="#a8862e",
                    pants="#5a4a2a", shoes="#2a2018", armband=False, helmet=False, cap=None, age="old", beard=True, beard_c="#b8b2aa", medal=True, label="Imperador (nosso)"),
    "irulan_c": dict(skin="#f5dcc6", hair="#e8d8a8", hair_style="long", shirt="#b8c4d8", shirt2="#9eaac0",
                    pants=None, dress="#b8c4d8", shoes="#8a96aa", armband=False, helmet=False, cap=None, age="adult", label="Irulan (nossa)"),
    "stilgar_c": dict(skin="#a8704a", hair="#1e1410", hair_style="buzz", shirt="#6a5a44", shirt2="#584a36",
                    pants="#4a3e2e", shoes="#2a2018", armband=False, helmet=False, cap=None, age="adult", build="wide", beard=True, label="Stilgar (nosso)"),
    # Spy x Family (visual original nosso)
    "espiao_c": dict(skin="#efc6a2", hair="#4a3426", hair_style="side", shirt="#4a5a72", shirt2="#3c4a60",
                    pants="#3c4a60", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", tie=True, label="Crepúsculo (nosso)"),
    "yor_c": dict(skin="#f5dcc6", hair="#7a1e2e", hair_style="long", shirt="#2f5a4a", shirt2="#244a3c",
                    pants=None, dress="#2f5a4a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Yor (nossa)"),
    "anya_c": dict(skin="#f5d6be", hair="#5ac8b0", hair_style="bob", shirt="#f2c94c", shirt2="#d8ae36",
                    pants=None, dress="#f2c94c", shoes="#5a3a26", armband=False, helmet=False, cap=None, age="kid", label="Anya (nossa)"),
    "damian_c": dict(skin="#f2d0b6", hair="#b8864a", hair_style="spiky", shirt="#2a3a6a", shirt2="#1e2e58",
                    pants="#2a3a6a", shoes="#141418", armband=False, helmet=False, cap=None, age="kid", tie=True, label="Damian (nosso)"),
    "politico_c": dict(skin="#e8c4a4", hair="#9a948c", hair_style="short", shirt="#2a2a32", shirt2="#1e1e26",
                    pants="#2a2a32", shoes="#0a0a0c", armband=False, helmet=False, cap=None, age="old", tie=True, mustache=True, beard_c="#9a948c", label="Político (nosso)"),
    # Papai Noel (ImaginaSó)
    "noel_c": dict(skin="#f2c6a8", hair="#f8f4ec", hair_style="short", shirt="#d23b3b", shirt2="#b02e2e",
                    pants="#d23b3b", shoes="#1e1e24", armband=False, helmet=False, cap="santa", age="old", build="wide", beard=True, beard_c="#f8f4ec", label="Papai Noel (nosso)"),
    # Vingadores: Doutor Destino (visual original nosso, só inspirado no papel)
    "destino_c": dict(skin="#b8863e", hair="#3a1a4a", hair_style="long", shirt="#4a1e5a", shirt2="#3a144a",
                    pants="#2a1030", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Destino mascarado (nosso)"),
    "stark_c": dict(skin="#e8bc96", hair="#2a1e1a", hair_style="side", shirt="#3a3a44", shirt2="#2a2a34",
                    pants="#2a2a34", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", beard=True, label="Rosto Stark (nosso)"),
    "thor_c": dict(skin="#f0c8a4", hair="#a8502a", hair_style="long", shirt="#3a5a6a", shirt2="#2c4a5a",
                    pants="#2a3440", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", build="wide", beard=True, label="Thor (nosso)"),
    "steve_c": dict(skin="#efc6a2", hair="#6a4a2a", hair_style="short", shirt="#5a6a3a", shirt2="#4a582e",
                    pants="#3a3a2a", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Steve (nosso)"),
    "reed_c": dict(skin="#efc6a2", hair="#4a3a30", hair_style="side", shirt="#d87a2a", shirt2="#b86222",
                    pants="#2a2a34", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Reed (nosso)"),
    "wanda_c": dict(skin="#f2d0b6", hair="#1e1410", hair_style="long", shirt="#2a7a7a", shirt2="#1e6262",
                    pants=None, dress="#2a7a7a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", label="Wanda (nossa)"),
    "loki_c": dict(skin="#efd6c2", hair="#141418", hair_style="long", shirt="#c8a040", shirt2="#a8862e",
                    pants="#2a2a34", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Loki (nosso)"),
    "heroi_aranha_c": dict(skin="#efc6a2", hair="#5a3a26", hair_style="messy", shirt="#3a4a8a", shirt2="#2e3c74",
                    pants="#2a2a34", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Herói aranha (nosso)"),
    # Demon Slayer: Castelo Infinito (visual original nosso)
    "tanj_c": dict(skin="#efc6a2", hair="#2a3a5a", hair_style="spiky", shirt="#c8642a", shirt2="#a8501e",
                    pants="#2a2a34", shoes="#e8dcc0", armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, label="Tanjiro (nosso)"),
    "giyu_c": dict(skin="#f0c8a4", hair="#3a2a20", hair_style="pony", shirt="#4a7a6a", shirt2="#3a6658",
                    pants="#2a2a34", shoes="#e8dcc0", armband=False, helmet=False, cap=None, age="adult", label="Giyu (nosso)"),
    "shinobu_c": dict(skin="#f5dcc6", hair="#e8a0c0", hair_style="bob", shirt="#e8e0f0", shirt2="#d0c6dc",
                    pants="#2a2a34", shoes="#e8dcc0", armband=False, helmet=False, cap=None, age="adult", label="Shinobu (nossa)"),
    "douma_c": dict(skin="#f2e6dc", hair="#5ac8e0", hair_style="long", shirt="#8a2a4a", shirt2="#741e3c",
                    pants="#2a1a2a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", label="Douma (nosso)"),
    "zenitsu_c": dict(skin="#f2d0b6", hair="#e07a3a", hair_style="spiky", shirt="#5a8ad0", shirt2="#4a74b8",
                    pants="#2a2a34", shoes="#e8dcc0", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Zenitsu (nosso)"),
    "kaigaku_c": dict(skin="#d8ccd8", hair="#6a6a74", hair_style="short", shirt="#3a2a4a", shirt2="#2c1e3a",
                    pants="#1e1e26", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Kaigaku (nosso)"),
    "akaza_c": dict(skin="#d8c8e8", hair="#e8e4dc", hair_style="buzz", shirt="#2a2a34", shirt2="#1e1e26",
                    pants="#e8dcc0", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Akaza (nosso)"),
    "hakuji_c": dict(skin="#efc6a2", hair="#3a2a20", hair_style="buzz", shirt="#8a7458", shirt2="#74604a",
                    pants="#4a4038", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Akaza humano (nosso)"),
    "koyuki_c": dict(skin="#f5dcc6", hair="#3a2a20", hair_style="long", shirt="#e8c0d0", shirt2="#d0a8b8",
                    pants=None, dress="#e8c0d0", shoes="#5a3a4a", armband=False, helmet=False, cap=None, age="adult", label="Moça amada (nossa)"),
    "muzan_c": dict(skin="#efe0d8", hair="#2a1a2a", hair_style="side", shirt="#3a3a4a", shirt2="#2c2c3a",
                    pants="#3a3a4a", shoes="#0a0a0c", armband=False, helmet=False, cap=None, age="adult", build="slim", tie=False, label="Muzan (nosso)"),
    # Duro de Matar (visual original nosso, só inspirado no papel)
    "mcclane_c": dict(skin="#e8bc96", hair="#5a3a26", hair_style="buzz", shirt="#7a8a6a", shirt2="#66765a",
                    pants="#3a4a5a", shoes="#e8bc96", armband=False, helmet=False, cap=None, age="adult", build="wide", label="McClane (nosso)"),
    "holly_c": dict(skin="#f2d0b6", hair="#c8843a", hair_style="long_curly", shirt="#2a5a8a", shirt2="#204a74",
                    pants=None, dress="#2a5a8a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Holly (nossa)"),
    "hans_c": dict(skin="#efd6c2", hair="#3a2a20", hair_style="side", shirt="#5a5a64", shirt2="#4a4a54",
                    pants="#4a4a54", shoes="#0a0a0c", armband=False, helmet=False, cap=None, age="adult", build="slim", tie=True, beard=True, beard_c="#3a2a20", label="Hans (nosso)"),
    # Bleach (visual original nosso)
    "ichigo_c": dict(skin="#efc6a2", hair="#5ac8b0", hair_style="spiky", shirt="#2e2a5a", shirt2="#24204a",
                    pants="#2e2a5a", shoes="#e8dcc0", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Ichigo (nosso)"),
    "rukia_c": dict(skin="#f5dcc6", hair="#c88ae8", hair_style="bob", shirt="#3a2a4a", shirt2="#2c1e3a",
                    pants=None, dress="#3a2a4a", shoes="#e8dcc0", armband=False, helmet=False, cap=None, age="adult", label="Rukia (nossa)"),
    "aizen_c": dict(skin="#efd0b4", hair="#4a2a5a", hair_style="side", shirt="#f0ece4", shirt2="#d8d2c6",
                    pants="#f0ece4", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", label="Aizen (nosso)"),
    "yhwach_c": dict(skin="#e0c4a8", hair="#7a1e2e", hair_style="long", shirt="#1e1e26", shirt2="#141418",
                    pants="#1e1e26", shoes="#0a0a0c", armband=False, helmet=False, cap=None, age="adult", build="wide", beard=True, beard_c="#7a1e2e", label="Yhwach (nosso)"),
    # Duna: Parte Três (visual original nosso)
    "paul_imp": dict(skin="#efc6a2", hair="#4a2a16", hair_style="messy", shirt="#1e1a22", shirt2="#2e2414",
                    pants="#1e1a22", shoes="#141016", armband=False, helmet=False, cap=None, age="adult", build="slim", stubble=True, label="Paul imperador (nosso)"),
    "paul_cego": dict(skin="#e8bea0", hair="#4a2a16", hair_style="messy", shirt="#6a5a44", shirt2="#584a36",
                    pants="#4a3e2e", shoes="#2a2018", armband=False, helmet=False, cap=None, age="adult", build="slim", stubble=True, scarf=True, label="Paul cego (nosso)"),
    "alia_c": dict(skin="#f2d4bc", hair="#7a2e3a", hair_style="bob", shirt="#1a2a2e", shirt2="#14222a",
                    pants=None, dress="#1a2a2e", shoes="#0e1416", armband=False, helmet=False, cap=None, age="adult", label="Alia (nossa)"),
    "scytale_c": dict(skin="#c4c8d2", hair="#c4c8d2", hair_style="bald", shirt="#5a3a6a", shirt2="#4a2e5a",
                    pants="#3a2a4a", shoes="#1e1424", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Scytale (nosso)"),
    "hayt_c": dict(skin="#d8a880", hair="#b8b8c4", hair_style="buzz", shirt="#4a5260", shirt2="#3c4450",
                    pants="#2e343e", shoes="#1a1e24", armband=False, helmet=False, cap=None, age="adult", build="wide", beard=True, beard_c="#9a9aa6", label="Hayt (nosso)"),
    # Frieren (visual original nosso)
    "frieren_c": dict(skin="#f5e0d0", hair="#b8a8e8", hair_style="long", shirt="#2e7a7a", shirt2="#246464",
                    pants=None, dress="#2e7a7a", shoes="#5a3a2a", armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, label="Frieren (nossa)"),
    "himmel_c": dict(skin="#efc6a2", hair="#e8b84a", hair_style="side", shirt="#8a2a3a", shirt2="#72222e",
                    pants="#3a3040", shoes="#4a3020", armband=False, helmet=False, cap=None, age="adult", label="Himmel (nosso)"),
    "himmel_velho": dict(skin="#ecc8aa", hair="#e8e4dc", hair_style="side", shirt="#8a2a3a", shirt2="#72222e",
                    pants="#3a3040", shoes="#4a3020", armband=False, helmet=False, cap=None, age="old", mustache=True, label="Himmel idoso (nosso)"),
    "fern_c": dict(skin="#f2d0b4", hair="#c8643a", hair_style="bun", shirt="#3a6a3a", shirt2="#2e562e",
                    pants=None, dress="#3a6a3a", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", label="Fern (nossa)"),
    "stark_a": dict(skin="#e8b896", hair="#1e1e24", hair_style="spiky", shirt="#c87a2a", shirt2="#a8621e",
                    pants="#3a3a48", shoes="#2a2018", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Stark guerreiro (nosso)"),
    "aura_c": dict(skin="#e4dcec", hair="#5ab87a", hair_style="long", shirt="#3a1e4a", shirt2="#2c163a",
                    pants=None, dress="#3a1e4a", shoes="#1a0e22", armband=False, helmet=False, cap=None, age="adult", label="Aura (nossa)"),
    "serie_c": dict(skin="#f5dcc6", hair="#e8c060", hair_style="long_curly", shirt="#f0ece4", shirt2="#b8323a",
                    pants=None, dress="#f0ece4", shoes="#b8323a", armband=False, helmet=False, cap=None, age="adult", label="Serie (nossa)"),
    # Vingadores: Ultimato (visual original nosso, só inspirado no papel)
    "tony_c": dict(skin="#e8bc96", hair="#2a1e1a", hair_style="side", shirt="#3a5a7a", shirt2="#2e4a66",
                    pants="#2e3a4a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", beard=True, label="Tony de armadura azul (nosso)"),
    "titan_c": dict(skin="#8a9a7a", hair="#8a9a7a", hair_style="bald", shirt="#6a2a2a", shirt2="#561e1e",
                    pants="#3a2a2a", shoes="#1e1414", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Titã louco (nosso)"),
    "natasha_c": dict(skin="#f2d4bc", hair="#2a2a34", hair_style="bob", shirt="#2e4a3a", shirt2="#243c2e",
                    pants="#1e2a22", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", label="Natasha (nossa)"),
    "hulk_c": dict(skin="#7a9a6a", hair="#1e2418", hair_style="buzz", shirt="#5a3a6a", shirt2="#4a2e5a",
                    pants="#5a3a6a", shoes="#7a9a6a", armband=False, helmet=False, cap=None, age="adult", build="wide", glasses=True, label="Hulk professor (nosso)"),
    "formiga_c": dict(skin="#efc6a2", hair="#6a4a2a", hair_style="short", shirt="#d8a030", shirt2="#b8861e",
                    pants="#2a2a34", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", label="Homem-Formiga (nosso)"),
    # One Punch Man (visual original nosso)
    # O Grande Truque (visual original nosso)
    "angier_c": dict(skin="#efc6a2", hair="#3a2a20", hair_style="side", shirt="#2a2a3a", shirt2="#7a1e2a",
                    pants="#1e1e28", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", tie=True, mustache=True, label="Angier mágico (nosso)"),
    "borden_c": dict(skin="#e8bc96", hair="#8a5a2a", hair_style="messy", shirt="#3a4a3a", shirt2="#2a3a2a",
                    pants="#2a2a2a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", stubble=True, label="Borden mágico (nosso)"),
    "borden_gemeo": dict(skin="#e8bc96", hair="#8a5a2a", hair_style="messy", shirt="#5a4a3a", shirt2="#4a3a2e",
                    pants="#2a2a2a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", beard=True, glasses=True, label="Gêmeo de Borden (nosso)"),
    "julia_c": dict(skin="#f2d0b4", hair="#c87a3a", hair_style="bun", shirt="#5a8a9a", shirt2="#4a7a8a",
                    pants=None, dress="#5a8a9a", shoes="#2a2230", armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Julia assistente (nossa)"),
    "tesla_c": dict(skin="#efd2b8", hair="#1e1e24", hair_style="side", shirt="#3a3a4a", shirt2="#2e2e3c",
                    pants="#2a2a34", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="slim", mustache=True, label="Inventor Tesla (nosso)"),
    # Fullmetal Alchemist (visual original nosso)
    "ed_c": dict(skin="#f2d0b4", hair="#2a2e4a", hair_style="spiky", shirt="#2e7a8a", shirt2="#246474",
                    pants="#1e1e28", shoes="#5a3a2a", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Ed alquimista (nosso)"),
    "al_c": dict(skin="#f2d0b4", hair="#8a4a2a", hair_style="short", shirt="#c8a85a", shirt2="#b0924a",
                    pants="#3a3a46", shoes="#2a2230", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Al de carne e osso (nosso)"),
    "mae_ed_c": dict(skin="#f2d0b4", hair="#1e1a20", hair_style="long", shirt="#a88ac8", shirt2="#9478b4",
                    pants=None, dress="#a88ac8", shoes="#5a3a2a", armband=False, helmet=False, cap=None, age="adult", label="Mãe dos irmãos (nossa)"),
    "pai_hom_c": dict(skin="#e8dcd0", hair="#d8d4cc", hair_style="long", shirt="#f0ece4", shirt2="#d8d0c4",
                    pants="#d8d0c4", shoes="#8a8478", armband=False, helmet=False, cap=None, age="old", beard=True, label="O Pai (nosso)"),
    "mustang_c": dict(skin="#efc6a2", hair="#7a2a2a", hair_style="side", shirt="#3a5a3a", shirt2="#2e4a2e",
                    pants="#2a3a2a", shoes="#141418", armband=False, helmet=False, cap="officer", age="adult", label="Mustang (nosso)"),
    "saitama_c": dict(skin="#f2d0b4", hair="#f2d0b4", hair_style="bald", shirt="#2a8a8a", shirt2="#1e7272",
                    pants="#2a8a8a", shoes="#e5383b", armband=False, helmet=False, cap=None, age="adult", label="Saitama (nosso)"),
    "genos_c": dict(skin="#e8d8cc", hair="#a83a2a", hair_style="spiky", shirt="#8a9aa8", shirt2="#74848f",
                    pants="#2a2a34", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Genos ciborgue (nosso)"),
    "boros_c": dict(skin="#c8a0d8", hair="#e8e4dc", hair_style="long", shirt="#5a4a1e", shirt2="#4a3c16",
                    pants="#3a2e12", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Boros (nosso)"),
    "monstro_c": dict(skin="#8ab04a", hair="#8ab04a", hair_style="bald", shirt="#4a6a2a", shirt2="#3a5a1e",
                    pants="#3a4a1e", shoes="#2a3414", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Monstro (nosso)"),
    # Clube da Luta (visual original nosso)
    "narrador_c": dict(skin="#efd2b8", hair="#6a4a30", hair_style="side", shirt="#a8c8e8", shirt2="#8ab0d4",
                    pants="#4a4e5a", shoes="#2a2420", armband=False, helmet=False, cap=None, age="adult", tie=True, build="slim", label="Narrador (nosso)"),
    "tyler_c": dict(skin="#e8bc96", hair="#1e1a1e", hair_style="mohawk", shirt="#e8a02a", shirt2="#2e7a4a",
                    pants="#3a2a3a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", stubble=True, label="Tyler (nosso)"),
    "marla_c": dict(skin="#f2d0b4", hair="#6a3a8a", hair_style="curly", shirt="#2e4a3a", shirt2="#243a2e",
                    pants=None, dress="#2e4a3a", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Marla (nossa)"),
    # Code Geass (visual original nosso)
    "lelouch_c": dict(skin="#f2d8c4", hair="#d8dce8", hair_style="side", shirt="#1e3a5a", shirt2="#c8a03a",
                    pants="#1a2230", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Lelouch (nosso)"),
    "suzaku_c": dict(skin="#e8bc96", hair="#b8442a", hair_style="buzz", shirt="#3a7a4a", shirt2="#2e6a3e",
                    pants="#e8e4d8", shoes="#3a2a20", armband=False, helmet=False, cap=None, age="adult", label="Suzaku (nosso)"),
    "cc_c": dict(skin="#f2d8c4", hair="#e88a3a", hair_style="long", shirt="#2a2e5a", shirt2="#22264e",
                    pants=None, dress="#2a2e5a", shoes="#1e1e24", armband=False, helmet=False, cap=None, age="adult", label="C.C. (nossa)"),
    "euphie_c": dict(skin="#f2d0b4", hair="#e8d06a", hair_style="bun", shirt="#8ac8e8", shirt2="#7ab8d8",
                    pants=None, dress="#8ac8e8", shoes="#e8e4d8", armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Euphemia (nossa)"),
    "rei_c": dict(skin="#e8c4a4", hair="#e8e8ec", hair_style="long", shirt="#8a1e2a", shirt2="#c8a03a",
                    pants="#3a1a20", shoes="#141418", armband=False, helmet=False, cap=None, age="old", beard=True, build="wide", label="Imperador (nosso)"),
    # Gremlins (visual original nosso)
    "billy_c": dict(skin="#f2d0b4", hair="#c8903a", hair_style="curly", shirt="#3a8a6a", shirt2="#2e7258",
                    pants="#3a4a6a", shoes="#5a3a2a", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Billy (nosso)"),
    "pai_rand_c": dict(skin="#efc6a2", hair="#8a6a4a", hair_style="side", shirt="#a8743a", shirt2="#8e5e2c",
                    pants="#4a3a2e", shoes="#2a1e18", armband=False, helmet=False, cap=None, age="old", mustache=True, glasses=True, tie=True, label="Pai inventor (nosso)"),
    "mae_billy_c": dict(skin="#f2d0b4", hair="#8a3a2a", hair_style="bun", shirt="#e8a8b8", shirt2="#d494a4",
                    pants=None, dress="#e8a8b8", shoes="#5a3a2a", armband=False, helmet=False, cap=None, age="adult", label="Mãe do Billy (nossa)"),
    "velho_loja_c": dict(skin="#e8c49a", hair="#e8e4dc", hair_style="bald", shirt="#5a2a4a", shirt2="#4a2240",
                    pants="#3a2a34", shoes="#141418", armband=False, helmet=False, cap=None, age="old", beard=True, label="Velho da loja (nosso)"),
    # Jujutsu Kaisen (visual original nosso)
    "yuji_c": dict(skin="#efc6a2", hair="#2e9a8a", hair_style="spiky", shirt="#c8902a", shirt2="#2a2a3a",
                    pants="#2a2a3a", shoes="#e8e4d8", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Yuji (nosso)"),
    "sukuna_c": dict(skin="#efc6a2", hair="#2a1a2e", hair_style="spiky", shirt="#c8902a", shirt2="#2a2a3a",
                    pants="#2a2a3a", shoes="#e8e4d8", armband=False, helmet=False, cap=None, age="adult", build="slim", marks="#e02a3a", label="Sukuna no Yuji (nosso)"),
    "gojo_c": dict(skin="#f2d8c4", hair="#e8c84a", hair_style="messy", shirt="#6a1e3a", shirt2="#561830",
                    pants="#2a1a24", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", blindfold="#5a2a8a", label="Gojo (nosso)"),
    "kenjaku_c": dict(skin="#efd2b8", hair="#4a2a6a", hair_style="long", shirt="#6a6a3a", shirt2="#5a5a30",
                    pants="#4a4a2a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", stitch=True, label="Feiticeiro de mil anos (nosso)"),
    "megumi_c": dict(skin="#efd2b8", hair="#3a4a8a", hair_style="fringe", shirt="#2a2a3a", shirt2="#22222e",
                    pants="#2a2a3a", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Amigo feiticeiro (nosso)"),
    "nobara_c": dict(skin="#f2d0b4", hair="#e8783a", hair_style="short", shirt="#2a2a3a", shirt2="#22222e",
                    pants=None, dress="#2a2a3a", shoes="#5a3a2a", armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Amiga feiticeira (nossa)"),
    # Esqueceram de Mim (visual original nosso)
    "kevin_c": dict(skin="#f2d0b4", hair="#3a2a1e", hair_style="fringe", shirt="#2e8a5a", shirt2="#267a4e",
                    pants="#3a4a6a", shoes="#5a3a2a", armband=False, helmet=False, cap=None, age="kid", label="Kevin (nosso)"),
    "harry_c": dict(skin="#e8bc96", hair="#b8442a", hair_style="buzz", shirt="#5a3a6a", shirt2="#4a2e5a",
                    pants="#3a3a44", shoes="#2a1e18", armband=False, helmet=False, cap="beanie", age="adult", build="wide", mustache=True, label="Harry ladrão (nosso)"),
    "marv_c": dict(skin="#f2d0b4", hair="#e8c84a", hair_style="curly", shirt="#c86a2a", shirt2="#a8581e",
                    pants="#4a3a2a", shoes="#2a1e18", armband=False, helmet=False, cap=None, age="adult", build="slim", stubble=True, label="Marv ladrão (nosso)"),
    "marley_c": dict(skin="#e8c49a", hair="#e8e4dc", hair_style="bald", shirt="#2e5a4a", shirt2="#244a3c",
                    pants="#3a3a34", shoes="#141418", armband=False, helmet=False, cap=None, age="old", beard=True, scarf=True, label="Velho Marley (nosso)"),
    "kate_c": dict(skin="#f2d0b4", hair="#1e1a1e", hair_style="long", shirt="#3a6ab8", shirt2="#2e5aa0",
                    pants=None, dress="#3a6ab8", shoes="#2a1e18", armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Mãe do Kevin (nossa)"),
    # Solo Leveling (visual original nosso)
    "jinwoo_c": dict(skin="#efd2b8", hair="#3a5a8a", hair_style="fringe", shirt="#2a6a6a", shirt2="#22585a",
                    pants="#1e2a30", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Jinwoo (nosso)"),
    "jinwoo_sombra_c": dict(skin="#e8ccb4", hair="#5a3a8a", hair_style="fringe", shirt="#14101e", shirt2="#7a4ad8",
                    pants="#14101e", shoes="#141418", armband=False, helmet=False, cap=None, age="adult", build="slim", marks="#7a4ad8", label="Jinwoo Monarca (nosso)"),
    "igris_c": dict(skin="#c8ccd4", hair="#e8e4dc", hair_style="long", shirt="#5a6a8a", shirt2="#c8a03a",
                    pants="#3a4458", shoes="#2a2e3a", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Igris cavaleiro (nosso)"),
    "mae_jinwoo_c": dict(skin="#efd2b8", hair="#4a3a3a", hair_style="bun", shirt="#e8e4dc", shirt2="#d8d4cc",
                    pants=None, dress="#e8e4dc", shoes="#e8e4dc", armband=False, helmet=False, cap=None, age="old", label="Mãe do Jinwoo (nossa)"),
    "cacador_c": dict(skin="#e8bc96", hair="#2a2a2e", hair_style="buzz", shirt="#8a5a2a", shirt2="#74481e",
                    pants="#3a3a34", shoes="#2a1e18", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Caçador do grupo (nosso)"),
    # Top Gun: Maverick (visual original nosso)
    "maverick_c": dict(skin="#efc6a2", hair="#5a3a22", hair_style="side", shirt="#3a6a8a", shirt2="#2e5a78",
                    pants="#3a6a8a", shoes="#2a1e18", armband=False, helmet=False, cap=None, age="adult", sunglasses=True, label="Maverick (nosso)"),
    "maverick_sem_oculos_c": dict(skin="#efc6a2", hair="#5a3a22", hair_style="side", shirt="#3a6a8a", shirt2="#2e5a78",
                    pants="#3a6a8a", shoes="#2a1e18", armband=False, helmet=False, cap=None, age="adult", label="Maverick (nosso)"),
    "rooster_c": dict(skin="#e8bc96", hair="#c8903a", hair_style="short", shirt="#8a5a3a", shirt2="#74482e",
                    pants="#8a5a3a", shoes="#2a1e18", armband=False, helmet=False, cap=None, age="adult", mustache=True, build="wide", label="Rooster (nosso)"),
    "hangman_c": dict(skin="#f2d0b4", hair="#e8c84a", hair_style="side", shirt="#5a5a7a", shirt2="#4a4a6a",
                    pants="#5a5a7a", shoes="#2a1e18", armband=False, helmet=False, cap=None, age="adult", build="slim", label="Hangman (nosso)"),
    "almirante_c": dict(skin="#b97a55", hair="#d8d2cc", hair_style="buzz", shirt="#e8e4dc", shirt2="#c8a03a",
                    pants="#e8e4dc", shoes="#141418", armband=False, helmet=False, cap="officer", age="old", medal=True, label="Almirante (nosso)"),
    "piloto_c": dict(skin="#c98a62", hair="#2a1a12", hair_style="pony", shirt="#6a7a4a", shirt2="#5a6a3e",
                    pants="#6a7a4a", shoes="#2a1e18", armband=False, helmet=False, cap=None, age="adult", label="Pilota do time (nossa)"),
    # Dragon Ball Z (visual original nosso, nunca a paleta oficial)
    "goku_c": dict(skin="#efc6a2", hair="#1e3a4a", hair_style="spiky", shirt="#2a5aa8", shirt2="#e8e4dc",
                    pants="#2a5aa8", shoes="#e8e4dc", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Goku (nosso)"),
    "goku_super_c": dict(skin="#efc6a2", hair="#e8f4ff", hair_style="spiky", shirt="#2a5aa8", shirt2="#e8e4dc",
                    pants="#2a5aa8", shoes="#e8e4dc", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Goku poder máximo (nosso)"),
    "gohan_c": dict(skin="#efc6a2", hair="#1e3a4a", hair_style="spiky", shirt="#3a8a6a", shirt2="#e8c84a",
                    pants="#3a8a6a", shoes="#8a5a3a", armband=False, helmet=False, cap=None, age="kid", label="Gohan (nosso)"),
    "gohan_super_c": dict(skin="#efc6a2", hair="#9ae8ff", hair_style="spiky", shirt="#3a8a6a", shirt2="#e8c84a",
                    pants="#3a8a6a", shoes="#8a5a3a", armband=False, helmet=False, cap=None, age="kid", marks="#6ad0ff", label="Gohan poder máximo (nosso)"),
    "cell_c": dict(skin="#b8a0d8", hair="#5a2a6a", hair_style="mohawk", shirt="#e8783a", shirt2="#3a1a3a",
                    pants="#3a1a3a", shoes="#e8783a", armband=False, helmet=False, cap=None, age="adult", build="wide", marks="#5a2a6a", label="Cell (nosso)"),
    "cell_jr_c": dict(skin="#b8a0d8", hair="#5a2a6a", hair_style="mohawk", shirt="#e8783a", shirt2="#3a1a3a",
                    pants="#3a1a3a", shoes="#e8783a", armband=False, helmet=False, cap=None, age="kid", marks="#5a2a6a", label="Mini Cell (nosso)"),
    "androide_c": dict(skin="#e8c4a4", hair="#c8ccd4", hair_style="buzz", shirt="#4a6a3a", shirt2="#3a5a2e",
                    pants="#3a3a44", shoes="#5a3a2a", armband=False, helmet=False, cap=None, age="adult", build="wide", label="Androide gigante (nosso)"),
    # Marte
    "nina_astro": dict(skin="#d9a27c", hair="#3a2a20", hair_style="pony", shirt="#e8e8ec", shirt2="#e8783a",
                    pants="#d8d8e0", shoes="#8a8a94", armband=False, helmet=False, cap="astro", age="adult", label="Nina astronauta"),
}

LK = [0.0, 0.0]

# ---------- volume (25/12/2026): sombra e luz seguindo cada forma. Mesmo traço, mais acabamento.
_VR = _re.compile(r'<(path|ellipse|circle|rect) ([^<>]*?)/>')
_LUZ = [1]        # 1 = luz vem da esquerda da tela; -1 quando o personagem está espelhado


def _vol(svg):
    """em toda forma grande com contorno: sombra em lua crescente no lado oposto da luz + brilho do lado da luz"""
    def f(m):
        tag, at = m.group(1), m.group(2)
        fm = _re.search(r'fill="(#[0-9a-fA-F]{3,6})"', at)
        if not fm or f'stroke="{OL}" stroke-width="{SW}"' not in at or "transform" in at or "opacity" in at:
            return m.group(0)
        c = fm.group(1)
        if tag == "ellipse" and c in ("#fff", "#0c0a10"):      # olhos
            return m.group(0)
        geo = _re.sub(r'\s*(fill|stroke|stroke-width|stroke-linejoin|stroke-linecap)="[^"]*"', "", at)
        nums = [abs(float(v)) for v in _re.findall(r'(?:rx|ry|r|width|height)="(-?[\d.]+)"', at)]
        k = 0.5 if tag != "path" and nums and min(nums) < (30 if tag != "rect" else 40) else 1.0
        h = c[1:] if len(c) == 7 else "".join(q * 2 for q in c[1:])
        lum = sum(int(h[i:i + 2], 16) for i in (0, 2, 4)) / 765
        i_ = "v%08x" % _zl.crc32((tag + geo).encode())
        L = _LUZ[0]
        b = f'<{tag} {geo} fill="none" '
        return (f'<clipPath id="{i_}"><{tag} {geo}/></clipPath><{tag} {geo} fill="{c}"/><g clip-path="url(#{i_})">'
                f'<g transform="translate({-9*k*L:.1f},{-9*k:.1f})">{b}stroke="#1c0f4a" stroke-width="{26*k:.0f}" opacity="{0.17 if lum > .25 else 0.34}"/></g>'
                f'<g transform="translate({7*k*L:.1f},{8*k:.1f})">{b}stroke="#fff4dc" stroke-width="{9*k:.0f}" opacity="{0.34 if lum > .25 else 0.20}"/></g></g>'
                f'<{tag} {at.replace(fm.group(0), chr(102) + "ill=" + chr(34) + "none" + chr(34))}/>')
    return _VR.sub(f, svg)


def _silhueta(svg):
    """a mesma forma, toda em uma cor só (para projetar sombra)"""
    return _re.sub(r'(fill|stroke)="#[0-9a-fA-F]{3,6}"', r'\1="#2a1040"', svg)


def _membro(d, w):
    """sombra e luz ao longo de braço/perna"""
    L = _LUZ[0]
    a = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return (f'<path d="{d}" transform="translate({w*.27*L:.1f},{w*.12:.1f})" stroke="#1c0f4a" stroke-width="{w*.34:.1f}" opacity="0.20" {a}/>'
            f'<path d="{d}" transform="translate({-w*.27*L:.1f},{-w*.10:.1f})" stroke="#fff4dc" stroke-width="{w*.12:.1f}" opacity="0.30" {a}/>')


def _eyes(expr, cx, cy, sp, ghoul=None):
    out = []
    for s in (-1, 1):
        x = cx + s * sp
        g_on = ghoul == "both" or (ghoul == "one" and s == 1)
        if expr in ("happy",):
            out.append(f'<path d="M{x-20},{cy+4} Q{x},{cy-18} {x+20},{cy+4}" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>')
        elif expr == "closed" or expr == "pray":
            out.append(f'<path d="M{x-20},{cy} Q{x},{cy+14} {x+20},{cy}" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>')
        else:
            r = 30 if expr in ("surprised", "creepy") else 27
            pr = 13 if expr == "surprised" else (7 if expr == "creepy" else 17)
            out.append(f'<ellipse cx="{x}" cy="{cy}" rx="{r-4}" ry="{r}" fill="{"#0c0a10" if g_on else "#fff"}" stroke="{OL}" stroke-width="{SW}"/>')
            out.append(f'<circle cx="{x+LK[0]:.1f}" cy="{cy+3+LK[1]:.1f}" r="{pr}" fill="{"#e8202a" if g_on or expr == "evil" else "#4a7fbf"}"/>')
            if not g_on:
                out.append(f'<path d="M{x-pr*.72+LK[0]:.1f},{cy+3+pr*.42+LK[1]:.1f} A{pr*.84:.1f},{pr*.84:.1f} 0 0 0 {x+pr*.72+LK[0]:.1f},{cy+3+pr*.42+LK[1]:.1f}" fill="none" stroke="{"#ff8a6a" if expr == "evil" else "#9fd4ff"}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')
                out.append(f'<path d="M{x-r+7},{cy-6} A{r-7},{r-3} 0 0 1 {x+r-7},{cy-6} Q{x},{cy-r*.62:.1f} {x-r+7},{cy-6} Z" fill="#2a1a5a" opacity="0.20"/>')
            out.append(f'<circle cx="{x+LK[0]:.1f}" cy="{cy+3+LK[1]:.1f}" r="{pr*0.55:.1f}" fill="{"#5a0008" if g_on else OL}"/>')
            if g_on:
                out.append(f'<path d="M{x+r-6},{cy+4} q18,8 30,30 M{x+r-8},{cy-6} q22,0 36,12" fill="none" stroke="#c81a24" stroke-width="3"/>')
            out.append(f'<circle cx="{x-6+LK[0]*.7:.1f}" cy="{cy-5+LK[1]*.7:.1f}" r="6" fill="#fff"/>')
            out.append(f'<circle cx="{x+6+LK[0]*.7:.1f}" cy="{cy+9+LK[1]*.7:.1f}" r="2.6" fill="#fff"/>')
            if expr == "evil":
                out.append(f'<path d="M{x-r+3},{cy-2 + s*7} Q{x-r+2},{cy-r-6} {x},{cy-r-2} Q{x+r-2},{cy-r-6} {x+r-3},{cy-2 - s*7} Z" fill="#e8b89a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
            if expr == "cry":
                out.append(f'<path d="M{x-4},{cy+28} Q{x-14},{cy+70} {x-2},{cy+96} Q{x+10},{cy+70} {x+2},{cy+28} Z" fill="#8fd0f0" stroke="{OL}" stroke-width="3" opacity="0.9"/>')
            if expr == "sad":
                out.append(f'<path d="M{x-22},{cy-12} L{x+22},{cy-12} L{x+22},{cy-32} L{x-22},{cy-32} Z" fill="none"/>')
    return "".join(out)


def _brows(expr, cx, cy, sp):
    out = []
    for s in (-1, 1):
        x = cx + s * sp
        if expr in ("angry", "determined", "evil"):
            d = f"M{x - s*24},{cy-30} L{x + s*18},{cy-44}"
        elif expr in ("sad", "cry"):
            d = f"M{x - s*22},{cy-44} L{x + s*18},{cy-30}"
        elif expr == "surprised":
            d = f"M{x-18},{cy-52} Q{x},{cy-62} {x+18},{cy-52}"
        else:
            d = f"M{x-18},{cy-42} Q{x},{cy-50} {x+18},{cy-42}"
        out.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>')
    return "".join(out)


def _mouth(expr, cx, cy):
    if expr == "evil":
        return f'<path d="M{cx-30},{cy+2} Q{cx+6},{cy+16} {cx+34},{cy-14}" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
    if expr == "creepy":
        return (f'<path d="M{cx-40},{cy-4} Q{cx},{cy+40} {cx+40},{cy-4} Q{cx},{cy+14} {cx-40},{cy-4} Z" fill="#a8323a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M{cx-30},{cy+4} Q{cx},{cy+18} {cx+30},{cy+4}" fill="none" stroke="#fff" stroke-width="6"/>')
    if expr == "cry":
        return (f'<path d="M{cx-18},{cy+16} Q{cx},{cy-2} {cx+18},{cy+16} Z" fill="#a8323a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    if expr in ("happy", "smile"):
        return (f'<path d="M{cx-22},{cy} Q{cx},{cy+30} {cx+22},{cy} Z" fill="#a8323a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M{cx-12},{cy+14} Q{cx},{cy+8} {cx+12},{cy+14}" fill="#e66a6a"/>')
    if expr == "surprised":
        return f'<ellipse cx="{cx}" cy="{cy+8}" rx="10" ry="14" fill="#a8323a" stroke="{OL}" stroke-width="5"/>'
    if expr == "sad":
        return f'<path d="M{cx-14},{cy+12} Q{cx},{cy} {cx+14},{cy+12}" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
    if expr == "angry":
        return f'<path d="M{cx-18},{cy+10} Q{cx},{cy+2} {cx+18},{cy+10}" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
    if expr in ("determined", "neutral", "closed", "pray"):
        return f'<path d="M{cx-12},{cy+6} L{cx+12},{cy+6}" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
    return f'<path d="M{cx-14},{cy+4} Q{cx},{cy+14} {cx+14},{cy+4}" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'


def _hair_back(c, cx, cy, rx, ry):
    h = c["hair"]
    if c["hair_style"] == "afro":
        return f'<ellipse cx="{cx}" cy="{cy-20}" rx="{rx+46}" ry="{ry+40}" fill="{h}" stroke="{OL}" stroke-width="{SW}"/>'
    if c["hair_style"] == "long_curly":
        return (f'<path d="M{cx-rx-20},{cy-20} Q{cx-rx-50},{cy+150} {cx-rx+10},{cy+215} L{cx+rx-10},{cy+215} Q{cx+rx+50},{cy+150} {cx+rx+20},{cy-20} '
                f'Q{cx},{cy-ry-50} {cx-rx-20},{cy-20} Z" fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if c["hair_style"] == "long_back":
        return (f'<path d="M{cx-rx-10},{cy-10} Q{cx-rx-30},{cy+150} {cx-rx+10},{cy+215} L{cx+rx-10},{cy+215} Q{cx+rx+30},{cy+150} {cx+rx+10},{cy-10} '
                f'Q{cx},{cy-ry-40} {cx-rx-10},{cy-10} Z" fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if c["hair_style"] == "pony":
        return (f'<path d="M{cx+rx-30},{cy-ry+20} Q{cx+rx+70},{cy-40} {cx+rx+40},{cy+120} Q{cx+rx+10},{cy+40} {cx+rx-40},{cy-ry+50} Z" '
                f'fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<ellipse cx="{cx}" cy="{cy-8}" rx="{rx+5}" ry="{ry+4}" fill="{h}" stroke="{OL}" stroke-width="{SW}"/>')
    if c["hair_style"] == "bun":
        return (f'<circle cx="{cx}" cy="{cy-ry-18}" r="36" fill="{h}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<ellipse cx="{cx}" cy="{cy-8}" rx="{rx+6}" ry="{ry+4}" fill="{h}" stroke="{OL}" stroke-width="{SW}"/>')
    return ""


def _hair_front(c, cx, cy, rx, ry):
    h = c["hair"]
    st = c["hair_style"]
    top = cy - ry
    if st == "spiky":
        return (f'<path d="M{cx-rx+4},{cy-20} Q{cx-rx+10},{top-6} {cx-10},{top-4} '
                f'L{cx-4},{top-46} L{cx+14},{top-6} L{cx+34},{top-36} L{cx+40},{top+2} '
                f'Q{cx+rx-6},{top+10} {cx+rx-4},{cy-20} '
                f'Q{cx+40},{top+40} {cx+10},{top+30} Q{cx-30},{top+44} {cx-rx+4},{cy-20} Z" '
                f'fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if st == "side":
        return (f'<path d="M{cx-rx+2},{cy-14} Q{cx-rx},{top-4} {cx},{top-8} Q{cx+rx},{top-4} {cx+rx-2},{cy-14} '
                f'Q{cx+30},{top+20} {cx-20},{top+38} Q{cx-60},{top+40} {cx-rx+2},{cy-14} Z" '
                f'fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if st == "long":
        return (f'<path d="M{cx-rx-2},{cy+20} Q{cx-rx-8},{top-10} {cx},{top-8} Q{cx+rx+8},{top-10} {cx+rx+2},{cy+20} '
                f'Q{cx+rx-20},{top+30} {cx+20},{top+34} Q{cx-10},{top+48} {cx-40},{top+30} Q{cx-rx+10},{top+40} {cx-rx-2},{cy+20} Z" '
                f'fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if st == "bald":
        return (f'<path d="M{cx-rx+2},{cy+6} Q{cx-rx-4},{cy-30} {cx-rx+18},{cy-44}" fill="none" stroke="{h}" stroke-width="16" stroke-linecap="round"/>'
                f'<path d="M{cx+rx-2},{cy+6} Q{cx+rx+4},{cy-30} {cx+rx-18},{cy-44}" fill="none" stroke="{h}" stroke-width="16" stroke-linecap="round"/>'
                f'<ellipse cx="{cx-30}" cy="{top+26}" rx="26" ry="12" fill="#fff" opacity="0.35"/>')
    if st == "buzz":
        return (f'<path d="M{cx-rx+6},{cy-18} Q{cx-rx+2},{top-2} {cx},{top-2} Q{cx+rx-2},{top-2} {cx+rx-6},{cy-18} '
                f'Q{cx+40},{top+12} {cx},{top+12} Q{cx-40},{top+12} {cx-rx+6},{cy-18} Z" fill="{h}" opacity="0.85"/>')
    if st in ("curly", "afro"):
        out = ""
        n = 9
        for i in range(n):
            a_ = _m.pi * (0.92 + 1.16 * i / (n - 1))
            r_ = 30 if st == "curly" else 38
            x_ = cx + (rx + (2 if st == "curly" else 14)) * _m.cos(a_)
            y_ = cy + (ry + (2 if st == "curly" else 16)) * _m.sin(a_) + 10
            out += f'<circle cx="{x_:.1f}" cy="{y_:.1f}" r="{r_}" fill="{h}" stroke="{OL}" stroke-width="{SW}"/>'
        for i in range(n):
            a_ = _m.pi * (0.92 + 1.16 * i / (n - 1))
            x_ = cx + (rx - 6) * _m.cos(a_)
            y_ = cy + (ry - 6) * _m.sin(a_) + 12
            out += f'<circle cx="{x_:.1f}" cy="{y_:.1f}" r="26" fill="{h}"/>'
        return out
    if st == "fringe":
        return (f'<path d="M{cx-rx-2},{cy+10} Q{cx-rx-8},{top-10} {cx},{top-8} Q{cx+rx+8},{top-10} {cx+rx+2},{cy+10} '
                f'L{cx+rx-14},{top+44} L{cx-rx+14},{top+44} Z" fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if st == "mohawk":
        return (f'<path d="M{cx-26},{top+20} L{cx-30},{top-40} L{cx-10},{top-20} L{cx},{top-56} L{cx+12},{top-20} L{cx+30},{top-40} L{cx+26},{top+20} Z" '
                f'fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if st == "pony":
        st = "bun"
    if st == "bun":
        return (f'<path d="M{cx-rx+2},{cy-6} Q{cx-rx},{top-4} {cx},{top-6} Q{cx+rx},{top-4} {cx+rx-2},{cy-6} '
                f'Q{cx+60},{top+30} {cx},{top+28} Q{cx-60},{top+30} {cx-rx+2},{cy-6} Z" '
                f'fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if st == "messy":
        return (f'<path d="M{cx-rx+2},{cy-10} Q{cx-rx-10},{top} {cx-40},{top-4} L{cx-30},{top-22} L{cx-10},{top-6} '
                f'L{cx+6},{top-24} L{cx+20},{top-6} L{cx+44},{top-18} L{cx+50},{top+2} Q{cx+rx+8},{top+10} {cx+rx-2},{cy-10} '
                f'Q{cx+50},{top+26} {cx},{top+22} Q{cx-50},{top+26} {cx-rx+2},{cy-10} Z" '
                f'fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    # short
    return (f'<path d="M{cx-rx+4},{cy-16} Q{cx-rx},{top-2} {cx},{top-4} Q{cx+rx},{top-2} {cx+rx-4},{cy-16} '
            f'Q{cx+40},{top+22} {cx},{top+20} Q{cx-40},{top+22} {cx-rx+4},{cy-16} Z" '
            f'fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')


def _headwear(c, cx, cy, rx, ry):
    top = cy - ry
    if c.get("flowers"):
        out = ""
        for i, (fx, fy) in enumerate([(-80, 30), (-50, 4), (-16, -8), (20, -8), (54, 4), (82, 30)]):
            col = ["#f07a9a", "#f8f4ec", "#f2c94c"][i % 3]
            X, Y = cx + fx, top + fy
            for k in range(5):
                a = k * 72 * 3.14159 / 180
                out += f'<circle cx="{X + 11*__import__("math").cos(a):.1f}" cy="{Y + 11*__import__("math").sin(a):.1f}" r="9" fill="{col}" stroke="{OL}" stroke-width="3"/>'
            out += f'<circle cx="{X}" cy="{Y}" r="6" fill="#e8a83a"/>'
        return out
    if c.get("helmet"):
        return (f'<path d="M{cx-rx-14},{cy-18} Q{cx-rx},{top-30} {cx},{top-32} Q{cx+rx},{top-30} {cx+rx+14},{cy-18} Z" '
                f'fill="#5f6e3c" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<rect x="{cx-rx-22}" y="{cy-26}" width="{2*rx+44}" height="16" rx="8" fill="#55633a" stroke="{OL}" stroke-width="{SW}"/>'
                + (f'<circle cx="{cx}" cy="{top+10}" r="20" fill="#fff" stroke="{OL}" stroke-width="4"/>'
                f'<path d="M{cx-12},{top+10} H{cx+12} M{cx},{top-2} V{top+22}" stroke="#d23b3b" stroke-width="7"/>' if c.get("helmet_cross", True) else ""))
    if c.get("cap") == "nurse":
        return (f'<path d="M{cx-58},{top+18} L{cx-46},{top-26} L{cx+46},{top-26} L{cx+58},{top+18} Q{cx},{top+6} {cx-58},{top+18} Z" '
                f'fill="#fff" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M{cx-10},{top-4} H{cx+10} M{cx},{top-14} V{top+6}" stroke="#d23b3b" stroke-width="6"/>')
    if c.get("cap") == "field":
        col = c.get("cap_c", "#6a7440")
        return (f'<path d="M{cx-rx-4},{cy-6} Q{cx-rx-30},{cy+60} {cx-rx+6},{cy+80} L{cx-rx+26},{cy-6} Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M{cx+rx+4},{cy-6} Q{cx+rx+30},{cy+60} {cx+rx-6},{cy+80} L{cx+rx-26},{cy-6} Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>' if c.get("flaps") else "") + (
                f'<path d="M{cx-rx+4},{cy-14} Q{cx-rx+2},{top-20} {cx},{top-24} Q{cx+rx-2},{top-20} {cx+rx-4},{cy-14} Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M{cx-rx+10},{cy-14} Q{cx},{cy-30} {cx+rx-10},{cy-14} Q{cx+rx+20},{cy+2} {cx+rx-30},{cy+4} Q{cx},{cy-10} {cx-rx+30},{cy+4} Q{cx-rx-20},{cy+2} {cx-rx+10},{cy-14} Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<circle cx="{cx}" cy="{top+10}" r="11" fill="#e8c14a" stroke="{OL}" stroke-width="4"/>')
    if c.get("cap") == "straw":
        return (f'<ellipse cx="{cx}" cy="{cy-30}" rx="{rx+70}" ry="30" fill="#e2c27a" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M{cx-rx+10},{cy-34} Q{cx-rx+6},{top-36} {cx},{top-40} Q{cx+rx-6},{top-36} {cx+rx-10},{cy-34} Z" fill="#e8ca86" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<rect x="{cx-rx+10}" y="{cy-60}" width="{2*rx-20}" height="20" fill="#7a4a2a"/>')
    if c.get("cap") == "astro":
        return (f'<circle cx="{cx}" cy="{cy}" r="{rx+34}" fill="#bfe6f6" fill-opacity="0.10" stroke="#e8eef2" stroke-width="12"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{rx+34}" fill="none" stroke="{OL}" stroke-width="5"/>'
                f'<path d="M{cx-rx},{cy-ry+10} Q{cx-rx+20},{cy-ry-20} {cx-20},{cy-ry-24}" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity="0.8"/>')
    if c.get("cap") == "fedora":
        col = c.get("cap_c", "#5a4a3a")
        return (f'<ellipse cx="{cx}" cy="{cy-26}" rx="{rx+46}" ry="22" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M{cx-rx+12},{cy-30} Q{cx-rx+4},{top-30} {cx-30},{top-34} Q{cx},{top-14} {cx+30},{top-34} Q{cx+rx-4},{top-30} {cx+rx-12},{cy-30} Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<rect x="{cx-rx+12}" y="{cy-56}" width="{2*rx-24}" height="20" fill="#2a2228"/>')
    if c.get("cap") == "santa":
        return (f'<path d="M{cx-rx+2},{cy-14} Q{cx-rx+10},{top-40} {cx+10},{top-44} Q{cx+rx+30},{top-40} {cx+rx+60},{top+40} L{cx+rx-2},{cy-14} Z" fill="#d23b3b" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<rect x="{cx-rx-8}" y="{cy-40}" width="{2*rx+16}" height="38" rx="18" fill="#f8f4ec" stroke="{OL}" stroke-width="{SW}"/>'
                f'<circle cx="{cx+rx+60}" cy="{top+46}" r="24" fill="#f8f4ec" stroke="{OL}" stroke-width="{SW}"/>')
    if c.get("cap") == "beanie":
        return (f'<path d="M{cx-rx+2},{cy-10} Q{cx-rx},{top-30} {cx},{top-34} Q{cx+rx},{top-30} {cx+rx-2},{cy-10} Z" fill="#3a6aa8" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<rect x="{cx-rx-6}" y="{cy-34}" width="{2*rx+12}" height="34" rx="14" fill="#2c5490" stroke="{OL}" stroke-width="{SW}"/>'
                f'<circle cx="{cx}" cy="{top-40}" r="24" fill="#f3ead8" stroke="{OL}" stroke-width="{SW}"/>')
    if c.get("cap") == "chef":
        return (f'<rect x="{cx-70}" y="{top-40}" width="140" height="60" fill="#fff" stroke="{OL}" stroke-width="{SW}"/>'
                f'<circle cx="{cx-50}" cy="{top-70}" r="45" fill="#fff" stroke="{OL}" stroke-width="{SW}"/><circle cx="{cx+50}" cy="{top-70}" r="45" fill="#fff" stroke="{OL}" stroke-width="{SW}"/>'
                f'<circle cx="{cx}" cy="{top-95}" r="55" fill="#fff" stroke="{OL}" stroke-width="{SW}"/><rect x="{cx-66}" y="{top-50}" width="132" height="50" fill="#fff"/>')
    if c.get("cap") == "police":
        return (f'<path d="M{cx-rx+6},{top+22} Q{cx-rx+10},{top-34} {cx},{top-38} Q{cx+rx-10},{top-34} {cx+rx-6},{top+22} Z" '
                f'fill="#22385e" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M{cx-rx+2},{top+22} Q{cx},{top+46} {cx+rx-2},{top+22} Q{cx},{top+30} {cx-rx+2},{top+22} Z" fill="#2a2230"/>'
                f'<path d="M{cx},{top-24} l12,10 -4,16 h-16 l-4,-16 Z" fill="#e8c14a" stroke="{OL}" stroke-width="3"/>')
    if c.get("cap") == "officer":
        return (f'<path d="M{cx-rx+6},{top+22} Q{cx-rx+10},{top-34} {cx},{top-38} Q{cx+rx-10},{top-34} {cx+rx-6},{top+22} Z" '
                f'fill="#6f5e3e" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M{cx-rx+2},{top+22} Q{cx},{top+46} {cx+rx-2},{top+22} Q{cx},{top+30} {cx-rx+2},{top+22} Z" fill="#2a2230"/>'
                f'<circle cx="{cx}" cy="{top-4}" r="12" fill="#e8c14a" stroke="{OL}" stroke-width="4"/>')
    if c.get("cap") == "drill":
        return (f'<ellipse cx="{cx}" cy="{top+26}" rx="{rx+40}" ry="22" fill="#a8875a" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M{cx-62},{top+24} Q{cx-60},{top-40} {cx-20},{top-36} L{cx},{top-22} L{cx+20},{top-36} Q{cx+60},{top-40} {cx+62},{top+24} Z" '
                f'fill="#b8966a" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<rect x="{cx-62}" y="{top+8}" width="124" height="14" fill="#5a4630"/>')
    return ""


import math as _m

# ângulos em graus: a1 = braço (0 = para baixo, positivo = para fora), a2 = antebraço relativo ao braço
# legs: stand | walk | wide | run1 | run2 ; tilt: inclinação da cabeça ; front: mãos por cima da cabeça
POSES = {
    "stand":     dict(L=(12, -4), R=(12, -4)),
    "wave":      dict(L=(12, -4), R=(130, 35), tilt=-5),
    "both_up":   dict(L=(130, 35), R=(130, 35), legs="wide", tilt=0),
    "point":     dict(L=(12, -4), R=(92, 0)),
    "point_up":  dict(L=(40, -110), R=(135, 35)),
    "hips":      dict(L=(45, -115), R=(45, -115), legs="wide"),
    "think":     dict(L=(28, -118), R=(25, -160), tilt=8),
    "scared":    dict(L=(115, 55), R=(115, 55), legs="wide", tilt=-4),
    "shrug":     dict(L=(55, 95), R=(55, 95), tilt=7),
    "cross":     dict(L=(25, -120), R=(25, -120)),
    "fist_up":   dict(L=(45, -115), R=(135, 30), fist=True, tilt=-4),
    "open":      dict(L=(100, 12), R=(100, 12), legs="wide"),
    "head_hold": dict(L=(140, 70), R=(140, 70), front=True, tilt=0),
    "walk":      dict(L=(30, 20), R=(-8, 10), legs="walk"),
    "run1":      dict(L=(55, 75), R=(18, -40), legs="run1", tilt=-6),
    "run2":      dict(L=(18, -40), R=(55, 75), legs="run2", tilt=6),
    "reach":     dict(L=(12, -4), R=(70, 20), legs="walk"),
}


LEG_ROT = {"stand": (0, 0), "walk": (10, -14), "wide": (12, -12), "run1": (22, -18), "run2": (-18, 22)}


def _dirv(s, ang):
    a = _m.radians(ang)
    return s * _m.sin(a), _m.cos(a)


def _arm(c, s, sh, a1, a2, U, F, fist=False):
    ux, uy = _dirv(s, a1)
    ex, ey = sh[0] + U * ux, sh[1] + U * uy
    fx, fy = _dirv(s, a1 + a2)
    hx, hy = ex + F * fx, ey + F * fy
    d = f"M{sh[0]:.1f},{sh[1]:.1f} L{ex:.1f},{ey:.1f} L{hx:.1f},{hy:.1f}"
    out = (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="{34+2*SW}" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path d="{d}" fill="none" stroke="{c["shirt"]}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>' + _membro(d, 34)
           + f'<path d="M{hx-fx*20:.1f},{hy-fy*20:.1f} L{hx-fx*14:.1f},{hy-fy*14:.1f}" stroke="{c["shirt2"]}" stroke-width="33"/>')
    hand = f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{21 if fist else 17}" fill="{c["skin"]}" stroke="{OL}" stroke-width="{SW}"/>'
    return out, hand, (ex, ey), (hx, hy)


def _mouth_talk(expr, cx, cy, k):
    """boca aberta falando; k = abertura 0..1"""
    ry = 6 + 12 * k
    rx = 13 + 4 * k if expr not in ("happy", "smile") else 20
    return (f'<ellipse cx="{cx}" cy="{cy+8}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#a8323a" stroke="{OL}" stroke-width="5"/>'
            + (f'<ellipse cx="{cx}" cy="{cy+8+ry*0.45:.1f}" rx="{rx*0.55:.1f}" ry="{ry*0.35:.1f}" fill="#e66a6a"/>' if k > 0.4 else ""))


# ---------- expressões novas (25/12/2026): usar como qualquer outra em A(kind, "apaixonado", ...)
EXPR_NOVAS = ("apaixonado", "encantado", "rindo", "gargalhada", "piscadinha", "desconfiado", "entediado", "pensativo", "confuso", "tonto",
              "apavorado", "gritando", "furioso", "envergonhado", "orgulhoso", "nojo", "dormindo", "aliviado", "convencido", "suplicante")
_olhos0, _sobr0, _boca0, _bocaf0 = _eyes, _brows, _mouth, _mouth_talk


def _tr(d, w=7, c=OL):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def _olho(x, cy, r=27, pr=17, dx=0, dy=0, palp=0.0, baixo=0.0, pele="#e8b89a"):
    """um olho aberto; palp = quanto a pálpebra de cima fecha (0..1); baixo = idem de baixo"""
    k = "o%08x" % _zl.crc32(f"{x}{cy}{r}{pr}{dx}{dy}{palp}{baixo}{LK}".encode())
    ix, iy = x + dx + LK[0], cy + 3 + dy + LK[1]
    o = (f'<clipPath id="{k}"><ellipse cx="{x}" cy="{cy}" rx="{r-4}" ry="{r}"/></clipPath><ellipse cx="{x}" cy="{cy}" rx="{r-4}" ry="{r}" fill="#fff"/><g clip-path="url(#{k})">'
         f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="{pr}" fill="#4a7fbf"/><path d="M{ix-pr*.72:.1f},{iy+pr*.42:.1f} A{pr*.84:.1f},{pr*.84:.1f} 0 0 0 {ix+pr*.72:.1f},{iy+pr*.42:.1f}" fill="none" stroke="#9fd4ff" stroke-width="4" opacity="0.8"/>'
         f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="{pr*.55:.1f}" fill="{OL}"/><circle cx="{ix-6:.1f}" cy="{iy-8:.1f}" r="{max(2.5, pr*.35):.1f}" fill="#fff"/><circle cx="{ix+6:.1f}" cy="{iy+6:.1f}" r="2.6" fill="#fff"/>')
    if palp:
        y = cy - r + 2 * r * palp
        o += f'<rect x="{x-r}" y="{cy-r-4}" width="{2*r}" height="{y-(cy-r)+4:.1f}" fill="{pele}"/><path d="M{x-r},{y:.1f} H{x+r}" stroke="{OL}" stroke-width="6"/>'
    if baixo:
        y = cy + r - 2 * r * baixo
        o += f'<rect x="{x-r}" y="{y:.1f}" width="{2*r}" height="{2*r}" fill="{pele}"/><path d="M{x-r},{y:.1f} H{x+r}" stroke="{OL}" stroke-width="5"/>'
    return o + f'</g><ellipse cx="{x}" cy="{cy}" rx="{r-4}" ry="{r}" fill="none" stroke="{OL}" stroke-width="{SW}"/>'


def _coracao(x, y, r, c="#f0354f"):
    return (f'<path d="M{x},{y+r} C{x-r*1.9:.1f},{y-r*.1:.1f} {x-r:.1f},{y-r*1.35:.1f} {x},{y-r*.35:.1f} C{x+r:.1f},{y-r*1.35:.1f} {x+r*1.9:.1f},{y-r*.1:.1f} {x},{y+r} Z" fill="{c}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="{x-r*.5:.1f}" cy="{y-r*.42:.1f}" rx="{r*.2:.1f}" ry="{r*.14:.1f}" fill="#fff" opacity="0.8"/>')


def _estrela(x, y, r, c="#ffd23a"):
    p = " ".join(f"{x + (r if i % 2 == 0 else r*.48) * _m.sin(i*_m.pi/5):.1f},{y - (r if i % 2 == 0 else r*.48) * _m.cos(i*_m.pi/5):.1f}" for i in range(10))
    return f'<polygon points="{p}" fill="{c}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/><circle cx="{x-r*.25:.1f}" cy="{y-r*.2:.1f}" r="{r*.13:.1f}" fill="#fff"/>'


def _eyes(expr, cx, cy, sp, ghoul=None):
    if expr not in EXPR_NOVAS:
        return _olhos0(expr, cx, cy, sp, ghoul)
    o, pele = "", _PELE[0]
    for s in (-1, 1):
        x = cx + s * sp
        arco = _tr(f"M{x-20},{cy+4} Q{x},{cy-18} {x+20},{cy+4}")
        if expr == "apaixonado": o += _coracao(x, cy, 24)
        elif expr == "encantado": o += _estrela(x, cy, 31)
        elif expr in ("rindo", "gargalhada"):
            o += _tr(f"M{x-s*-16},{cy-14} L{x-s*14},{cy} L{x+s*16},{cy+12}") if expr == "gargalhada" else arco
            o += f'<path d="M{x+s*22},{cy+4} q{s*20},8 {s*14},26 q{s*-18},0 {s*-14},-26 Z" fill="#7fd0ff" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
        elif expr == "piscadinha": o += arco if s == 1 else _olho(x, cy)
        elif expr == "desconfiado": o += _olho(x, cy, pr=14, dx=9, palp=.36, baixo=.2, pele=pele)
        elif expr == "entediado": o += _olho(x, cy, pr=15, dy=5, palp=.5, pele=pele)
        elif expr == "pensativo": o += _olho(x, cy, pr=15, dx=7, dy=-11)
        elif expr == "confuso": o += _olho(x, cy, r=30 if s == 1 else 23, pr=12)
        elif expr == "tonto":
            o += f'<ellipse cx="{x}" cy="{cy}" rx="25" ry="29" fill="#fff"/><ellipse cx="{x}" cy="{cy}" rx="25" ry="29" fill="none" stroke="{OL}" stroke-width="{SW}"/>'
            o += _tr("M" + " L".join(f"{x + s*(1+a*.95)*_m.cos(a*.62):.1f},{cy + (1+a*.95)*_m.sin(a*.62):.1f}" for a in range(0, 20)), 4)
        elif expr in ("apavorado", "gritando"): o += _olho(x, cy, r=32, pr=8 if expr == "apavorado" else 10)
        elif expr == "furioso":
            o += _olho(x, cy, pr=11, dy=4) + (f'<clipPath id="fu{int(x)}{int(cy)}"><ellipse cx="{x}" cy="{cy}" rx="27" ry="31"/></clipPath><path d="M{x-s*34},{cy} L{x+s*32},{cy-26} V{cy-40} H{x-s*34} Z" fill="{pele}" clip-path="url(#fu{int(x)}{int(cy)})"/>')
            o += _tr(f"M{x-s*30},{cy-2} L{x+s*28},{cy-30}", 11)
        elif expr == "envergonhado": o += _olho(x, cy, pr=14, dx=-9, dy=8)
        elif expr in ("orgulhoso", "aliviado", "dormindo"): o += arco if expr == "orgulhoso" else _tr(f"M{x-20},{cy} Q{x},{cy+15} {x+20},{cy}")
        elif expr == "nojo": o += _olho(x, cy, pr=12, dx=-6, palp=.34, baixo=.3, pele=pele)
        elif expr == "convencido": o += _olho(x, cy, pr=15, palp=.42 if s == 1 else .3, pele=pele)
        elif expr == "suplicante": o += _olho(x, cy, r=32, pr=23, dy=2) + f'<circle cx="{x+8}" cy="{cy+13}" r="5" fill="#fff"/>'
    return o


def _brows(expr, cx, cy, sp):
    if expr not in EXPR_NOVAS:
        return _sobr0(expr, cx, cy, sp)
    base = {"apaixonado": "neutral", "encantado": "surprised", "rindo": "neutral", "gargalhada": "surprised", "piscadinha": "neutral", "entediado": None, "tonto": "sad", "apavorado": "sad", "gritando": "sad",
            "furioso": None, "envergonhado": "sad", "orgulhoso": "surprised", "nojo": "angry", "dormindo": "neutral", "aliviado": "sad", "suplicante": "sad"}.get(expr, "um")
    if expr == "furioso":
        return ""
    if base is None:
        return "".join(_tr(f"M{cx+s*sp-20},{cy-40} H{cx+s*sp+20}") for s in (-1, 1))
    if base == "um":     # uma sobrancelha erguida
        return _tr(f"M{cx-sp-20},{cy-36} L{cx-sp+20},{cy-32}") + _tr(f"M{cx+sp-18},{cy-50} Q{cx+sp},{cy-64} {cx+sp+20},{cy-48}")
    return _sobr0(base, cx, cy - (6 if expr in ("apavorado", "gritando", "suplicante") else 0), sp)


def _mouth(expr, cx, cy):
    if expr not in EXPR_NOVAS:
        return _boca0(expr, cx, cy)
    def aberta(w, h, y=0, dentes=True):
        k = f"b{w}{h}{y}{int(cx)}{int(cy)}"
        d = f"M{cx-w},{cy+y} Q{cx},{cy+y+6} {cx+w},{cy+y} Q{cx+w*.8:.0f},{cy+y+h} {cx},{cy+y+h} Q{cx-w*.8:.0f},{cy+y+h} {cx-w},{cy+y} Z"
        return (f'<clipPath id="{k}"><path d="{d}"/></clipPath><path d="{d}" fill="#7a1a2a"/><g clip-path="url(#{k})"><ellipse cx="{cx}" cy="{cy+y+h}" rx="{w*.62:.0f}" ry="{h*.42:.0f}" fill="#f0707a"/>'
                + (f'<rect x="{cx-w}" y="{cy+y-4}" width="{2*w}" height="{h*.32+5:.0f}" fill="#fff"/>' if dentes else "") + f'</g><path d="{d}" fill="none" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    suor = f'<path d="M{cx+84},{cy-96} q-15,24 0,32 q15,-8 0,-32 Z" fill="#7fd0ff" stroke="{OL}" stroke-width="4"/>'
    return {
        "apaixonado": lambda: aberta(24, 26), "encantado": lambda: aberta(26, 30), "rindo": lambda: aberta(32, 32, -4), "gargalhada": lambda: aberta(36, 40, -8),
        "piscadinha": lambda: aberta(24, 22), "desconfiado": lambda: _tr(f"M{cx-16},{cy+10} Q{cx},{cy+2} {cx+18},{cy+8}", 6), "entediado": lambda: _tr(f"M{cx-18},{cy+8} H{cx+18}", 6),
        "pensativo": lambda: _tr(f"M{cx+2},{cy+8} Q{cx+12},{cy+2} {cx+22},{cy+6}", 6), "confuso": lambda: _tr(f"M{cx-22},{cy+8} q8,-10 15,0 t15,0 t15,0", 6),
        "tonto": lambda: _tr(f"M{cx-24},{cy+8} q8,-10 16,0 t16,0 t16,0", 6), "apavorado": lambda: _tr(f"M{cx-30},{cy+10} l10,-9 l10,9 l10,-9 l10,9 l10,-9 l10,9", 6) + suor,
        "gritando": lambda: f'<ellipse cx="{cx}" cy="{cy+18}" rx="26" ry="28" fill="#7a1a2a" stroke="{OL}" stroke-width="5"/><ellipse cx="{cx}" cy="{cy+34}" rx="15" ry="9" fill="#f0707a"/>',
        "furioso": lambda: f'<rect x="{cx-28}" y="{cy-4}" width="56" height="26" rx="10" fill="#fff" stroke="{OL}" stroke-width="5"/>' + _tr(f"M{cx-26},{cy+9} H{cx+26} M{cx-10},{cy-2} V{cy+20} M{cx+10},{cy-2} V{cy+20}", 3)
                   + _tr(f"M{cx+58},{cy-116} q2,12 -10,12 M{cx+66},{cy-116} q-2,12 10,12 M{cx+58},{cy-88} q2,-12 -10,-12 M{cx+66},{cy-88} q-2,-12 10,-12", 6, "#e02a3a"),
        "envergonhado": lambda: _tr(f"M{cx-14},{cy+6} q7,7 14,0 t14,0", 6) + "".join(f'<ellipse cx="{cx+s*62}" cy="{cy-12}" rx="24" ry="13" fill="#f04858" opacity="0.5"/>' for s in (-1, 1)),
        "orgulhoso": lambda: _tr(f"M{cx-26},{cy} Q{cx},{cy+24} {cx+26},{cy}", 7), "nojo": lambda: _tr(f"M{cx-24},{cy+12} Q{cx-6},{cy-4} {cx+22},{cy+12}", 6) + f'<path d="M{cx-4},{cy+5} q-2,24 12,22 q10,-4 4,-20 Z" fill="#7ec850" stroke="{OL}" stroke-width="4"/>',
        "dormindo": lambda: f'<ellipse cx="{cx}" cy="{cy+10}" rx="9" ry="8" fill="#7a1a2a" stroke="{OL}" stroke-width="5"/>', "aliviado": lambda: _tr(f"M{cx-18},{cy+4} Q{cx},{cy+18} {cx+18},{cy+4}", 6) + suor,
        "convencido": lambda: _tr(f"M{cx-18},{cy+10} Q{cx+12},{cy+14} {cx+28},{cy-6}", 7), "suplicante": lambda: _tr(f"M{cx-12},{cy+12} Q{cx},{cy+2} {cx+12},{cy+12}", 6)}[expr]()


def _mouth_talk(expr, cx, cy, k):
    return _bocaf0("happy" if expr in ("rindo", "gargalhada", "apaixonado", "encantado", "piscadinha", "orgulhoso") else expr, cx, cy, k)


_PELE = ["#e8b89a"]


def character(kind, expr="neutral", x=0, y=0, scale=1.0, pose="stand", flip=False, bandage=False, medal=False, hold=None, ghoul=None, blink=False, talk=0.0):
    c = CHARS[kind]
    kid = c["age"] == "kid"
    cx, cy = 150, 150 if not kid else 175
    rx, ry = (104, 98) if not kid else (100, 94)
    body_top = cy + ry - 14
    body_h = 158 if not kid else 95
    bw = (112 if not kid else 108) * {"wide": 1.28, "slim": 0.88}.get(c.get("build"), 1.0)
    leg_top = body_top + body_h - 10
    leg_h = 132 if not kid else 70
    g = []
    _LUZ[0] = -1 if flip else 1
    _PELE[0] = c["skin"]
    if c["hair_style"] == "long":
        g.append(_hair_back(dict(c, hair_style="long_back"), cx, cy, rx, ry))
    if c["hair_style"] == "long_curly":
        g.append(_hair_back(c, cx, cy, rx, ry))
    # pernas
    if isinstance(pose, dict):
        P_ = pose
    else:
        P_ = POSES.get(pose, POSES["stand"]) if pose != "pray" else POSES["stand"]
    legs = P_.get("legs", "stand")
    LK[:] = P_.get("look", (0, 0)) if isinstance(pose, dict) else (0, 0)
    leg_rot = legs if isinstance(legs, tuple) else LEG_ROT.get(legs, (0, 0))
    kn = P_.get("knees", (0, 0)); ft = P_.get("foot", (0, 0))
    for (lx, sx), rot, k_, f_ in zip(((cx - 44, cx - 50), (cx + 6, cx + 2)), leg_rot, kn, ft):
        hx_, hy_ = lx + 19, leg_top + 14
        l1, l2 = (leg_h - 14) * 0.5, (leg_h - 14) * 0.5
        r1, r2 = _m.radians(rot), _m.radians(rot + k_)
        kx, ky = hx_ - l1 * _m.sin(r1), hy_ + l1 * _m.cos(r1)
        ex_, ey_ = kx - l2 * _m.sin(r2), ky + l2 * _m.cos(r2)
        wo, wi, col_ = (28, 16, c["skin"]) if c.get("dress") else (44, 32, c["pants"])
        d_ = f"M{hx_:.1f},{hy_:.1f} L{kx:.1f},{ky:.1f} L{ex_:.1f},{ey_-12*_m.cos(r2):.1f}"
        g.append(f'<path d="{d_}" fill="none" stroke="{OL}" stroke-width="{wo}" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="{d_}" fill="none" stroke="{col_}" stroke-width="{wi}" stroke-linecap="round" stroke-linejoin="round"/>' + _membro(d_, wi) +
                 f'<g transform="translate({ex_:.1f},{ey_:.1f}) rotate({rot + k_ + f_:.1f})"><rect x="{sx-lx-19}" y="-16" width="50" height="24" rx="12" fill="{c["shoes"]}" stroke="{OL}" stroke-width="{SW}"/>'
                 f'<path d="M{sx-lx-10},3.5 h32" stroke="#fff" stroke-width="4" opacity="0.55" stroke-linecap="round"/></g>')
    # braços
    arm_y = body_top + 14
    U, F = (76, 68) if not kid else (50, 46)
    front_hands = ""
    left_upper = None
    if pose == "pray":
        arms = (f'<path d="M{cx-bw/2+8},{arm_y} Q{cx-50},{arm_y+70} {cx-6},{arm_y+50}" fill="none" stroke="{OL}" stroke-width="{34+2*SW}" stroke-linecap="round"/>'
                f'<path d="M{cx-bw/2+8},{arm_y} Q{cx-50},{arm_y+70} {cx-6},{arm_y+50}" fill="none" stroke="{c["shirt"]}" stroke-width="34" stroke-linecap="round"/>'
                f'<path d="M{cx+bw/2-8},{arm_y} Q{cx+50},{arm_y+70} {cx+6},{arm_y+50}" fill="none" stroke="{OL}" stroke-width="{34+2*SW}" stroke-linecap="round"/>'
                f'<path d="M{cx+bw/2-8},{arm_y} Q{cx+50},{arm_y+70} {cx+6},{arm_y+50}" fill="none" stroke="{c["shirt"]}" stroke-width="34" stroke-linecap="round"/>'
                f'<ellipse cx="{cx}" cy="{arm_y+36}" rx="18" ry="26" fill="{c["skin"]}" stroke="{OL}" stroke-width="{SW}"/>')
    else:
        arms = ""
        for s_, key in ((-1, "L"), (1, "R")):
            a1, a2 = P_[key]
            sh = (cx + s_ * (bw / 2 - 10), arm_y)
            fist = P_.get("fist") and key == "R"
            path, hand, elb, hnd = _arm(c, s_, sh, a1, a2, U, F, fist)
            if a1 >= 110 and not P_.get("front"):
                front_hands += path + hand
            else:
                arms += path + hand
                if P_.get("front"):
                    front_hands += hand
            if s_ == -1:
                left_upper = (sh, elb, a1)
    # tronco
    if c.get("dress"):
        g.append(f'<path d="M{cx-bw/2+6},{body_top} L{cx+bw/2-6},{body_top} L{cx+bw/2+14},{leg_top+14} L{cx-bw/2-14},{leg_top+14} Z" '
                 f'fill="{c["dress"]}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
        g.append(f'<path d="M{cx-36},{body_top+30} H{cx+36} L{cx+44},{leg_top+6} H{cx-44} Z" fill="#fff" stroke="{OL}" stroke-width="4"/>')
    else:
        g.append(f'<rect x="{cx-bw/2}" y="{body_top}" width="{bw}" height="{body_h}" rx="34" fill="{c["shirt"]}" stroke="{OL}" stroke-width="{SW}"/>')
        g.append(f'<path d="M{cx},{body_top+6} V{body_top+body_h-8}" stroke="{c["shirt2"]}" stroke-width="5"/>')
        g.append(f'<rect x="{cx-bw/2+4}" y="{body_top+body_h-34}" width="{bw-8}" height="14" fill="{c["shirt2"]}"/>')
        g.append(f'<path d="M{cx-bw/2+12},{body_top+body_h-52} q14,8 26,2 M{cx+bw/2-12},{body_top+body_h-58} q-14,8 -24,3" fill="none" stroke="#1c0f4a" stroke-width="4" opacity="0.25" stroke-linecap="round"/>')
    g.append(f'<clipPath id="tr{int(bw)}{int(kid)}"><rect x="{cx-bw/2+3}" y="{body_top}" width="{bw-6}" height="{body_h}" rx="32"/></clipPath>'
             f'<ellipse cx="{cx+6*_LUZ[0]}" cy="{body_top+8}" rx="{bw*.52:.0f}" ry="34" fill="#1c0f4a" opacity="0.26" clip-path="url(#tr{int(bw)}{int(kid)})"/>')
    g.append(arms)
    if c.get("armband") and pose != "pray" and left_upper:
        (sx0, sy0), (ex0, ey0), a1l = left_upper
        mx, my = (sx0 + ex0) / 2, (sy0 + ey0) / 2
        g.append(f'<g transform="rotate({a1l:.0f} {mx:.1f} {my:.1f})"><rect x="{mx-21:.1f}" y="{my-13:.1f}" width="42" height="26" rx="5" fill="#fff" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M{mx-9:.1f},{my:.1f} H{mx+9:.1f} M{mx:.1f},{my-9:.1f} V{my+9:.1f}" stroke="#d23b3b" stroke-width="6"/></g>')
    head_start = len(g)
    # pescoço/cabeça
    g.append(_hair_back(c, cx, cy, rx, ry))
    for s in (-1, 1):
        g.append(f'<ellipse cx="{cx + s*rx}" cy="{cy+8}" rx="16" ry="22" fill="{c["skin"]}" stroke="{OL}" stroke-width="{SW}"/>')
    _V = _zl.crc32(kind.encode())
    _sp = (33, 37, 41)[_V % 3]
    _nose = (_V // 3) % 3
    _jaw = (1.0, 1.1, 0.95)[(_V // 9) % 3]
    if kid:
        g.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c["skin"]}" stroke="{OL}" stroke-width="{SW}"/>')
    else:
        _jy = cy + ry * _jaw
        g.append(f'<path d="M{cx-rx},{cy} A{rx},{ry*1.02} 0 0 1 {cx+rx},{cy} C{cx+rx},{cy+ry*0.62} {cx+rx*0.55},{_jy} {cx},{_jy} '
                 f'C{cx-rx*0.55},{_jy} {cx-rx},{cy+ry*0.62} {cx-rx},{cy} Z" fill="{c["skin"]}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if c.get("stubble"):
        g.append(f'<path d="M{cx-70},{cy+30} Q{cx},{cy+120} {cx+70},{cy+30} Q{cx},{cy+80} {cx-70},{cy+30} Z" fill="#8a7a6e" opacity="0.35"/>')
    if c.get("beard"):
        bc = c.get("beard_c", c["hair"])
        g.append(f'<path d="M{cx-rx+6},{cy+4} Q{cx-rx+10},{cy+ry+30} {cx},{cy+ry+38} Q{cx+rx-10},{cy+ry+30} {cx+rx-6},{cy+4} '
                 f'Q{cx+rx-30},{cy+50} {cx+30},{cy+40} Q{cx},{cy+58} {cx-30},{cy+40} Q{cx-rx+30},{cy+50} {cx-rx+6},{cy+4} Z" '
                 f'fill="{bc}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if c.get("freckles"):
        for s_ in (-1, 1):
            for dx_, dy_ in ((-10, 0), (6, -6), (10, 10), (-4, 12)):
                g.append(f'<circle cx="{cx + s_*58 + dx_}" cy="{cy+26+dy_}" r="3.2" fill="#b0704a" opacity="0.7"/>')
    if c.get("earrings"):
        for s_ in (-1, 1):
            g.append(f'<circle cx="{cx + s_*(rx+2)}" cy="{cy+34}" r="9" fill="#f2c94c" stroke="{OL}" stroke-width="3"/>')
    if c["age"] == "old":
        g.append(f'<path d="M{cx-50},{cy-58} H{cx-20} M{cx+20},{cy-58} H{cx+50}" stroke="{OL}" stroke-width="3" opacity="0.5"/>')
    # bochechas
    for s in (-1, 1):
        g.append(f'<ellipse cx="{cx + s*62}" cy="{cy+34}" rx="19" ry="11" fill="#f0686e" opacity="0.38"/><ellipse cx="{cx + s*62 - 6}" cy="{cy+30}" rx="5" ry="3" fill="#fff" opacity="0.45"/>')
    if not c.get("helmet"):
        _hf = _hair_front(c, cx, cy, rx, ry)
        g.append(f'<clipPath id="rosto{int(kid)}"><ellipse cx="{cx}" cy="{cy}" rx="{rx-3}" ry="{ry-3}"/></clipPath>'
                 f'<g clip-path="url(#rosto{int(kid)})"><g transform="translate({5*_LUZ[0]},13)" opacity="0.18">{_silhueta(_hf)}</g></g>')
        g.append(_hf)
    eye_y = cy + 6
    g.append(_brows(expr, cx, eye_y, _sp))
    if c.get("bags"):
        for sx in (-1, 1):
            g.append(f'<path d="M{cx+sx*38-22},{eye_y+30} Q{cx+sx*38},{eye_y+42} {cx+sx*38+22},{eye_y+30}" fill="none" stroke="#7a5a6a" stroke-width="6" stroke-linecap="round"/>')
    g.append(_eyes("closed" if blink and expr not in ("happy", "rindo", "gargalhada", "orgulhoso", "aliviado", "dormindo", "apaixonado", "encantado", "tonto") else expr, cx, eye_y, _sp, ghoul))
    if not kid:
        _ny = eye_y + 26
        if _nose == 0:
            g.append(f'<path d="M{cx+2},{_ny} q10,16 -6,20" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round" opacity="0.8"/>')
        elif _nose == 1:
            g.append(f'<ellipse cx="{cx}" cy="{_ny+12}" rx="10" ry="7" fill="#000" opacity="0.13"/><path d="M{cx-9},{_ny+16} q9,6 18,0" fill="none" stroke="{OL}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>')
        else:
            g.append(f'<path d="M{cx-3},{_ny-6} L{cx+6},{_ny+16} L{cx-5},{_ny+18}" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity="0.8"/>')
    g.append(_mouth_talk(expr, cx, cy + 48, talk) if talk > 0.05 else _mouth(expr, cx, cy + 48))
    if c.get("mustache"):
        mc = c.get("beard_c", c["hair"])
        g.append(f'<path d="M{cx-36},{cy+46} Q{cx-20},{cy+28} {cx},{cy+40} Q{cx+20},{cy+28} {cx+36},{cy+46} Q{cx+16},{cy+50} {cx},{cy+44} Q{cx-16},{cy+50} {cx-36},{cy+46} Z" '
                 f'fill="{mc}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    if c["age"] == "old" and expr not in ("happy", "closed", "pray"):
        for s in (-1, 1):
            g.append(f'<path d="M{cx + s*38 - 22},{eye_y+30} Q{cx + s*38},{eye_y+40} {cx + s*38 + 22},{eye_y+30}" fill="none" stroke="{OL}" stroke-width="3" opacity="0.5"/>')
    if c.get("glasses"):
        for sx in (-1, 1):
            g.append(f'<circle cx="{cx+sx*38}" cy="{eye_y}" r="34" fill="none" stroke="{OL}" stroke-width="5"/>')
        g.append(f'<path d="M{cx-4},{eye_y} H{cx+4}" stroke="{OL}" stroke-width="5"/>')
    if c.get("blindfold"):
        g.append(f'<path d="M{cx-rx-6},{eye_y-34} Q{cx},{eye_y-46} {cx+rx+6},{eye_y-34} L{cx+rx+4},{eye_y+30} Q{cx},{eye_y+20} {cx-rx-4},{eye_y+30} Z" fill="{c["blindfold"]}" stroke="{OL}" stroke-width="5"/>')
    if c.get("marks"):
        mk = c["marks"]
        for sx in (-1, 1):
            g.append(f'<path d="M{cx+sx*30},{eye_y+34} q{sx*14},10 {sx*34},4" fill="none" stroke="{mk}" stroke-width="7" stroke-linecap="round"/>'
                     f'<path d="M{cx+sx*24},{eye_y-46} q{sx*20},-8 {sx*40},2" fill="none" stroke="{mk}" stroke-width="7" stroke-linecap="round"/>')
    if c.get("stitch"):
        g.append(f'<path d="M{cx-rx+20},{cy-50} H{cx+rx-20}" stroke="{OL}" stroke-width="5"/>')
        for k in range(7):
            X = cx - rx + 30 + k * (2*rx - 60) / 6
            g.append(f'<path d="M{X},{cy-60} V{cy-40}" stroke="{OL}" stroke-width="4"/>')
    if bandage:
        g.append(f'<path d="M{cx-rx+4},{cy-40} Q{cx},{cy-62} {cx+rx-4},{cy-40} L{cx+rx-2},{cy-14} Q{cx},{cy-36} {cx-rx+2},{cy-14} Z" fill="#fafafa" stroke="{OL}" stroke-width="4"/>'
                 f'<circle cx="{cx+40}" cy="{cy-34}" r="7" fill="#d9534f" opacity="0.8"/>')
    g.append(_headwear(c, cx, cy, rx, ry))
    if not kid:
        _kh = 0.8
        _hd = "".join(g[head_start:])
        del g[head_start:]
        g.append(f'<g transform="translate({cx},{cy+ry*0.97}) scale({_kh}) translate({-cx},{-(cy+ry*0.97)})">{_hd}</g>')
    if c.get("scarf"):
        _sc = c["scarf"] if isinstance(c["scarf"], str) else "#e0b040"
        g.append(f'<rect x="{cx-bw/2-6}" y="{body_top-8}" width="{bw+12}" height="34" rx="16" fill="{_sc}" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{cx+10}" y="{body_top+14}" width="30" height="70" rx="10" fill="{_sc}" stroke="{OL}" stroke-width="5"/>')
    if c.get("tie") and pose != "pray":
        g.append(f'<path d="M{cx-26},{body_top+2} L{cx},{body_top+30} L{cx+26},{body_top+2} Z" fill="#fff"/>'
                 f'<path d="M{cx-8},{body_top+14} L{cx+8},{body_top+14} L{cx+12},{body_top+80} L{cx},{body_top+94} L{cx-12},{body_top+80} Z" fill="#b8323a" stroke="{OL}" stroke-width="3"/>')
    if c.get("emblema"):
        # emblema NOSSO no peito (31/12): sol de 8 raios na cor dada
        _ec = c["emblema"]; _ey = body_top + 70
        g.append("".join(f'<path d="M{cx},{_ey} L{cx+58*_m.cos(k*_m.pi/4-.12):.0f},{_ey+58*_m.sin(k*_m.pi/4-.12):.0f} L{cx+58*_m.cos(k*_m.pi/4+.12):.0f},{_ey+58*_m.sin(k*_m.pi/4+.12):.0f} Z" fill="{_ec}" stroke="{OL}" stroke-width="4"/>' for k in range(8))
                 + f'<circle cx="{cx}" cy="{_ey}" r="30" fill="{_ec}" stroke="{OL}" stroke-width="5"/><circle cx="{cx-8}" cy="{_ey-8}" r="9" fill="#fff" opacity=".6"/>')
    if (c.get("medal") or medal) and pose != "pray":
        g.append(f'<path d="M{cx+18},{body_top+20} L{cx+30},{body_top+52} L{cx+42},{body_top+20} Z" fill="#3b6fc4" stroke="{OL}" stroke-width="3"/>'
                 f'<circle cx="{cx+30}" cy="{body_top+62}" r="15" fill="#f2c94c" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M{cx+30},{body_top+52} l3,7 7,1 -5,5 1,7 -6,-3 -6,3 1,-7 -5,-5 7,-1 Z" fill="#fff6c8"/>')
    tilt = P_.get("tilt", 0) if pose != "pray" else 0
    if tilt:
        head = "".join(g[head_start:])
        del g[head_start:]
        g.append(f'<g transform="rotate({tilt} {cx} {cy+ry})">{head}</g>')
    if front_hands:
        g.append(front_hands)
    if hold:
        g.append(hold)
    tr = f"translate({x},{y}) scale({scale})"
    if flip:
        tr = f"translate({x + 300*scale},{y}) scale({-scale},{scale})"
    _up = 0 if kid else -80
    return f'<g transform="{tr}"><g transform="translate(0,{_up})">' + _vol("".join(g)) + "</g></g>"


PAPER_DEFS = """
<filter id="paper" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="4" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.35  0 0 0 0 0.28  0 0 0 0 0.2  0 0 0 0.10 0"/>
</filter>
<radialGradient id="vig" cx="50%" cy="50%" r="75%">
  <stop offset="55%" stop-color="#000" stop-opacity="0"/>
  <stop offset="100%" stop-color="#2a1a10" stop-opacity="0.45"/>
</radialGradient>
"""


def overlays(w, h):
    return (f'<rect width="{w}" height="{h}" filter="url(#paper)"/>'
            f'<rect width="{w}" height="{h}" fill="url(#vig)"/>')


# ======================================================================
# Extensões (24/12): cabelos, acessórios e poses novas para variar o elenco
# ======================================================================
POSES.update({
    "salute":     dict(L=(12, -4), R=(128, -128), tilt=-3),
    "arms_wide":  dict(L=(96, 4), R=(96, 4), legs="wide", tilt=0),
    "victory":    dict(L=(158, 8), R=(158, 8), legs="wide", fist=True, tilt=-6),
    "point_down": dict(L=(12, -4), R=(48, -24), tilt=8),
    "shy":        dict(L=(18, 40), R=(18, 40), tilt=10),
    "flex":       dict(L=(92, -110), R=(92, -110), legs="wide", fist=True),
    "lean":       dict(L=(40, -120), R=(30, 10), legs="walk", tilt=-8),
    "tired":      dict(L=(6, 0), R=(6, 0), tilt=14),
    "count":      dict(L=(30, -100), R=(70, -90), tilt=4),
})

_hair_back_v1 = _hair_back
_hair_front_v1 = _hair_front
_headwear_v1 = _headwear


def _hair_back(c, cx, cy, rx, ry):
    h, st = c["hair"], c["hair_style"]
    if st == "braids":
        out = ""
        for s in (-1, 1):
            x0 = cx + s * (rx - 6)
            for k in range(5):
                out += f'<ellipse cx="{x0 + s*4}" cy="{cy + 30 + k*34}" rx="20" ry="22" fill="{h}" stroke="{OL}" stroke-width="{SW}"/>'
            out += f'<circle cx="{x0 + s*4}" cy="{cy + 30 + 5*34 - 6}" r="9" fill="{c.get("acc", "#e5566b")}" stroke="{OL}" stroke-width="3"/>'
        return out + f'<ellipse cx="{cx}" cy="{cy-8}" rx="{rx+6}" ry="{ry+4}" fill="{h}" stroke="{OL}" stroke-width="{SW}"/>'
    if st == "pigtails":
        out = ""
        for s in (-1, 1):
            out += f'<circle cx="{cx + s*(rx+30)}" cy="{cy-ry+40}" r="44" fill="{h}" stroke="{OL}" stroke-width="{SW}"/>'
            out += f'<circle cx="{cx + s*(rx+4)}" cy="{cy-ry+52}" r="10" fill="{c.get("acc", "#e5566b")}" stroke="{OL}" stroke-width="3"/>'
        return out
    if st == "waves":
        return (f'<path d="M{cx-rx-14},{cy-10} Q{cx-rx-40},{cy+60} {cx-rx-10},{cy+100} Q{cx-rx-30},{cy+130} {cx-rx+10},{cy+150} '
                f'L{cx+rx-10},{cy+150} Q{cx+rx+30},{cy+130} {cx+rx+10},{cy+100} Q{cx+rx+40},{cy+60} {cx+rx+14},{cy-10} '
                f'Q{cx},{cy-ry-44} {cx-rx-14},{cy-10} Z" fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if st == "topknot":
        return f'<circle cx="{cx+6}" cy="{cy-ry-22}" r="30" fill="{h}" stroke="{OL}" stroke-width="{SW}"/>'
    return _hair_back_v1(c, cx, cy, rx, ry)


def _hair_front(c, cx, cy, rx, ry):
    h, st = c["hair"], c["hair_style"]
    top = cy - ry
    if st in ("braids", "pigtails"):
        return (f'<path d="M{cx-rx+2},{cy-10} Q{cx-rx},{top-4} {cx},{top-6} Q{cx+rx},{top-4} {cx+rx-2},{cy-10} '
                f'Q{cx+50},{top+34} {cx+4},{top+16} L{cx-4},{top+40} Q{cx-50},{top+34} {cx-rx+2},{cy-10} Z" '
                f'fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if st == "waves":
        return (f'<path d="M{cx-rx-4},{cy+16} Q{cx-rx-10},{top-12} {cx},{top-10} Q{cx+rx+10},{top-12} {cx+rx+4},{cy+16} '
                f'Q{cx+rx-14},{top+40} {cx+30},{top+30} Q{cx+10},{top+52} {cx-24},{top+36} Q{cx-60},{top+56} {cx-rx-4},{cy+16} Z" '
                f'fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if st == "undercut":
        return (f'<path d="M{cx-rx+11},{cy-20} Q{cx-rx+14},{cy-48} {cx-rx+34},{top+30}" fill="none" stroke="{h}" stroke-width="13" opacity="0.6"/>'
                f'<path d="M{cx-rx+16},{top+20} Q{cx-60},{top-46} {cx+20},{top-40} Q{cx+rx+20},{top-30} {cx+rx-6},{cy-24} '
                f'Q{cx+60},{top+10} {cx+10},{top+14} Q{cx-40},{top+24} {cx-rx+16},{top+20} Z" fill="{h}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if st == "topknot":
        return _hair_front_v1(dict(c, hair_style="short"), cx, cy, rx, ry)
    return _hair_front_v1(c, cx, cy, rx, ry)


def _headwear(c, cx, cy, rx, ry):
    top = cy - ry
    out = ""
    cap = c.get("cap")
    col = c.get("cap_c", "#3a6aa8")
    if cap == "bone":
        out += (f'<path d="M{cx-rx+4},{cy-22} Q{cx-rx},{top-26} {cx},{top-30} Q{cx+rx},{top-26} {cx+rx-4},{cy-22} Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M{cx-rx+6},{cy-24} Q{cx-rx-70},{cy-20} {cx-rx-74},{cy-4} Q{cx-rx-20},{cy-6} {cx-rx+30},{cy-12} Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<circle cx="{cx}" cy="{top-26}" r="9" fill="{col}" stroke="{OL}" stroke-width="4"/>'
                f'<path d="M{cx-20},{top+2} Q{cx},{top-14} {cx+20},{top+2}" fill="none" stroke="#fff" stroke-width="6" opacity="0.6"/>')
    elif cap == "turbante":
        # turbante NOSSO (28/12, Quirrell): faixas enroladas na cor cap_c, com uma pedrinha na frente
        out += (f'<path d="M{cx-rx-10},{cy-14} Q{cx-rx-16},{top-50} {cx},{top-64} Q{cx+rx+16},{top-50} {cx+rx+10},{cy-14} Q{cx},{cy-34} {cx-rx-10},{cy-14} Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M{cx-rx},{cy-30} Q{cx},{top-10} {cx+rx},{cy-40} M{cx-rx+10},{top+10} Q{cx},{top-40} {cx+rx-6},{top+16}" fill="none" stroke="{OL}" stroke-width="5" opacity="0.5"/>'
                f'<circle cx="{cx}" cy="{top-8}" r="14" fill="#5ad07a" stroke="{OL}" stroke-width="4"/>')
    elif cap == "bruxo":
        # chapéu pontudo NOSSO (28/12): aba larga torta, faixa dourada
        out += (f'<ellipse cx="{cx}" cy="{cy-28}" rx="{rx+60}" ry="24" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M{cx-rx+6},{cy-34} Q{cx-20},{top-120} {cx+60},{top-190} Q{cx+30},{top-90} {cx+rx-6},{cy-34} Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M{cx-rx+10},{cy-44} Q{cx},{cy-60} {cx+rx-10},{cy-44}" fill="none" stroke="#f2c94c" stroke-width="12"/>')
    elif cap == "coroa":
        # coroa NOSSA (31/12): faixa larga com 5 pontas baixas e pedrinhas, cor cap_c
        pts = " ".join(f"L{cx-rx+8+k*(2*rx-16)/10:.0f},{top-(46 if k%2 else 0)-12}" for k in range(11))
        out += (f'<path d="M{cx-rx+8},{top+30} {pts} L{cx+rx-8},{top+30} Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                + "".join(f'<circle cx="{cx-rx+8+k*(2*rx-16)/10:.0f}" cy="{top-50}" r="9" fill="#e5383b" stroke="{OL}" stroke-width="3"/>' for k in (1, 5, 9))
                + f'<path d="M{cx-rx+14},{top+12} H{cx+rx-14}" stroke="#fff" stroke-width="6" opacity="0.5"/>')
    elif cap == "tiara":
        out += (f'<path d="M{cx-rx+20},{top+30} Q{cx},{top-10} {cx+rx-20},{top+30}" fill="none" stroke="{OL}" stroke-width="18" stroke-linecap="round"/>'
                f'<path d="M{cx-rx+20},{top+30} Q{cx},{top-10} {cx+rx-20},{top+30}" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round"/>'
                f'<path d="M{cx-22},{top+8} L{cx},{top-40} L{cx+22},{top+8} Z" fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/><circle cx="{cx}" cy="{top-6}" r="9" fill="#6ad0ff" stroke="{OL}" stroke-width="3"/>')
    elif cap == "headband":
        out += f'<path d="M{cx-rx+2},{top+44} Q{cx},{top+14} {cx+rx-2},{top+44}" fill="none" stroke="{OL}" stroke-width="30" stroke-linecap="round"/>' \
               f'<path d="M{cx-rx+2},{top+44} Q{cx},{top+14} {cx+rx-2},{top+44}" fill="none" stroke="{col}" stroke-width="20" stroke-linecap="round"/>'
    else:
        out += _headwear_v1(c, cx, cy, rx, ry)
    if c.get("mask"):
        # máscara de rosto inteiro (original: espiral + 1 furo de olho); mask_half = rachada, só metade esquerda
        mc, m2 = c["mask"], c.get("mask2", "#5a3a7a")
        ey = cy + 6
        if c.get("mask_half"):
            out += (f'<path d="M{cx+6},{cy-ry+8} L{cx-10},{cy-30} L{cx+12},{cy} L{cx-8},{cy+30} L{cx+8},{cy+ry-10} '
                    f'Q{cx-rx+4},{cy+ry-6} {cx-rx+2},{cy} Q{cx-rx+4},{cy-ry+8} {cx+6},{cy-ry+8} Z" fill="{mc}" stroke="{OL}" stroke-width="{SW}"/>')
            out += f'<path d="M{cx-26},{ey-50} q-40,20 -40,56" fill="none" stroke="{m2}" stroke-width="9"/>'
        else:
            out += f'<ellipse cx="{cx}" cy="{cy+4}" rx="{rx-2}" ry="{ry-4}" fill="{mc}" stroke="{OL}" stroke-width="{SW}"/>'
            for k, r in enumerate((26, 48, 70)):
                out += f'<path d="M{cx+38+r},{ey} A{r},{r} 0 1 0 {cx+38},{ey+r}" fill="none" stroke="{m2}" stroke-width="9" opacity="{0.9-k*0.15}"/>'
            out += f'<circle cx="{cx+38}" cy="{ey}" r="15" fill="#140c14" stroke="{OL}" stroke-width="4"/><circle cx="{cx+38}" cy="{ey}" r="6" fill="#e5383b"/>'
    if c.get("hero_mask"):
        # máscara de herói ORIGINAL nossa (25/12): cor lisa + 2 faixas diagonais + olhos brancos angulosos
        hm, h2 = c["hero_mask"], c.get("hero_mask2", "#f29a3a")
        ey = cy + 6
        out += f'<ellipse cx="{cx}" cy="{cy+2}" rx="{rx}" ry="{ry-2}" fill="{hm}" stroke="{OL}" stroke-width="{SW}"/>'
        out += (f'<path d="M{cx-rx+16},{cy-ry*0.45} L{cx+rx-30},{cy+ry*0.55}" stroke="{h2}" stroke-width="16" stroke-linecap="round" opacity="0.9"/>'
                f'<path d="M{cx-rx+40},{cy-ry*0.75} L{cx+rx-10},{cy+ry*0.2}" stroke="{h2}" stroke-width="10" stroke-linecap="round" opacity="0.7"/>')
        for sx in (-1, 1):
            out += (f'<path d="M{cx+sx*12},{ey-6} L{cx+sx*70},{ey-30} L{cx+sx*62},{ey+20} Z" fill="#f8f4ec" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    if c.get("nubs"):
        # chifrinhos/orelhas redondas NOSSAS do ogro (31/12): 2 tocos curtos inclinados, cor da pele
        for sx in (-1, 1):
            out += (f'<path d="M{cx+sx*(rx-30)},{top+40} Q{cx+sx*(rx+30)},{top-4} {cx+sx*(rx+22)},{top-30} Q{cx+sx*(rx+4)},{top-20} {cx+sx*(rx-50)},{top+20} Z" '
                    f'fill="{c["skin"]}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if c.get("cat_ears"):
        ce = c["cat_ears"]
        for sx in (-1, 1):
            out += (f'<path d="M{cx+sx*(rx-40)},{top+26} L{cx+sx*(rx+6)},{top-62} L{cx+sx*(rx-2)},{top+44} Z" fill="{ce}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                    f'<path d="M{cx+sx*(rx-30)},{top+22} L{cx+sx*(rx-2)},{top-34} L{cx+sx*(rx-8)},{top+32} Z" fill="#f2a0b8"/>')
    if c.get("sunglasses"):
        ey = cy + 6
        for sx in (-1, 1):
            out += f'<rect x="{cx+sx*38-34}" y="{ey-22}" width="68" height="42" rx="16" fill="#1a1a24" stroke="{OL}" stroke-width="5"/>' \
                   f'<path d="M{cx+sx*38-20},{ey-12} l18,0" stroke="#fff" stroke-width="5" opacity="0.5"/>'
        out += f'<path d="M{cx-6},{ey-6} H{cx+6}" stroke="{OL}" stroke-width="6"/>'
    if c.get("headphones"):
        hc = c["headphones"]
        out += (f'<path d="M{cx-rx-8},{cy} Q{cx-rx-10},{top-40} {cx},{top-44} Q{cx+rx+10},{top-40} {cx+rx+8},{cy}" fill="none" stroke="{OL}" stroke-width="26"/>'
                f'<path d="M{cx-rx-8},{cy} Q{cx-rx-10},{top-40} {cx},{top-44} Q{cx+rx+10},{top-40} {cx+rx+8},{cy}" fill="none" stroke="{hc}" stroke-width="16"/>')
        for sx in (-1, 1):
            out += f'<rect x="{cx+sx*(rx+6)-24}" y="{cy-26}" width="48" height="70" rx="20" fill="{hc}" stroke="{OL}" stroke-width="{SW}"/>'
    return out


# elenco novo (24/12) — adultos, idosos e crianças variados; visual original
CHARS.update({
    "leo": dict(skin="#8a5a3c", hair="#141014", hair_style="undercut", shirt="#e8783a", shirt2="#c8602a", pants="#2a3a5a", shoes="#f0f0f0",
                armband=False, helmet=False, cap=None, age="adult", label="Léo (undercut)"),
    "carla": dict(skin="#f2d0b4", hair="#a8402a", hair_style="waves", shirt="#3a9a8a", shirt2="#2e7e70", pants="#2a2a3a", shoes="#5a3a2a",
                  armband=False, helmet=False, cap=None, age="adult", earrings=True, freckles=True, label="Carla (ruiva ondulada)"),
    "beto": dict(skin="#c8906a", hair="#2a1e18", hair_style="short", shirt="#f2c94c", shirt2="#d8ae34", pants="#3a4a2a", shoes="#2a1e18",
                 armband=False, helmet=False, cap="bone", cap_c="#d23b3b", age="adult", build="wide", mustache=True, label="Beto (boné vermelho)"),
    "fe": dict(skin="#6a4030", hair="#141014", hair_style="braids", shirt="#9a4ad8", shirt2="#7e38b8", pants="#2a2a3a", shoes="#f0f0f0",
               armband=False, helmet=False, cap=None, age="adult", acc="#f2c94c", earrings=True, label="Fê (tranças)"),
    "gui": dict(skin="#f0d0b0", hair="#e8c84a", hair_style="messy", shirt="#2a2a34", shirt2="#5aff9a", pants="#3a3a44", shoes="#e5383b",
                armband=False, helmet=False, cap=None, age="adult", build="slim", headphones="#5aff9a", label="Gui (fone verde)"),
    "vovo_lu": dict(skin="#e8c4a4", hair="#c8c4cc", hair_style="bun", shirt="#c85a8a", shirt2="#a84a74", pants=None, dress="#c85a8a", shoes="#5a3a2a",
                    armband=False, helmet=False, cap=None, age="old", glasses=True, label="Vovó Lu"),
    "seu_tonho": dict(skin="#8a5a3c", hair="#e8e4dc", hair_style="bald", shirt="#e8e4d8", shirt2="#c8c4b8", pants="#5a4a3a", shoes="#2a1e18",
                      armband=False, helmet=False, cap="straw", age="old", mustache=True, label="Seu Tonho (chapéu de palha)"),
    "dani": dict(skin="#d9a27c", hair="#2a1a14", hair_style="topknot", shirt="#e5566b", shirt2="#c8445a", pants="#2a3a5a", shoes="#f0f0f0",
                 armband=False, helmet=False, cap=None, age="adult", build="slim", label="Dani (coque alto)"),
    "pri": dict(skin="#f2d8c4", hair="#2a2a30", hair_style="fringe", shirt="#f0a8c8", shirt2="#d890b0", pants=None, dress="#f0a8c8", shoes="#2a2a30",
                armband=False, helmet=False, cap=None, age="adult", glasses=True, label="Pri (franja e óculos)"),
    "caio": dict(skin="#a8704a", hair="#141014", hair_style="afro", shirt="#3a6ab8", shirt2="#2e5aa0", pants="#e8e4d8", shoes="#2a1e18",
                 armband=False, helmet=False, cap="headband", cap_c="#f2c94c", age="adult", build="wide", label="Caio (black e faixa)"),
    "joana": dict(skin="#efc6a2", hair="#5a3a2a", hair_style="pony", shirt="#5ad07a", shirt2="#46b064", pants="#2a3a5a", shoes="#e8e4dc",
                  armband=False, helmet=False, cap="bone", cap_c="#2a2a3a", age="adult", label="Joana (boné e rabo)"),
    # ImaginaSó, histórias inventadas (01/01/2027): narrador fixo e a avó dele
    "nico": dict(skin="#d9a27c", hair="#8a3a22", hair_style="curly", shirt="#3f8f6a", shirt2="#2f7354", pants="#5a4632", shoes="#f4ecd8",
                 armband=False, helmet=False, cap=None, age="adult", build="slim", glasses=True, freckles=True, scarf="#f2c33a", label="Nico (cacheado, óculos, lenço amarelo)"),
    "vo_nena": dict(skin="#d9a27c", hair="#e6e2ea", hair_style="bun", shirt="#8a5ac0", shirt2="#6e44a0", pants="#4a3a5a", shoes="#c8503e",
                    armband=False, helmet=False, cap=None, age="old", glasses=True, earrings=True, label="Vó Nena (coque branco, blusa roxa)"),
    "ravi": dict(skin="#c8906a", hair="#141014", hair_style="side", shirt="#e8e4dc", shirt2="#b8323a", pants="#1e2a3a", shoes="#141418",
                 armband=False, helmet=False, cap=None, age="adult", beard=True, tie=True, label="Ravi (barba e gravata)"),
    "malu": dict(skin="#f2d0b4", hair="#e8a83a", hair_style="pigtails", shirt="#6ad0ff", shirt2="#4ab0e0", pants="#e5566b", shoes="#f0f0f0",
                 armband=False, helmet=False, cap=None, age="kid", acc="#5ad07a", freckles=True, label="Malu (criança, maria-chiquinha)"),
    "tiago_kid": dict(skin="#8a5a3c", hair="#141014", hair_style="buzz", shirt="#f2c94c", shirt2="#d8ae34", pants="#2a3a5a", shoes="#e5383b",
                      armband=False, helmet=False, cap="bone", cap_c="#3a6ab8", age="kid", label="Tiago (criança, boné)"),
    "rock_star": dict(skin="#efd2b8", hair="#8a2a8a", hair_style="mohawk", shirt="#1e1e24", shirt2="#e5383b", pants="#2a2a30", shoes="#141418",
                      armband=False, helmet=False, cap=None, age="adult", build="slim", sunglasses=True, earrings=True, label="Roqueiro (moicano roxo)"),
    "surfista": dict(skin="#c8906a", hair="#f2d06a", hair_style="waves", shirt="#2ec8c8", shirt2="#f29a3a", pants="#3a6ab8", shoes="#f2c94c",
                     armband=False, helmet=False, cap=None, age="adult", sunglasses=True, stubble=True, label="Surfista (óculos escuros)"),
    "prof_zeca": dict(skin="#e8bc96", hair="#8a8a8e", hair_style="messy", shirt="#8a6a4a", shirt2="#6e5438", pants="#4a4a52", shoes="#2a1e18",
                      armband=False, helmet=False, cap=None, age="old", glasses=True, beard=True, beard_c="#b8b8bc", label="Professor Zeca"),
    "nanda": dict(skin="#6a4030", hair="#2a1a14", hair_style="afro", shirt="#f29a3a", shirt2="#d8822a", pants=None, dress="#f29a3a", shoes="#2a1e18",
                  armband=False, helmet=False, cap="headband", cap_c="#e5566b", age="adult", earrings=True, label="Nanda (black e faixa rosa)"),
})

# 24/12 tarde — Jurado Nº 2, Terra com anel, Kaiju Nº 8 (visuais ORIGINAIS nossos, nunca o design oficial)
CHARS.update({
    "justin_c": dict(skin="#efc6a2", hair="#c89a5a", hair_style="side", shirt="#4a7a5a", shirt2="#3a6a4a", pants="#3a3a44", shoes="#2a1e18",
                     armband=False, helmet=False, cap=None, age="adult", build="slim", stubble=True, label="Justin (nosso, suéter verde)"),
    "allison_c": dict(skin="#f2d0b4", hair="#8a4a2a", hair_style="long", shirt="#b89ad8", shirt2="#9a7ac0", pants=None, dress="#b89ad8", shoes="#5a3a2a",
                      armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Allison (nossa, vestido lilás)"),
    "james_c": dict(skin="#d9a27c", hair="#1e1410", hair_style="buzz", shirt="#7a2a2a", shirt2="#5a1e1e", pants="#2a2a30", shoes="#141418",
                    armband=False, helmet=False, cap=None, age="adult", build="wide", beard=True, label="James (nosso, jaqueta vinho)"),
    "promotora_c": dict(skin="#efd2b8", hair="#8a2a3a", hair_style="bob", shirt="#1e2a4a", shirt2="#f2c94c", pants="#1e2a4a", shoes="#141418",
                        armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Promotora (nossa, cabelo vinho)"),
    "jurado_tira_c": dict(skin="#e8b896", hair="#a8a4a0", hair_style="short", shirt="#8a7a5a", shirt2="#6e6046", pants="#4a4a52", shoes="#2a1e18",
                          armband=False, helmet=False, cap=None, age="old", mustache=True, build="wide", label="Jurado ex-policial (nosso)"),
    "bela_astro": dict(skin="#c8906a", hair="#c8502a", hair_style="long_curly", shirt="#f4f4f0", shirt2="#5ad07a", pants="#2a3a5a", shoes="#e8e4dc",
                       armband=False, helmet=False, cap=None, age="adult", glasses=True, label="Bela (astrônoma, jaleco)"),
    "kafka_c": dict(skin="#efc6a2", hair="#a85a2a", hair_style="messy", shirt="#d8c89a", shirt2="#f29a3a", pants="#b8a87a", shoes="#3a3a40",
                    armband=False, helmet=False, cap=None, age="adult", build="wide", stubble=True, label="Kafka (nosso, macacão bege)"),
    "kafka_farda_c": dict(skin="#efc6a2", hair="#a85a2a", hair_style="messy", shirt="#2a3a4a", shirt2="#f29a3a", pants="#2a3a4a", shoes="#141418",
                          armband=False, helmet=False, cap=None, age="adult", build="wide", stubble=True, label="Kafka recruta (nosso)"),
    "kafka_kaiju_c": dict(skin="#2a6a6a", hair="#14302e", hair_style="spiky", shirt="#1e4a4a", shirt2="#f29a3a", pants="#1e4a4a", shoes="#14302e",
                          armband=False, helmet=False, cap=None, age="adult", build="wide", marks="#f29a3a", label="Kaiju Nº 8 (nosso, verde e laranja)"),
    "kafka_kid_c": dict(skin="#efc6a2", hair="#a85a2a", hair_style="messy", shirt="#6ad0ff", shirt2="#4ab0e0", pants="#3a5a8a", shoes="#e5383b",
                        armband=False, helmet=False, cap=None, age="kid", label="Kafka criança (nosso)"),
    "mina_c": dict(skin="#f2d8c4", hair="#e8e4f0", hair_style="pony", shirt="#f4f4f0", shirt2="#e5383b", pants="#2a2a3a", shoes="#141418",
                   armband=False, helmet=False, cap=None, age="adult", build="slim", label="Mina (nossa, capitã de cabelo prateado)"),
    "mina_kid_c": dict(skin="#f2d8c4", hair="#e8e4f0", hair_style="pigtails", shirt="#e5566b", shirt2="#c8445a", pants="#2a3a5a", shoes="#f0f0f0",
                       armband=False, helmet=False, cap=None, age="kid", label="Mina criança (nossa)"),
    "hoshina_c": dict(skin="#efd2b8", hair="#3a8a5a", hair_style="fringe", shirt="#2a3a5a", shirt2="#f2c94c", pants="#2a3a5a", shoes="#141418",
                      armband=False, helmet=False, cap=None, age="adult", build="slim", label="Hoshina (nosso, franja verde)"),
    "reno_c": dict(skin="#e8bc96", hair="#3a6ab8", hair_style="buzz", shirt="#2a3a4a", shirt2="#6ad0ff", pants="#2a3a4a", shoes="#141418",
                   armband=False, helmet=False, cap=None, age="adult", build="slim", label="Reno (nosso, cabelo azul)"),
    "chefe_forca_c": dict(skin="#e0aa86", hair="#c8c4cc", hair_style="bald", shirt="#1e1e24", shirt2="#b8323a", pants="#1e1e24", shoes="#141418",
                          armband=False, helmet=False, cap=None, age="old", build="wide", beard=True, beard_c="#c8c4cc", label="Chefe da Força (nosso)"),
})

# 25/12 manhã — O Grinch (papel), neve no Brasil, Naruto/Obito (visuais ORIGINAIS nossos, nunca o design oficial)
CHARS.update({
    "rabugento_c": dict(skin="#e8c0a0", hair="#5a5a62", hair_style="messy", shirt="#8a3a6a", shirt2="#6a2a4a", pants="#3a3a44", shoes="#2a1e18",
                        armband=False, helmet=False, cap=None, age="adult", build="slim", beard=True, beard_c="#5a5a62", bags=True, label="Rabugento (nosso, suéter ameixa)"),
    "rabugento_noel_c": dict(skin="#e8c0a0", hair="#5a5a62", hair_style="messy", shirt="#c8323a", shirt2="#a8262e", pants="#c8323a", shoes="#1e1e24",
                             armband=False, helmet=False, cap="santa", age="adult", build="slim", beard=True, beard_c="#5a5a62", bags=True, label="Rabugento de Noel (nosso)"),
    "cindy_c": dict(skin="#f2d0b4", hair="#c8702a", hair_style="pigtails", shirt="#6ad0ff", shirt2="#4ab0e0", pants="#e5566b", shoes="#f8f4ec",
                    armband=False, helmet=False, cap=None, age="kid", freckles=True, label="Cindy (nossa, casaco azul)"),
    "donna_c": dict(skin="#efc6a2", hair="#3a2a1e", hair_style="bun", shirt="#5a9a8a", shirt2="#4a8a7a", pants="#4a8a7a", shoes="#f0f0f0",
                    armband=False, helmet=False, cap=None, age="adult", bags=True, label="Donna (nossa, uniforme verde-água)"),
    "kaua_c": dict(skin="#b87a52", hair="#1e1410", hair_style="curly", shirt="#f2c94c", shirt2="#e8b83a", pants="#3a8ab8", shoes="#e5383b",
                   armband=False, helmet=False, cap=None, age="adult", build="slim", label="Kauã (carioca de bermuda)"),
    "kaua_frio_c": dict(skin="#b87a52", hair="#1e1410", hair_style="curly", shirt="#3a5a8a", shirt2="#e5383b", pants="#3a8ab8", shoes="#e5383b",
                        armband=False, helmet=False, cap="beanie", scarf=True, age="adult", build="slim", label="Kauã de casaco"),
    "obito_kid_c": dict(skin="#efc6a2", hair="#2a1e1a", hair_style="spiky", shirt="#4a6a3a", shirt2="#3a5a2a", pants="#2a2a34", shoes="#141418",
                        armband=False, helmet=False, cap="headband", cap_c="#8a8e98", age="kid", label="Obito garoto (nosso, verde-oliva)"),
    "kakashi_kid_c": dict(skin="#f2d8c4", hair="#9ab0d0", hair_style="spiky", shirt="#6a2a3a", shirt2="#5a1e2e", pants="#2a2a34", shoes="#141418",
                          armband=False, helmet=False, cap="headband", cap_c="#8a8e98", age="kid", label="Kakashi garoto (nosso, vinho)"),
    "kakashi_c": dict(skin="#f2d8c4", hair="#9ab0d0", hair_style="spiky", shirt="#3a5a4a", shirt2="#2a4a3a", pants="#2a2a34", shoes="#141418",
                      armband=False, helmet=False, cap="headband", cap_c="#8a8e98", age="adult", build="slim", label="Kakashi (nosso, colete verde-escuro)"),
    "tobi_c": dict(skin="#efc6a2", hair="#1a1418", hair_style="spiky", shirt="#2a2234", shirt2="#7a4a9a", pants="#2a2234", shoes="#141418",
                   armband=False, helmet=False, cap=None, mask="#d8d4cc", mask2="#7a4a9a", age="adult", build="wide", label="Tobi mascarado (nosso, máscara cinza)"),
    "obito_racha_c": dict(skin="#efc6a2", hair="#1a1418", hair_style="spiky", shirt="#2a2234", shirt2="#7a4a9a", pants="#2a2234", shoes="#141418",
                          armband=False, helmet=False, cap=None, mask="#d8d4cc", mask2="#7a4a9a", mask_half=True, stubble=True, age="adult", build="wide", label="Obito de máscara rachada (nosso)"),
    "obito_c": dict(skin="#efc6a2", hair="#1a1418", hair_style="spiky", shirt="#2a2234", shirt2="#7a4a9a", pants="#2a2234", shoes="#141418",
                    armband=False, helmet=False, cap=None, stubble=True, age="adult", build="wide", label="Obito sem máscara (nosso)"),
    "naruto_c": dict(skin="#f2c6a0", hair="#e8783a", hair_style="spiky", shirt="#2a4a8a", shirt2="#f2c94c", pants="#2a3a5a", shoes="#141418",
                     armband=False, helmet=False, cap="headband", cap_c="#8a8e98", age="adult", build="slim", label="Naruto (nosso, cabelo laranja-ferrugem, jaqueta azul)"),
    "madara_c": dict(skin="#e0c4a8", hair="#d8d4cc", hair_style="long", shirt="#3a4a3a", shirt2="#2a3a2a", pants="#2a3a2a", shoes="#141418",
                     armband=False, helmet=False, cap=None, age="old", build="slim", label="Madara velho (nosso, manto verde-escuro)"),
    "madara_jovem_c": dict(skin="#e0c4a8", hair="#2a1e2a", hair_style="long", shirt="#5a2a2a", shirt2="#3a1e1e", pants="#2a1e1e", shoes="#141418",
                           armband=False, helmet=False, cap=None, age="adult", build="wide", label="Madara (nosso, manto vinho)"),
    "minato_c": dict(skin="#f2d8c4", hair="#5a8ac8", hair_style="spiky", shirt="#e8e4dc", shirt2="#3a6a8a", pants="#2a2a34", shoes="#141418",
                     armband=False, helmet=False, cap=None, age="adult", label="Minato (nosso, cabelo azul)"),
    "kushina_c": dict(skin="#f2d0b4", hair="#6a3a8a", hair_style="long", shirt="#e8a8b8", shirt2="#d494a4", pants=None, dress="#e8a8b8", shoes="#5a3a2a",
                      armband=False, helmet=False, cap=None, age="adult", label="Kushina (nossa, cabelo roxo)"),
})

# 25/12 tarde — Homem-Aranha: Sem Volta Para Casa, Randy Gardner (11 dias sem dormir), Hunter x Hunter (Gon)
# Visuais ORIGINAIS nossos: herói de máscara verde-água com faixas laranja (nunca o uniforme oficial), feiticeiro esmeralda e dourado etc.
CHARS.update({
    "peter_c": dict(skin="#f0c6a2", hair="#5a3a22", hair_style="messy", shirt="#f29a3a", shirt2="#d8802a", pants="#3a4a6a", shoes="#e8e4dc",
                    armband=False, helmet=False, cap=None, age="adult", build="slim", label="Peter (nosso, moletom laranja)"),
    "aranha_c": dict(skin="#f0c6a2", hair="#5a3a22", hair_style="short", shirt="#1fa39a", shirt2="#f29a3a", pants="#1a5a5a", shoes="#f29a3a",
                     armband=False, helmet=False, cap=None, hero_mask="#1fa39a", hero_mask2="#f29a3a", age="adult", build="slim", label="Herói aranha (nosso, verde-água e laranja)"),
    "aranha2_c": dict(skin="#f0c6a2", hair="#3a2a1e", hair_style="short", shirt="#6a3a9a", shirt2="#f8f4ec", pants="#4a2a7a", shoes="#f8f4ec",
                      armband=False, helmet=False, cap=None, hero_mask="#6a3a9a", hero_mask2="#f8f4ec", age="adult", label="Aranha de outro universo (nosso, roxo e branco)"),
    "aranha3_c": dict(skin="#f0c6a2", hair="#3a2a1e", hair_style="short", shirt="#2a2a34", shirt2="#f2c94c", pants="#1e1e26", shoes="#f2c94c",
                      armband=False, helmet=False, cap=None, hero_mask="#2a2a34", hero_mask2="#f2c94c", age="adult", build="wide", label="Aranha de outro universo (nosso, preto e dourado)"),
    "mj_c": dict(skin="#b87a52", hair="#2a1a14", hair_style="long_curly", shirt="#5ad07a", shirt2="#3ab05a", pants="#2a2a34", shoes="#e5383b",
                 armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, label="MJ (nossa, jaqueta verde)"),
    "ned_c": dict(skin="#d9a27c", hair="#1e1410", hair_style="buzz", shirt="#e5566b", shirt2="#c8445a", pants="#3a3a44", shoes="#f0f0f0",
                  armband=False, helmet=False, cap=None, age="adult", build="wide", glasses=True, label="Ned (nosso, camisa coral)"),
    "tia_may_c": dict(skin="#efc6a2", hair="#3a2a22", hair_style="bob", shirt="#b89ad8", shirt2="#9a7ac0", pants="#4a3a5a", shoes="#5a3a2a",
                      armband=False, helmet=False, cap=None, age="adult", glasses=True, earrings=True, label="Tia May (nossa, cardigã lilás)"),
    "estranho_c": dict(skin="#e8bc96", hair="#4a4a52", hair_style="side", shirt="#1e6a4a", shirt2="#f2c94c", pants="#1e3a2a", shoes="#2a1e18",
                       armband=False, helmet=False, cap=None, age="adult", beard=True, beard_c="#8a8a92", label="Feiticeiro (nosso, manto esmeralda e dourado)"),
    "polvo_c": dict(skin="#e0aa86", hair="#2a1e1a", hair_style="side", shirt="#6a4a2a", shirt2="#4a3a2a", pants="#3a2e24", shoes="#1e1e24",
                    armband=False, helmet=False, cap=None, age="adult", build="wide", sunglasses=True, label="Cientista dos braços (nosso, sobretudo marrom)"),
    "duende_c": dict(skin="#e8bc96", hair="#c8c4cc", hair_style="messy", shirt="#5a2a7a", shirt2="#e5383b", pants="#3a1e4a", shoes="#141418",
                     armband=False, helmet=False, cap=None, age="old", marks="#e5383b", label="Duende (nosso, roxo e vermelho)"),
    "eletro_c": dict(skin="#6ad0ff", hair="#f2c94c", hair_style="spiky", shirt="#1e2a4a", shirt2="#f2c94c", pants="#1e2a4a", shoes="#141418",
                     armband=False, helmet=False, cap=None, age="adult", build="slim", marks="#f2c94c", label="Elétrico (nosso, azul e amarelo)"),
    "areia_c": dict(skin="#d8b87a", hair="#b8985a", hair_style="buzz", shirt="#5a8a4a", shirt2="#d8b87a", pants="#4a4a3a", shoes="#2a1e18",
                    armband=False, helmet=False, cap=None, age="adult", build="wide", marks="#b8985a", label="Homem de areia (nosso, camisa verde e areia)"),
    "lagarto_c": dict(skin="#7aa84a", hair="#4a6a2a", hair_style="bald", shirt="#f4f4f0", shirt2="#5a8a3a", pants="#3a4a3a", shoes="#141418",
                      armband=False, helmet=False, cap=None, age="adult", build="wide", marks="#4a6a2a", label="Lagarto (nosso, jaleco rasgado)"),
    "randy_c": dict(skin="#f0c6a2", hair="#a8782a", hair_style="side", shirt="#e8e4dc", shirt2="#3a6aa8", pants="#4a4a5a", shoes="#2a1e18",
                    armband=False, helmet=False, cap=None, age="adult", build="slim", label="Randy (nosso, 17 anos, camisa clara anos 60)"),
    "randy_zumbi_c": dict(skin="#e0c4a8", hair="#a8782a", hair_style="messy", shirt="#c8c0b0", shirt2="#3a6aa8", pants="#4a4a5a", shoes="#2a1e18",
                          armband=False, helmet=False, cap=None, age="adult", build="slim", bags=True, stubble=True, label="Randy sem dormir (olheiras)"),
    "dement_c": dict(skin="#efc6a2", hair="#3a2a22", hair_style="short", shirt="#f4f4f0", shirt2="#3a3a44", pants="#3a3a44", shoes="#1e1e24",
                     armband=False, helmet=False, cap=None, age="adult", glasses=True, tie=True, label="Pesquisador de Stanford (nosso, jaleco)"),
    "colega1_c": dict(skin="#d9a27c", hair="#1e1410", hair_style="short", shirt="#e5383b", shirt2="#c82a2e", pants="#2a3a5a", shoes="#f0f0f0",
                      armband=False, helmet=False, cap=None, age="adult", build="slim", label="Colega de escola (nosso, anos 60)"),
    "colega2_c": dict(skin="#f2d0b4", hair="#c8702a", hair_style="buzz", shirt="#5ad07a", shirt2="#3ab05a", pants="#3a3a44", shoes="#2a1e18",
                      armband=False, helmet=False, cap=None, age="adult", freckles=True, label="Colega de escola 2 (nosso)"),
    "gon_c": dict(skin="#e8b896", hair="#1e2a1a", hair_style="spiky", shirt="#3a7ab8", shirt2="#2a5a8a", pants="#e8e4dc", shoes="#e5383b",
                  armband=False, helmet=False, cap=None, age="kid", label="Gon (nosso, camiseta azul, shorts claros)"),
    "gon_adulto_c": dict(skin="#e8b896", hair="#1e2a1a", hair_style="spiky", stubble=True, shirt="#3a7ab8", shirt2="#2a5a8a", pants="#e8e4dc", shoes="#e5383b",
                         armband=False, helmet=False, cap=None, age="adult", build="wide", marks="#f2c94c", label="Gon adulto (nosso, cabelo comprido)"),
    "killua_c": dict(skin="#f2d8c4", hair="#a8c8e8", hair_style="messy", shirt="#5a3a7a", shirt2="#f8f4ec", pants="#2a2a3a", shoes="#5a3a7a",
                     armband=False, helmet=False, cap=None, age="kid", label="Killua (nosso, cabelo azul-gelo, roxo)"),
    "kite_c": dict(skin="#efc6a2", hair="#d8d4cc", hair_style="long", shirt="#2a5a4a", shirt2="#f2c94c", pants="#2a3a34", shoes="#2a1e18",
                   armband=False, helmet=False, cap="fedora", cap_c="#2a5a4a", age="adult", build="slim", label="Kite (nosso, chapéu e casaco verde-escuro)"),
    "kite_formiga_c": dict(skin="#f2d0b4", hair="#e5383b", hair_style="long", shirt="#e8e4dc", shirt2="#f2c94c", pants="#4a4a52", shoes="#2a1e18",
                           armband=False, helmet=False, cap=None, age="kid", cat_ears="#e5383b", label="Kite renascida (nossa)"),
    "pitou_c": dict(skin="#e8e4f0", hair="#7ab0a0", hair_style="messy", shirt="#3a3a5a", shirt2="#7ab0a0", pants="#2a2a3a", shoes="#141418",
                    armband=False, helmet=False, cap=None, age="adult", build="slim", cat_ears="#7ab0a0", marks="#7ab0a0", label="Pitou (nossa, felina verde-azulada)"),
    "alluka_c": dict(skin="#f2d8c4", hair="#2a1e2a", hair_style="long", shirt="#e8a8b8", shirt2="#d494a4", pants=None, dress="#e8a8b8", shoes="#5a3a2a",
                     armband=False, helmet=False, cap=None, age="kid", label="Alluka (nossa, vestido rosa)"),
    "komugi_c": dict(skin="#efc6a2", hair="#5a8ac8", hair_style="bob", shirt="#e8e4dc", shirt2="#c8c0b0", pants=None, dress="#e8e4dc", shoes="#5a3a2a",
                     armband=False, helmet=False, cap=None, age="kid", bandage=False, label="Menina cega do jogo (nossa)"),
    "rei_formiga_c": dict(skin="#6a8a5a", hair="#2a3a2a", hair_style="bald", shirt="#2a3a2a", shirt2="#9ad07a", pants="#2a3a2a", shoes="#141418",
                          armband=False, helmet=False, cap=None, age="adult", build="wide", marks="#9ad07a", label="Rei formiga (nosso, verde)"),
})

# 26/12 manhã — Pecadores (versão nossa), Amazônia, Mob Psycho 100 (versão nossa). Visuais ORIGINAIS.
CHARS.update({
    "smoke_c": dict(skin="#7a4a2e", hair="#1e1410", hair_style="buzz", shirt="#2a5a8a", shirt2="#1e3a5a", pants="#3a3a44", shoes="#2a1e18",
                    armband=False, helmet=False, cap="fedora", cap_c="#2a2a30", age="adult", build="wide", stubble=True, label="Smoke (nosso, chapéu escuro, camisa azul-petróleo)"),
    "stack_c": dict(skin="#7a4a2e", hair="#1e1410", hair_style="buzz", shirt="#8a2a3a", shirt2="#6a1e2a", pants="#4a3a2a", shoes="#e8e4dc",
                    armband=False, helmet=False, cap="fedora", cap_c="#e8d8b0", age="adult", build="slim", earrings=True, label="Stack (nosso, chapéu creme, camisa vinho, brinco)"),
    "stack_vamp_c": dict(skin="#6a4a40", hair="#1e1410", hair_style="buzz", shirt="#8a2a3a", shirt2="#6a1e2a", pants="#4a3a2a", shoes="#e8e4dc",
                         armband=False, helmet=False, cap="fedora", cap_c="#e8d8b0", age="adult", build="slim", earrings=True, marks="#e5383b", label="Stack vampiro (nosso)"),
    "sammie_c": dict(skin="#8a5a3a", hair="#1e1410", hair_style="short", shirt="#f4f4f0", shirt2="#d8d4cc", pants="#5a4a3a", shoes="#2a1e18",
                     armband=False, helmet=False, cap=None, age="adult", build="slim", label="Sammie (nosso, camisa branca, violão)"),
    "sammie_velho_c": dict(skin="#7a4e32", hair="#e8e4dc", hair_style="short", shirt="#5a3a7a", shirt2="#4a2a6a", pants="#2a2a34", shoes="#141418",
                           armband=False, helmet=False, cap=None, age="old", beard=True, beard_c="#e8e4dc", glasses=True, label="Sammie velho (nosso, 1992)"),
    "remmick_c": dict(skin="#f2dcc8", hair="#c8702a", hair_style="side", shirt="#1e4a3a", shirt2="#3a2a22", pants="#2a2a30", shoes="#141418",
                      armband=False, helmet=False, cap=None, age="adult", build="slim", scarf=True, marks="#8a2a3a", label="Remmick (nosso, ruivo, casaco verde, cachecol)"),
    "iara_c": dict(skin="#9a6a48", hair="#1e1410", hair_style="braids", shirt="#3ab07a", shirt2="#2a8a5a", pants="#5a4a3a", shoes="#e8a84a",
                   armband=False, helmet=False, cap=None, age="adult", glasses=True, earrings=True, label="Iara (nossa, cientista da floresta)"),
    "mob_c": dict(skin="#f2d0b4", hair="#5a3a22", hair_style="short", shirt="#5a8a4a", shirt2="#4a7a3a", pants="#3a3a44", shoes="#e8e4dc",
                  armband=False, helmet=False, cap=None, age="kid", label="Mob (nosso, moletom verde-musgo)"),
    "mob_furia_c": dict(skin="#e8d0f0", hair="#5a3a22", hair_style="messy", shirt="#5a8a4a", shirt2="#4a7a3a", pants="#3a3a44", shoes="#e8e4dc",
                        armband=False, helmet=False, cap=None, age="kid", marks="#c08aff", label="Mob fora de controle (nosso, marcas roxas)"),
    "reigen_c": dict(skin="#efc6a2", hair="#2a1e1a", hair_style="side", shirt="#2a3a7a", shirt2="#1e2a5a", pants="#2a2a3a", shoes="#5a3a22",
                     armband=False, helmet=False, cap=None, age="adult", build="slim", mustache=True, scarf=True, label="Reigen (nosso, blazer azul-marinho, cachecol amarelo)"),
    "chefe_garra_c": dict(skin="#e0b894", hair="#d8d4cc", hair_style="side", shirt="#1e1e24", shirt2="#e5383b", pants="#1e1e24", shoes="#141418",
                          armband=False, helmet=False, cap=None, age="adult", build="wide", sunglasses=True, label="Chefe da organização (nosso, terno preto, óculos escuros)"),
})

# 26/12 tarde — Sakamoto Days (versão NOSSA: cores, cabelo e roupas próprios; marca = faixa vermelha na testa do Sakamoto)
CHARS.update({
    "sakamoto_c": dict(skin="#f0c8a0", hair="#3a2a22", hair_style="buzz", shirt="#f29a3a", shirt2="#e07a2a", pants="#4a5a7a", shoes="#2a2220",
                       armband=False, helmet=False, cap="headband", cap_c="#e5383b", age="adult", build="wide", label="Sakamoto gordo (nosso, avental laranja, faixa vermelha)"),
    "sakamoto_lenda_c": dict(skin="#f0c8a0", hair="#3a2a22", hair_style="undercut", shirt="#5a1e2e", shirt2="#3a121e", pants="#2a1e24", shoes="#141418",
                             armband=False, helmet=False, cap="headband", cap_c="#e5383b", age="adult", build="slim", tie=True, label="Sakamoto lendário (nosso, terno vinho, faixa vermelha)"),
    "aoi_c": dict(skin="#f4d2b8", hair="#b8582a", hair_style="waves", shirt="#3ab0a0", shirt2="#2a8a80", pants="#3a3a4a", shoes="#e8e4dc",
                  armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Aoi (nossa, ruiva, uniforme verde-água do caixa)"),
    "hana_c": dict(skin="#f4d2b8", hair="#5a3a22", hair_style="pigtails", shirt="#f2c94c", shirt2="#e0b030", pants="#e5566b", shoes="#e5566b",
                   armband=False, helmet=False, cap=None, age="kid", dress=True, label="Hana (nossa, vestido amarelo)"),
    "shin_c": dict(skin="#f2d4bc", hair="#2a2a3a", hair_style="fringe", shirt="#6ad0ff", shirt2="#4ab0e0", pants="#2a2a3a", shoes="#f4f4f0",
                   armband=False, helmet=False, cap=None, age="adult", build="slim", headphones=True, label="Shin (nosso, camisa azul-céu, fone = lê mentes)"),
    "lu_c": dict(skin="#f6dcc8", hair="#7a3a9a", hair_style="topknot", shirt="#e5566b", shirt2="#c83a50", pants="#2a2a3a", shoes="#141418",
                 armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, label="Lu (nossa, coque roxo, roupa coral)"),
    "rion_c": dict(skin="#e8c4a8", hair="#1e1418", hair_style="long", shirt="#2a2a34", shirt2="#e5383b", pants="#1e1e24", shoes="#141418",
                   armband=False, helmet=False, cap="fedora", age="adult", build="slim", sunglasses=True, label="Velha amiga misteriosa (nossa, chapéu e casaco escuro)"),
    "matador_c": dict(skin="#d8a888", hair="#d8d4cc", hair_style="mohawk", shirt="#3a3a44", shirt2="#2a2a30", pants="#1e1e24", shoes="#141418",
                      armband=False, helmet=False, cap=None, age="adult", build="wide", sunglasses=True, label="Assassino caçador de prêmio (nosso)"),
    "surfista_br_c": dict(skin="#c89068", hair="#e8c050", hair_style="waves", shirt="#3ab0c8", shirt2="#2a90a8", pants="#f29a3a", shoes="#f4f4f0",
                          armband=False, helmet=False, cap=None, age="adult", build="slim", label="Duda Surf (nosso, regata azul, bermuda laranja)"),
})

# 27/12 manhã — Dandadan (versão NOSSA: cores, cabelo e roupa próprios; marcas criadas por nós:
# Momo = jaqueta coral + brincos, aura DOURADA nas mãos; Okarun = óculos redondos + suéter mostarda;
# Okarun turbo = cabelo branco arrepiado + marcas vermelhas; Vovó Turbo = espírito lilás de coque, xale roxo)
CHARS.update({
    "momo_c": dict(skin="#f4d2b8", hair="#c8502a", hair_style="waves", shirt="#e5566b", shirt2="#c83a50", pants="#2a3a6a", shoes="#f4f4f0",
                   armband=False, helmet=False, cap=None, age="kid", earrings=True, label="Momo (nossa, ruiva, jaqueta coral)"),
    "okarun_c": dict(skin="#f2d4bc", hair="#1e2a4a", hair_style="fringe", shirt="#d8a83a", shirt2="#b8882a", pants="#3a3a44", shoes="#e8e4dc",
                     armband=False, helmet=False, cap=None, age="kid", build="slim", glasses=True, label="Okarun (nosso, óculos redondos, suéter mostarda)"),
    "okarun_turbo_c": dict(skin="#e8d8e8", hair="#f4f4f0", hair_style="messy", shirt="#d8a83a", shirt2="#b8882a", pants="#3a3a44", shoes="#e8e4dc",
                           armband=False, helmet=False, cap=None, age="kid", build="slim", marks="#e5383b", label="Okarun turbo (nosso, cabelo branco, marcas vermelhas)"),
    "vovo_turbo_c": dict(skin="#d8d0f0", hair="#f4f4f0", hair_style="bun", shirt="#6a4ac8", shirt2="#4a2a9a", pants="#3a2a6a", shoes="#2a1e3a",
                         armband=False, helmet=False, cap=None, age="old", marks="#c08aff", label="Vovó Turbo (nossa, espírito lilás, xale roxo)"),
    "vovo_momo_c": dict(skin="#efc6a8", hair="#d8d4cc", hair_style="bun", shirt="#3a8a6a", shirt2="#2a6a4a", pants="#4a3a2a", shoes="#2a1e18",
                        armband=False, helmet=False, cap=None, age="old", glasses=True, label="Avó da Momo (nossa, médium, roupa verde)"),
})

# 27/12 manhã — As Novas Desventuras de Cliff Booth (versão NOSSA; marcas criadas por nós:
# Cliff = camisa de flanela vermelha + medalha (herói de guerra); Charlie = terno lilás de astro + óculos escuros;
# Toni = vestido verde-água; irmãos = jaquetas pretas iguais, um alto (bigode) e um baixo (careca); Hot Rod = jaqueta laranja)
CHARS.update({
    "cliff_c": dict(skin="#e8b48c", hair="#d8b060", hair_style="side", shirt="#c0392b", shirt2="#8a2a1e", pants="#3a4a6a", shoes="#5a3a22",
                    armband=False, helmet=False, cap=None, age="adult", build="wide", medal=True, stubble=True, label="Cliff (nosso, flanela vermelha, medalha)"),
    "charlie_c": dict(skin="#f0c8a8", hair="#3a2a22", hair_style="short", shirt="#9a7ac8", shirt2="#7a5aa8", pants="#5a4a8a", shoes="#f4f4f0",
                      armband=False, helmet=False, cap=None, age="adult", sunglasses=True, label="Charlie (nosso, terno lilás de astro de TV)"),
    "toni_c": dict(skin="#f4d2b8", hair="#1e1410", hair_style="long_curly", shirt="#3ab0a0", shirt2="#2a8a80", pants=None, dress="#3ab0a0", shoes="#e5566b",
                   armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Toni (nossa, vestido verde-água)"),
    "irmao_alto_c": dict(skin="#d8a080", hair="#1e1410", hair_style="buzz", shirt="#1e1e24", shirt2="#3a3a44", pants="#2a2a30", shoes="#141418",
                         armband=False, helmet=False, cap=None, age="adult", build="slim", mustache=True, label="Irmão alto (nosso, jaqueta preta, bigode)"),
    "irmao_baixo_c": dict(skin="#d8a080", hair="#1e1410", hair_style="bald", shirt="#1e1e24", shirt2="#3a3a44", pants="#2a2a30", shoes="#141418",
                          armband=False, helmet=False, cap=None, age="adult", build="wide", stubble=True, label="Irmão baixo (nosso, careca, jaqueta preta)"),
    "hotrod_c": dict(skin="#6a4a3a", hair="#1e1410", hair_style="afro", shirt="#f29a3a", shirt2="#d87a2a", pants="#3a2a22", shoes="#e8e4dc",
                     armband=False, helmet=False, cap=None, age="adult", build="slim", label="Hot Rod (nosso, jaqueta laranja)"),
    "pai_cliff_c": dict(skin="#e8b48c", hair="#e8e4dc", hair_style="short", shirt="#6a7a5a", shirt2="#4a5a3a", pants="#4a3a2a", shoes="#2a1e18",
                        armband=False, helmet=False, cap=None, age="old", glasses=True, label="Pai do Cliff (nosso)"),
})

# 27/12 manhã — ImaginaSó: meteorologista nova
CHARS.update({
    "meteoro_c": dict(skin="#b07850", hair="#2a1e1a", hair_style="topknot", shirt="#3a7ad8", shirt2="#2a5aa8", pants="#2a2a3a", shoes="#f4f4f0",
                      armband=False, helmet=False, cap=None, age="adult", glasses=True, earrings=True, label="Lu Tempo (nossa, meteorologista, blazer azul)"),
})

# 27/12 tarde — Guerreiras do K-Pop (versão NOSSA: cores, cabelo e roupa próprios; marcas criadas por nós:
# Rumi = jaqueta branca com faixa lilás + microfone lilás; quando o segredo aparece: marcas lilás na pele (rumi_marcas_c)
# Mira = alta, cabelo loiro platinado, jaqueta verde-limão; Zoey = baixinha, cachos castanhos, fone laranja
# Jinu = cabelo prateado, jaqueta vinho, brinco; Gwi-Ma = rei demônio grandão, pele vinho, chamas laranja; mentora = coque grisalho, azul-marinho)
CHARS.update({
    "rumi_c": dict(skin="#f2d0b4", hair="#1e1a2e", hair_style="pony", shirt="#f4f4f0", shirt2="#b07aff", pants="#3a2a5a", shoes="#b07aff",
                   armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, acc="#b07aff", label="Rumi (nossa, jaqueta branca e lilás)"),
    "rumi_marcas_c": dict(skin="#f2d0b4", hair="#1e1a2e", hair_style="pony", shirt="#f4f4f0", shirt2="#b07aff", pants="#3a2a5a", shoes="#b07aff",
                          armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, acc="#b07aff", marks="#b07aff", label="Rumi com as marcas (nossa)"),
    "mira_c": dict(skin="#f4dcc8", hair="#f0e0a0", hair_style="long", shirt="#a8d83a", shirt2="#7ab02a", pants="#2a2a34", shoes="#f4f4f0",
                   armband=False, helmet=False, cap=None, age="adult", build="slim", label="Mira (nossa, loira platinada, jaqueta verde-limão)"),
    "zoey_c": dict(skin="#e8bc98", hair="#7a4a2a", hair_style="curly", shirt="#f29a3a", shirt2="#d87a2a", pants="#3a5a8a", shoes="#f4f4f0",
                   armband=False, helmet=False, cap=None, age="adult", headphones=True, label="Zoey (nossa, cachos, fone laranja)"),
    "jinu_c": dict(skin="#e8d4c8", hair="#c8ccd8", hair_style="undercut", shirt="#7a1a3a", shirt2="#5a0e2a", pants="#1e1e2a", shoes="#141418",
                   armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, acc="#e5383b", label="Jinu (nosso, cabelo prateado, jaqueta vinho)"),
    "jinu_demonio_c": dict(skin="#b8a0c8", hair="#c8ccd8", hair_style="undercut", shirt="#7a1a3a", shirt2="#5a0e2a", pants="#1e1e2a", shoes="#141418",
                           armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, acc="#e5383b", marks="#e5383b", label="Jinu demônio (nosso)"),
    "gwima_c": dict(skin="#6a1a2a", hair="#ff7a1a", hair_style="spiky", shirt="#2a0e14", shirt2="#1a0a0e", pants="#1a0a0e", shoes="#0e0608",
                    armband=False, helmet=False, cap=None, age="adult", build="wide", marks="#ffb03a", label="Gwi-Ma (nosso, rei demônio de chamas)"),
    "mentora_c": dict(skin="#e8c4a8", hair="#b8b4ac", hair_style="bun", shirt="#2a3a6a", shirt2="#1e2a4a", pants="#2a2a3a", shoes="#1e1e24",
                      armband=False, helmet=False, cap=None, age="old", glasses=True, label="Mentora da Rumi (nossa)"),
})

# 27/12 tarde — Diários de uma Apotecária (versão NOSSA; marcas criadas por nós:
# Maomao = cabelo preto em coque, roupa azul-petróleo com avental creme + potinho de ervas; Jinshi = cabelo castanho-claro longo,
# roupa branca com faixa dourada; Gyokuyou = vestido verde-esmeralda, brincos dourados; Lakan = monóculo (óculos), farda cinza, barba por fazer)
CHARS.update({
    "maomao_c": dict(skin="#f2d6bc", hair="#1a1418", hair_style="bun", shirt="#2a7a8a", shirt2="#f0e4c8", pants="#2a5a6a", shoes="#3a2a22",
                     armband=False, helmet=False, cap=None, age="adult", build="slim", label="Maomao (nossa, azul-petróleo, avental creme)"),
    "jinshi_c": dict(skin="#f4dcc8", hair="#b08a5a", hair_style="long", shirt="#f4f4f0", shirt2="#f2c94c", pants="#e8e0d0", shoes="#8a6a3a",
                     armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, acc="#f2c94c", label="Jinshi (nosso, roupa branca e dourada)"),
    "gyokuyou_c": dict(skin="#e8c0a0", hair="#2a1a14", hair_style="waves", shirt="#1a9a6a", shirt2="#127a52", pants=None, dress="#1a9a6a", shoes="#f2c94c",
                       armband=False, helmet=False, cap=None, age="adult", earrings=True, acc="#f2c94c", label="Gyokuyou (nossa, vestido esmeralda)"),
    "lakan_c": dict(skin="#e0b494", hair="#6a6058", hair_style="messy", shirt="#6a6a74", shirt2="#4a4a54", pants="#3a3a44", shoes="#1e1e24",
                    armband=False, helmet=False, cap=None, age="adult", glasses=True, stubble=True, label="Lakan (nosso, monóculo, farda cinza)"),
})

# 27/12 tarde — ImaginaSó: geóloga nova
CHARS.update({
    "geo_c": dict(skin="#c08a60", hair="#2a1a14", hair_style="braids", shirt="#f29a3a", shirt2="#d87a2a", pants="#5a6a3a", shoes="#6a4a2a",
                  armband=False, helmet=False, cap="headband", cap_c="#e5383b", age="adult", acc="#e5383b", label="Bia Rocha (nossa, geóloga, colete laranja)"),
})


# 28/12 manhã — Harry Potter e a Pedra Filosofal (versão NOSSA: nada de óculos redondos, cicatriz, uniforme ou cores
# das casas; marcas criadas por nós a partir do papel): Harry = cachecol laranja (o menino da carta); Rony = suéter
# mostarda, cabelo loiro-escuro; Hermione = tranças pretas, suéter roxo, livro; Snape = capa ameixa, cabelo grisalho,
# vidrinho de poção; Quirrell = turbante laranja-ocre, roupa oliva, gago; Hagrid = gigante de barba grisalha, casaco verde
CHARS.update({
    "harry_c": dict(skin="#f2d4bc", hair="#5a3a22", hair_style="messy", shirt="#2a9a8a", shirt2="#1e7a6a", pants="#3a3a4a", shoes="#e8e4dc",
                    armband=False, helmet=False, cap=None, age="kid", build="slim", scarf="#f28a2a", label="Harry (nosso, cachecol laranja)"),
    "rony_c": dict(skin="#f4d2b8", hair="#b89a5a", hair_style="buzz", shirt="#d8a83a", shirt2="#b8882a", pants="#4a3a2a", shoes="#2a1e18",
                   armband=False, helmet=False, cap=None, age="kid", freckles=True, label="Rony (nosso, suéter mostarda)"),
    "hermione_c": dict(skin="#c8906a", hair="#1e1410", hair_style="braids", shirt="#8a5ac8", shirt2="#6a3aa8", pants="#2a2a3a", shoes="#e5566b",
                       armband=False, helmet=False, cap=None, age="kid", earrings=True, label="Hermione (nossa, tranças, suéter roxo)"),
    "snape_c": dict(skin="#e8d4c4", hair="#8a8a94", hair_style="side", shirt="#5a2a4a", shirt2="#3a1a30", pants="#2a1a26", shoes="#141418",
                    armband=False, helmet=False, cap=None, age="adult", build="slim", label="Snape (nosso, capa ameixa, cabelo grisalho)"),
    "quirrell_c": dict(skin="#efd8c0", hair="#a88a5a", hair_style="short", shirt="#7a8a3a", shirt2="#5a6a2a", pants="#4a4a30", shoes="#3a2a1a",
                       armband=False, helmet=False, cap="turbante", cap_c="#d8903a", age="adult", build="slim", label="Quirrell (nosso, turbante ocre)"),
    "quirrell_sem_c": dict(skin="#efd8c0", hair="#a88a5a", hair_style="bald", shirt="#7a8a3a", shirt2="#5a6a2a", pants="#4a4a30", shoes="#3a2a1a",
                           armband=False, helmet=False, cap=None, age="adult", build="slim", label="Quirrell sem turbante (nosso)"),
    "hagrid_c": dict(skin="#e0a880", hair="#8a8a8a", hair_style="long_curly", shirt="#4a7a3a", shirt2="#3a5a2a", pants="#5a3a22", shoes="#2a1e18",
                     armband=False, helmet=False, cap=None, age="adult", build="wide", beard="#8a8a8a", label="Hagrid (nosso, gigante, casaco verde)"),
})

# 28/12 manhã — Slime (versão NOSSA): Satoru = funcionário de escritório, camisa azul-clara e gravata vermelha;
# Shion = cabelo preto em coque, roupa vinho, faixa dourada na testa (marca: a secretária fiel)
CHARS.update({
    "satoru_c": dict(skin="#f0d0b0", hair="#2a2220", hair_style="short", shirt="#a8c8e8", shirt2="#88a8c8", pants="#2a2a3a", shoes="#141418",
                     armband=False, helmet=False, cap=None, age="adult", tie="#d23b3b", glasses=False, label="Satoru (nosso, escritório, gravata vermelha)"),
    "shion_c": dict(skin="#f4d8c4", hair="#1e1418", hair_style="bun", shirt="#8a2a3a", shirt2="#6a1a2a", pants="#2a1a22", shoes="#141418",
                    armband=False, helmet=False, cap="headband", cap_c="#f2c94c", age="adult", earrings=True, label="Shion (nossa, coque preto, faixa dourada)"),
})

# 28/12 manhã — ImaginaSó (café): barista nova e cafeicultor novo
CHARS.update({
    "barista_c": dict(skin="#a8704a", hair="#2a1a14", hair_style="afro", shirt="#5a3a22", shirt2="#3a2416", pants="#2a2a30", shoes="#f4f4f0",
                      armband=False, helmet=False, cap=None, age="adult", earrings=True, label="Dani do Café (nossa, barista, avental marrom)"),
    "cafeicultor_c": dict(skin="#d8a070", hair="#e8e4dc", hair_style="short", shirt="#c8504a", shirt2="#a83a34", pants="#3a4a6a", shoes="#5a3a22",
                          armband=False, helmet=False, cap="straw", age="old", mustache=True, label="Seu Bento (nosso, cafeicultor, chapéu de palha)"),
})

# 28/12 tarde — A Empregada (versão NOSSA; nada do figurino/cabelo oficial): Millie = cabelo castanho ondulado,
# faixa amarela na cabeça + uniforme azul-marinho (marca: a empregada); Nina = cabelo ruivo-escuro comprido, vestido
# creme, brincos (marca: a patroa elegante); Andrew = cabelo preto penteado de lado, terno azul, gravata DOURADA
# (marca: o "príncipe"); investigadora = coque, casaco grafite
CHARS.update({
    "millie_c": dict(skin="#f0c8a8", hair="#6a3a22", hair_style="waves", shirt="#2a3a6a", shirt2="#1e2a50", pants="#2a3a6a", shoes="#141418",
                     armband=False, helmet=False, cap="headband", cap_c="#f2c94c", age="adult", label="Millie (nossa, faixa amarela, uniforme azul)"),
    "nina_c": dict(skin="#f4dcc8", hair="#8a2a22", hair_style="long", shirt="#2a8a6a", shirt2="#1e6a50", pants="#1e5a44", shoes="#8a2a3a",
                   armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, label="Nina (nossa, ruiva, vestido verde-esmeralda)"),
    "andrew_c": dict(skin="#e8c0a0", hair="#1e1814", hair_style="side", shirt="#2a4a7a", shirt2="#1e3a6a", pants="#1e2a44", shoes="#141418",
                     armband=False, helmet=False, cap=None, age="adult", tie="#e8b83a", label="Andrew (nosso, terno azul, gravata dourada)"),
    "investigadora_c": dict(skin="#8a5a3a", hair="#1e1410", hair_style="bun", shirt="#4a4a54", shirt2="#3a3a44", pants="#2a2a30", shoes="#141418",
                            armband=False, helmet=False, cap=None, age="adult", label="Investigadora (nossa, casaco grafite)"),
})

# 28/12 tarde — Chainsaw Man / Reze (versão NOSSA): Denji = cabelo azul-escuro bagunçado, jaqueta LARANJA (marca:
# motosserra laranja de brinquedo); Reze = cabelo verde-água comprido, avental de café cor de vinho (marca: pingente
# de anel-pino prateado num cordão rosa); Makima = cabelo dourado comprido, casaco preto (marca: os ratinhos)
CHARS.update({
    "denji_c": dict(skin="#f2d0b4", hair="#22304a", hair_style="messy", shirt="#e8742a", shirt2="#c85a1a", pants="#2a2a34", shoes="#e8e4dc",
                    armband=False, helmet=False, cap=None, age="adult", build="slim", label="Denji (nosso, jaqueta laranja)"),
    "reze_c": dict(skin="#f4dcc8", hair="#2a9a8a", hair_style="long", shirt="#8a2a4a", shirt2="#6a1a34", pants="#2a2a34", shoes="#f4f0e4",
                   armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, label="Reze (nossa, cabelo verde-água comprido, avental vinho)"),
    "makima_c": dict(skin="#f4e0d0", hair="#e8c26a", hair_style="long", shirt="#1e1e26", shirt2="#141418", pants="#1e1e26", shoes="#141418",
                     armband=False, helmet=False, cap=None, age="adult", build="slim", label="Makima (nossa, cabelo dourado comprido, casaco preto)"),
})

# 28/12 tarde — ImaginaSó (internet): Bia do Celular (protagonista, viciada no celular) e Seu Lauro, o padeiro
CHARS.update({
    "bia_cel_c": dict(skin="#c8906a", hair="#3a1e14", hair_style="pony", shirt="#3ac8b8", shirt2="#2aa898", pants="#3a3a5a", shoes="#ff7ac8",
                      armband=False, helmet=False, cap=None, age="adult", headphones="#ff7ac8", label="Bia do Celular (nossa, fone rosa, blusa turquesa)"),
    "padeiro_c": dict(skin="#e8b890", hair="#8a8a8a", hair_style="bald", shirt="#f4f4f0", shirt2="#dcdcd4", pants="#5a5a64", shoes="#2a2a30",
                      armband=False, helmet=False, cap="chef", age="old", mustache=True, label="Seu Lauro (nosso, padeiro)"),
})

# 29/12 manhã — Fuga de Alcatraz (versão NOSSA; nada do figurino oficial): uniforme de presídio em cores nossas.
# Frank = cabelo castanho-acinzentado penteado pra trás, uniforme azul-acinzentado, CACHECOL TIJOLO (marca: o cérebro
# da fuga); John = ruivo cacheado, faixa amarela; Clarence = loiro raspado de bigode, boné laranja; Charley (vizinho
# medroso) = careca de óculos, magro; Wolf = brutamontes de barba preta e moicano; Diretor = grisalho, chapéu e
# gravata vinho (marca: o chapéu)
CHARS.update({
    "frank_c": dict(skin="#e8c0a0", hair="#7a6a5a", hair_style="side", shirt="#7a8ca8", shirt2="#5e6e8a", pants="#4a5468", shoes="#2a2a30",
                    armband=False, helmet=False, cap=None, age="adult", scarf="#c8503a", stubble=True, label="Frank (nosso, cachecol tijolo)"),
    "john_c": dict(skin="#f0d0b4", hair="#b8502a", hair_style="curly", shirt="#8a9098", shirt2="#6e747c", pants="#4a5060", shoes="#2a2a30",
                   armband=False, helmet=False, cap="headband", cap_c="#f2c94c", age="adult", freckles=True, label="John (nosso, faixa amarela)"),
    "clarence_c": dict(skin="#e8c4a4", hair="#d8b86a", hair_style="buzz", shirt="#8a9098", shirt2="#6e747c", pants="#4a5060", shoes="#2a2a30",
                       armband=False, helmet=False, cap="bone", cap_c="#f28a2a", age="adult", mustache=True, label="Clarence (nosso, boné laranja)"),
    "charley_c": dict(skin="#f0d8c0", hair="#8a7a6a", hair_style="bald", shirt="#9aa4b0", shirt2="#7e8894", pants="#4a5060", shoes="#2a2a30",
                      armband=False, helmet=False, cap=None, age="adult", build="slim", glasses=True, label="Charley (nosso, careca de óculos)"),
    "wolf_c": dict(skin="#d8a880", hair="#1e1814", hair_style="mohawk", shirt="#6a6e78", shirt2="#50545e", pants="#3a3e48", shoes="#141418",
                   armband=False, helmet=False, cap=None, age="adult", build="wide", beard="#1e1814", label="Wolf (nosso, brutamontes de moicano)"),
    "diretor_c": dict(skin="#efd4bc", hair="#b8b8b8", hair_style="short", shirt="#4a3a2e", shirt2="#3a2c22", pants="#3a2c22", shoes="#141418",
                      armband=False, helmet=False, cap="fedora", age="old", tie="#8a1e2e", label="Diretor (nosso, chapéu e gravata vinho)"),
})

# 29/12 manhã — Dr. Stone (versão NOSSA; nada do cabelo/roupa oficiais): Senku = cabelo AZUL-ESCURO com franja,
# jaleco branco e óculos de proteção (marca: o frasco verde-água); Taiju = cabelo preto raspado, grandão, regata
# verde-musgo e faixa vermelha na testa; Tsukasa = cabelo prateado ondulado, colete vinho, cachecol dourado
# (marca: o punho fechado); Byakuya = astronauta de barba grisalha, macacão branco com capacete
CHARS.update({
    "senku_c": dict(skin="#f2d4bc", hair="#24346a", hair_style="fringe", shirt="#f4f4f0", shirt2="#d8d8d0", pants="#3a4a5a", shoes="#5a3a22",
                    armband=False, helmet=False, cap=None, age="adult", build="slim", glasses=True, label="Senku (nosso, cabelo azul, jaleco)"),
    "taiju_c": dict(skin="#d8a880", hair="#1e1814", hair_style="buzz", shirt="#5a7a3a", shirt2="#46602c", pants="#5a4a3a", shoes="#5a3a22",
                    armband=False, helmet=False, cap="headband", cap_c="#d23b3b", age="adult", build="wide", label="Taiju (nosso, faixa vermelha)"),
    "tsukasa_c": dict(skin="#ecd0b8", hair="#dcd4e8", hair_style="waves", shirt="#7a2a34", shirt2="#5a1e26", pants="#3a2a2a", shoes="#2a1e18",
                      armband=False, helmet=False, cap=None, age="adult", build="wide", scarf="#e8b83a", label="Tsukasa (nosso, cabelo prateado, colete vinho)"),
    "byakuya_c": dict(skin="#e8c0a0", hair="#9a9a9a", hair_style="short", shirt="#f4f4f0", shirt2="#d8dce4", pants="#e8ecf4", shoes="#3a8ad8",
                      armband=False, helmet=False, cap="astro", age="adult", beard="#9a9a9a", label="Byakuya (nosso, astronauta de barba grisalha)"),
    "senku_pedra_c": dict(skin="#a8a49c", hair="#8a8680", hair_style="fringe", shirt="#9a968e", shirt2="#8a867e", pants="#8a867e", shoes="#7a766e",
                          armband=False, helmet=False, cap=None, age="adult", build="slim", label="Senku de pedra"),
    "taiju_pedra_c": dict(skin="#a8a49c", hair="#8a8680", hair_style="buzz", shirt="#9a968e", shirt2="#8a867e", pants="#8a867e", shoes="#7a766e",
                          armband=False, helmet=False, cap=None, age="adult", build="wide", label="Taiju de pedra"),
})

# 29/12 manhã — ImaginaSó (meteoro): Lucas do Telescópio (protagonista, astrônomo amador) e Sergei (morador da Rússia)
CHARS.update({
    "lucas_tel_c": dict(skin="#8a5a3a", hair="#1e1410", hair_style="curly", shirt="#2a4a8a", shirt2="#1e3a6a", pants="#3a3a44", shoes="#f2c94c",
                        armband=False, helmet=False, cap=None, age="adult", glasses=True, label="Lucas do Telescópio (nosso, camisa azul-estrelas)"),
    "sergei_c": dict(skin="#f2dcc8", hair="#c8a86a", hair_style="short", shirt="#8a2a2a", shirt2="#6a1e1e", pants="#2a2a34", shoes="#141418",
                     armband=False, helmet=False, cap="beanie", cap_c="#3a6ab8", age="adult", scarf="#f4f0e4", label="Sergei (nosso, gorro azul, cachecol branco)"),
})

# 29/12 tarde — Superman (versão NOSSA; nada do traje/símbolo/capa oficiais): Kal = cabelo castanho-avermelhado, traje
# VERDE-ÁGUA com cachecol dourado e medalha-estrela (marca: a medalha); Ultraman (clone) = mesmo corpo, traje grafite,
# máscara e cachecol vinho; Lex = grisalho de óculos escuros, terno branco, gravata verde (marca: óculos escuros);
# Lois = cabelo afro, blazer laranja, brincos (marca: o caderno de repórter); Senhor Incrível = cabelo raspado, fones,
# jaqueta roxa (marca: fones)
CHARS.update({
    "kal_c": dict(skin="#f0c8a4", hair="#6a3a22", hair_style="side", shirt="#2aa88a", shirt2="#1e8a72", pants="#1e6a5a", shoes="#f2c94c",
                  armband=False, helmet=False, cap=None, age="adult", build="wide", scarf="#f2c94c", medal=True, label="Kal (nosso, traje verde-água, medalha-estrela)"),
    "ultraman_c": dict(skin="#e8c0a0", hair="#2a2a30", hair_style="side", shirt="#4a4a56", shirt2="#3a3a44", pants="#2a2a34", shoes="#8a1e2e",
                       armband=False, helmet=False, cap=None, age="adult", build="wide", scarf="#8a1e2e", hero_mask=True, label="Ultraman (nosso, clone de traje grafite e máscara)"),
    "lex_c": dict(skin="#efd4bc", hair="#b8b8b8", hair_style="short", shirt="#f0efe8", shirt2="#d8d6cc", pants="#d8d6cc", shoes="#2a2a30",
                  armband=False, helmet=False, cap=None, age="adult", sunglasses=True, tie="#2a8a4a", label="Lex (nosso, terno branco, óculos escuros)"),
    "lois_c": dict(skin="#a86a44", hair="#1e1410", hair_style="afro", shirt="#f28a2a", shirt2="#d8721e", pants="#3a3a54", shoes="#8a1e2e",
                   armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, acc="#f2c94c", label="Lois (nossa, blazer laranja)"),
    "incrivel_c": dict(skin="#6a442a", hair="#141010", hair_style="buzz", shirt="#7a3ab8", shirt2="#5e2a96", pants="#2a2a34", shoes="#e8e4dc",
                       armband=False, helmet=False, cap=None, age="adult", headphones=True, label="Senhor Incrível (nosso, jaqueta roxa, fones)"),
})

# 29/12 tarde — ImaginaSó (tsunami): Jana Salva-vidas (protagonista, Recife), Seu Bento (pescador de 1755) e Dona Inês
CHARS.update({
    "jana_salva_c": dict(skin="#8a5a3a", hair="#2a1a12", hair_style="braids", shirt="#e5383b", shirt2="#c82a2e", pants="#f2c94c", shoes="#f2c94c",
                         armband=False, helmet=False, cap="bone", cap_c="#f2c94c", age="adult", build="slim", acc="#f2c94c", label="Jana Salva-vidas (nossa, regata vermelha, boné amarelo)"),
    "bento_1755_c": dict(skin="#c88a5a", hair="#4a3a2a", hair_style="short", shirt="#e8dcc0", shirt2="#cfc2a4", pants="#7a5a3a", shoes="#5a3a22",
                         armband=False, helmet=False, cap="straw", age="old", beard=True, beard_c="#8a7a6a", label="Seu Bento (nosso, pescador de 1755)"),
    "ines_1755_c": dict(skin="#e8c0a0", hair="#5a3a22", hair_style="long", shirt="#4a6a9a", shirt2="#3a5a8a", pants="#4a6a9a", shoes="#5a3a22",
                        armband=False, helmet=False, cap=None, age="adult", dress=True, label="Dona Inês (nossa, 1755)"),
})

# 29/12 tarde — One Piece (versão NOSSA; sem chapéu de palha, colete vermelho nem cicatriz oficiais): Luffy = cabelo
# castanho bagunçado, regata AZUL-CÉU, bermuda creme e medalha de sol (marca: a medalha de sol, ligada ao Deus do Sol);
# Kaido = gigante de moicano vinho, barba, casaco roxo-escuro (marca: tamanho e moicano); Shanks = cabelo loiro ondulado,
# casaco verde e quepe de capitão (marca: o quepe); agente do governo = terno preto e óculos escuros
CHARS.update({
    "luffy_c": dict(skin="#f2d0b4", hair="#4a2a1a", hair_style="messy", shirt="#5ab8f0", shirt2="#3a9ad8", pants="#f2e6c8", shoes="#c8503a",
                    armband=False, helmet=False, cap=None, age="adult", build="slim", medal=True, label="Luffy (nosso, camisa azul-céu, medalha de sol)"),
    "kaido_c": dict(skin="#d8a880", hair="#7a1e2e", hair_style="mohawk", shirt="#3a2a5a", shirt2="#2a1e46", pants="#2a2a34", shoes="#141418",
                    armband=False, helmet=False, cap=None, age="adult", build="wide", beard="#3a1a1a", label="Kaido (nosso, moicano vinho)"),
    "shanks_c": dict(skin="#efd0b4", hair="#e8c86a", hair_style="waves", shirt="#2a7a4a", shirt2="#1e6038", pants="#3a2a22", shoes="#141418",
                     armband=False, helmet=False, cap="officer", age="adult", stubble=True, label="Shanks (nosso, loiro, quepe de capitão)"),
    "agente_gov_c": dict(skin="#e8c0a0", hair="#1e1814", hair_style="short", shirt="#2a2a30", shirt2="#1e1e24", pants="#1e1e24", shoes="#141418",
                         armband=False, helmet=False, cap=None, age="adult", sunglasses=True, tie="#2a2a30", label="Agente do governo (nosso)"),
})

# 30/12 manhã — Filme em Minutos (filme de espião, formato "descubra qual é"; versão NOSSA, sem copiar ator nem figurino):
# o espião = terno azul-marinho e GRAVATA VERMELHA (marca); a mãe = cabelo castanho-avermelhado e vestido verde com brincos
# dourados (marca: brincos); a filha = maria-chiquinha castanho-avermelhada, camiseta amarela; a nova espiã = roupa preta e
# brincos vermelhos; o vilão = túnica verde-acinzentada e MEIA-MÁSCARA verde (marca, criada por nós)
CHARS.update({
    "espiao_c": dict(skin="#f0d2b8", hair="#7a5a3a", hair_style="short", shirt="#2e3a52", shirt2="#222c40", pants="#222c40", shoes="#141418",
                     armband=False, helmet=False, cap=None, age="adult", stubble=True, tie="#b8323a", label="o espião (nosso, terno azul-marinho, gravata vermelha)"),
    "mae_espia_c": dict(skin="#f2d6c0", hair="#8a3a22", hair_style="long", shirt="#3a8a6a", shirt2="#2a7458", pants=None, dress="#3a8a6a", shoes="#2a1e18",
                        armband=False, helmet=False, cap=None, age="adult", earrings=True, acc="#f2c94c", label="a mãe (nossa, vestido verde, brincos dourados)"),
    "filha_azul_c": dict(skin="#f2d6c0", hair="#8a3a22", hair_style="pigtails", shirt="#f2c94c", shirt2="#d8ae34", pants="#3a8ad8", shoes="#e5383b",
                         armband=False, helmet=False, cap=None, age="kid", label="a filha (nossa, maria-chiquinha, camiseta amarela)"),
    "espia_nova_c": dict(skin="#7a4a2e", hair="#1e1410", hair_style="bob", shirt="#1e1e24", shirt2="#141418", pants="#1e1e24", shoes="#141418",
                         armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, acc="#e5383b", label="a nova espiã (nossa, roupa preta, brincos vermelhos)"),
    "vilao_ilha_c": dict(skin="#e8d4c4", hair="#2a2a2a", hair_style="side", shirt="#4a6a5a", shirt2="#3a5a4a", pants="#2a3a32", shoes="#141418",
                         armband=False, helmet=False, cap=None, mask="#c8e0c8", mask2="#3a6a3a", mask_half=True, age="adult", build="slim", label="o vilão (nosso, meia-máscara verde)"),
})

# 30/12 manhã — Studio Anime Flash (mundo dos espíritos; versão NOSSA, sem copiar roupa, penteado nem paleta oficiais):
# a menina = maria-chiquinha preta, camiseta LARANJA, bermuda azul e FAIXA VERDE na cabeça (marca); o pai = camisa polo azul e
# óculos; a mãe = cabelo chanel castanho e blusa vinho; o garoto do rio = cabelo prateado, roupa azul-escura e LENÇO AZUL-ÁGUA
# (marca); a bruxa = coque vermelho, vestido magenta e brincos dourados enormes (marca)
CHARS.update({
    "menina_tunel_c": dict(skin="#f4d8c0", hair="#2a1e1a", hair_style="pigtails", shirt="#f28a2a", shirt2="#d8721e", pants="#3a6ac8", shoes="#e5383b",
                           armband=False, helmet=False, cap="headband", cap_c="#5ad07a", age="kid", label="a menina (nossa, camiseta laranja, faixa verde)"),
    "pai_tunel_c": dict(skin="#efcfb2", hair="#3a2a1e", hair_style="short", shirt="#5a8ad8", shirt2="#4a74c0", pants="#c8b48a", shoes="#5a3a22",
                        armband=False, helmet=False, cap=None, age="adult", build="wide", glasses=True, label="o pai (nosso, polo azul, óculos)"),
    "mae_tunel_c": dict(skin="#f2d6c0", hair="#6a3a22", hair_style="bob", shirt="#a8324a", shirt2="#8a2a3c", pants="#3a3a4a", shoes="#2a1e18",
                        armband=False, helmet=False, cap=None, age="adult", label="a mãe (nossa, blusa vinho)"),
    "garoto_rio_c": dict(skin="#f0dcc8", hair="#dfe6ee", hair_style="fringe", shirt="#2a4a8a", shirt2="#1e3a6a", pants="#2a2a3a", shoes="#1e1e24",
                         armband=False, helmet=False, cap=None, scarf="#6ad0ff", age="kid", build="slim", label="o garoto do rio (nosso, cabelo prateado, lenço azul-água)"),
    "bruxa_banho_c": dict(skin="#f0d0b8", hair="#c83a3a", hair_style="bun", shirt="#8a2a7a", shirt2="#721e64", pants=None, dress="#8a2a7a", shoes="#2a1e18",
                          armband=False, helmet=False, cap=None, age="old", build="wide", earrings=True, acc="#f2c94c", label="a bruxa (nossa, coque vermelho, vestido magenta)"),
})

# 30/12 manhã — ImaginaSó (calendário de 13 meses): o inventor de 1902 (bigode branco, terno marrom, gravata azul)
CHARS.update({
    "inventor_1902_c": dict(skin="#efcfb2", hair="#e8e4dc", hair_style="side", shirt="#6a4a32", shirt2="#5a3e2a", pants="#4a3626", shoes="#2a1e18",
                            armband=False, helmet=False, cap=None, age="old", mustache=True, beard_c="#e8e4dc", glasses=True, tie="#2a4a8a", label="o inventor de 1902 (nosso, bigode branco)"),
})

# 30/12 tarde — Filme em Minutos (filme das emoções, formato "descubra qual é"; versão NOSSA, sem copiar figurino):
# a menina = rabo de cavalo castanho, camisa de hóquei AZUL-PETRÓLEO e FAIXA AMARELA na cabeça (marca); as amigas = uma de
# tranças e camiseta verde-limão, outra de cabelo curto cacheado e camiseta lilás; a jogadora mais velha = cabelo preto
# preso, camisa vermelha e boné vermelho (marca)
CHARS.update({
    "menina_hoquei_c": dict(skin="#f2d2b6", hair="#6a4026", hair_style="topknot", shirt="#1e7a8a", shirt2="#16606e", pants="#2a3a5a", shoes="#f8f4ec",
                            armband=False, helmet=False, cap="headband", cap_c="#ffd23a", age="kid", label="a menina (nossa, camisa azul-petróleo, faixa amarela)"),
    "amiga_trancas_c": dict(skin="#8a5a3a", hair="#1e1410", hair_style="braids", shirt="#9ad03a", shirt2="#7ab02a", pants="#3a4a8a", shoes="#f8f4ec",
                            armband=False, helmet=False, cap=None, age="kid", label="a amiga 1 (nossa, tranças, verde-limão)"),
    "amiga_cachos_c": dict(skin="#f0d0b0", hair="#c87a3a", hair_style="curly", shirt="#b07aff", shirt2="#9060e0", pants="#2a2a3a", shoes="#e5383b",
                           armband=False, helmet=False, cap=None, age="kid", glasses=True, label="a amiga 2 (nossa, cachos ruivos, óculos, lilás)"),
    "jogadora_velha_c": dict(skin="#d8a880", hair="#141418", hair_style="long", shirt="#d8323a", shirt2="#b82a30", pants="#1e1e24", shoes="#f8f4ec",
                             armband=False, helmet=False, cap="bone", cap_c="#d8323a", age="adult", build="slim", label="a jogadora mais velha (nossa, boné vermelho)"),
})

# 30/12 tarde — Studio Anime Flash (prédio dos 300 atacantes; versão NOSSA, sem copiar penteado, uniforme nem paleta oficiais):
# o garoto = cabelo castanho-escuro com franja, camisa VERDE-ESMERALDA nº e FAIXA BRANCA na testa (marca); o driblador = cachos
# loiro-mostarda, sardas, camisa laranja; o velocista = coque castanho, camisa azul-celeste, faixa vermelha no braço (marca);
# o treinador = cabelo grisalho, óculos redondos, casaco roxo e cachecol amarelo (marca); o número um = cabelo branco
# undercut, camisa preta e brinco dourado (marca)
CHARS.update({
    "atacante_c": dict(skin="#f2d6bc", hair="#3a2618", hair_style="fringe", shirt="#1e9a6a", shirt2="#16805a", pants="#f8f4ec", shoes="#141418",
                       armband=False, helmet=False, cap="headband", cap_c="#f8f4ec", age="adult", build="slim", label="o garoto (nosso, camisa verde, faixa branca)"),
    "driblador_c": dict(skin="#f0d0b0", hair="#d8a83a", hair_style="curly", shirt="#f28a2a", shirt2="#d8721e", pants="#2a2a3a", shoes="#141418",
                        armband=False, helmet=False, cap=None, age="adult", build="slim", freckles=True, label="o driblador (nosso, cachos mostarda, sardas)"),
    "velocista_c": dict(skin="#e8c0a0", hair="#5a3a22", hair_style="topknot", shirt="#6ab8ff", shirt2="#4a9ae0", pants="#2a2a3a", shoes="#f8f4ec",
                        armband=False, helmet=False, cap="headband", cap_c="#e5383b", age="adult", build="slim", label="o velocista (nosso, azul-celeste, faixa vermelha)"),
    "treinador_oculos_c": dict(skin="#e8d4c4", hair="#a8a8b0", hair_style="side", shirt="#5a2a7a", shirt2="#481e64", pants="#2a2a3a", shoes="#141418",
                               armband=False, helmet=False, cap=None, age="adult", build="slim", glasses=True, scarf="#ffd23a", label="o treinador (nosso, óculos, cachecol amarelo)"),
    "numero_um_c": dict(skin="#f0dcc8", hair="#f4f4f8", hair_style="undercut", shirt="#1e1e24", shirt2="#141418", pants="#1e1e24", shoes="#f8f4ec",
                        armband=False, helmet=False, cap=None, age="adult", earrings=True, acc="#f2c94c", label="o número um (nosso, cabelo branco, brinco dourado)"),
})

# 30/12 tarde — ImaginaSó (Mega da Virada): o apostador sonhador (black power, camisa amarela, boné verde)
CHARS.update({
    "apostador_c": dict(skin="#6a4228", hair="#141010", hair_style="afro", shirt="#f2c94c", shirt2="#d8ae34", pants="#3a5a8a", shoes="#f8f4ec",
                        armband=False, helmet=False, cap="bone", cap_c="#2a9a5a", age="adult", beard=True, label="o apostador (nosso, camisa amarela, boné verde)"),
})

# 31/12 manhã — Filme em Minutos (filme do ogro do pântano — versão NOSSA, "descubra qual é"):
# ogro = pele verde, careca, TOCOS na cabeça (marca nossa), túnica AZUL | princesa = trança preta, vestido DOURADO, TIARA prata (marca)
# princesa à noite = mesma roupa e tiara, pele verde e tocos | lorde = baixinho (desenhar menor), roxo, COROA ENORME dourada (marca)
CHARS.update({
    "ogro_c": dict(skin="#7ab84a", hair="#4a6a2a", hair_style="bald", shirt="#3a6a9a", shirt2="#2e5880", pants="#6a4a2a", shoes="#4a3020",
                   armband=False, helmet=False, cap=None, age="adult", build="wide", nubs=True, label="o ogro (nosso, túnica azul, tocos na cabeça)"),
    "princesa_c": dict(skin="#f2d6bc", hair="#2a1e1a", hair_style="braids", shirt="#f2c94c", shirt2="#d8ae34", dress="#f2c94c", pants="#f2c94c", shoes="#8a5a2a",
                       armband=False, helmet=False, cap="tiara", cap_c="#e8e8f0", age="adult", build="slim", label="a princesa (nossa, trança preta, vestido dourado, tiara)"),
    "princesa_ogra_c": dict(skin="#7ab84a", hair="#2a1e1a", hair_style="braids", shirt="#f2c94c", shirt2="#d8ae34", dress="#f2c94c", pants="#f2c94c", shoes="#8a5a2a",
                            armband=False, helmet=False, cap="tiara", cap_c="#e8e8f0", age="adult", nubs=True, label="a princesa à noite (nossa, verde, mesma tiara)"),
    "lorde_c": dict(skin="#f0d0b8", hair="#1e1610", hair_style="side", shirt="#7a2a9a", shirt2="#c8a03a", pants="#4a1e5a", shoes="#141418",
                    armband=False, helmet=False, cap="coroa", cap_c="#f2c94c", age="adult", mustache=True, label="o lorde (nosso, roxo, coroa enorme)"),
})

# 31/12 manhã — Studio Anime Flash (mundo onde quase todos têm poder — versão NOSSA, "descubra qual é"):
# garoto sem poder = cabelo azul-marinho bagunçado, moletom AMARELO, TÊNIS VERMELHO (marca) | colega explosivo = cabelo vinho espetado, jaqueta roxa
# herói sorridente = enorme, cabelo prata curto, traje verde e branco, SOL no peito (marca), cachecol vermelho | garota = maria-chiquinha verde-água, laranja
CHARS.update({
    "garoto_sempoder_c": dict(skin="#f0d2b8", hair="#2a3a8a", hair_style="messy", shirt="#f2c94c", shirt2="#d8ae34", pants="#3a3a4a", shoes="#e5383b",
                              armband=False, helmet=False, cap=None, age="adult", build="slim", label="o garoto sem poder (nosso, moletom amarelo, tênis vermelho)"),
    "colega_explosivo_c": dict(skin="#e8c0a0", hair="#8a1e2a", hair_style="spiky", shirt="#6a3aa8", shirt2="#552e8a", pants="#2a2a3a", shoes="#141418",
                               armband=False, helmet=False, cap=None, age="adult", label="o colega explosivo (nosso, cabelo vinho espetado, jaqueta roxa)"),
    "heroi_sorridente_c": dict(skin="#e8c4a4", hair="#e8e8ec", hair_style="buzz", shirt="#1e9a6a", shirt2="#f8f4ec", pants="#1e7a5a", shoes="#f8f4ec",
                               armband=False, helmet=False, cap=None, age="adult", build="wide", emblema="#ffd23a", scarf="#e5383b", label="o herói sorridente (nosso, verde e branco, sol no peito)"),
    "garota_c": dict(skin="#f4d8c0", hair="#2ad0b0", hair_style="pigtails", shirt="#ff8a1e", shirt2="#e0721a", pants="#3a3a5a", shoes="#f8f4ec",
                     armband=False, helmet=False, cap=None, age="adult", build="slim", label="a garota (nossa, maria-chiquinha verde-água)"),
})

# 31/12 tarde — Filme em Minutos (filme do gigante que junta as seis pedras — versão NOSSA, "descubra qual é"):
# gigante = titan_c (mesma ficha do vídeo de 21/12) | filha adotiva = pele azul-petróleo, cabelo preto curto, roupa creme, FAIXA dourada (marca)
# feiticeiro = cabelo grisalho de lado, cavanhaque, túnica azul-escura com CACHECOL vinho (marca) | androide = pele coral-prata careca, roupa verde-musgo, EMBLEMA amarelo na testa/peito
# namorada = cabelo ruivo-escuro ondulado, jaqueta preta e vermelha | deus do trovão = barba, cabelo branco longo, armadura azul, HEADBAND prata (marca)
# garoto mais novo = cabelo castanho bagunçado, moletom vermelho e azul, FONES (marca)
CHARS.update({
    "filha_adotiva_c": dict(skin="#6aa8a8", hair="#1e1a24", hair_style="bob", shirt="#ece2c8", shirt2="#d8cca8", pants="#3a3448", shoes="#2a2230",
                            armband=False, helmet=False, cap="headband", cap_c="#f2c94c", age="adult", build="slim", label="a filha adotiva (nossa, faixa dourada)"),
    "feiticeiro_c": dict(skin="#efc6a2", hair="#6a6a72", hair_style="side", shirt="#1e2a5a", shirt2="#16204a", pants="#1e2a5a", shoes="#141418",
                         armband=False, helmet=False, cap=None, age="adult", beard=True, scarf="#8a1e3a", label="o feiticeiro (nosso, cachecol vinho)"),
    "androide_c": dict(skin="#e89a8a", hair="#e89a8a", hair_style="bald", shirt="#4a6a3a", shirt2="#3a582e", pants="#3a582e", shoes="#2a2a2a",
                       armband=False, helmet=False, cap=None, age="adult", emblema="#ffd23a", label="o androide (nosso, pedra amarela)"),
    "namorada_c": dict(skin="#f2d4bc", hair="#7a2a1e", hair_style="waves", shirt="#1e1e24", shirt2="#b8323a", pants="#2a2a34", shoes="#141418",
                       armband=False, helmet=False, cap=None, age="adult", label="a namorada (nossa, jaqueta preta e vermelha)"),
    "trovao_c": dict(skin="#efc6a2", hair="#f4f0e4", hair_style="long", shirt="#2a4a8a", shirt2="#d8dce4", pants="#1e2a4a", shoes="#3a2a20",
                     armband=False, helmet=False, cap="headband", cap_c="#b8c0cc", age="adult", build="wide", beard=True, label="o deus do trovão (nosso, cabelo branco)"),
    "garoto_time_c": dict(skin="#f2d0b4", hair="#5a3a22", hair_style="messy", shirt="#c8323a", shirt2="#2a4a9a", pants="#2a4a9a", shoes="#141418",
                          armband=False, helmet=False, cap=None, age="adult", build="slim", headphones=True, label="o garoto mais novo (nosso, fones)"),
})

# 31/12 tarde — Studio Anime Flash (jogo onde quem morre morre de verdade — versão NOSSA, "descubra qual é"):
# garoto solitário = cabelo azul-marinho espetado, casaco cinza-chumbo, CACHECOL verde-água (marca)
# guerreira veloz = cabelo azul-violeta longo, roupa verde-menta e branca, HEADBAND dourada (marca)
# líder da guilda = cabelo prata curto, armadura bronze e azul-petróleo, bigode (marca: EMBLEMA de escudo laranja)
CHARS.update({
    "jogador_solo_c": dict(skin="#f0d2b8", hair="#1e2a5a", hair_style="spiky", shirt="#3a3e48", shirt2="#2e323a", pants="#2a2c34", shoes="#141418",
                           armband=False, helmet=False, cap=None, age="adult", build="slim", scarf="#2ad0b0", label="o jogador solitário (nosso, cachecol verde-água)"),
    "guerreira_c": dict(skin="#f4d8c0", hair="#5a4ab8", hair_style="long", shirt="#7ad8b0", shirt2="#f8f4ec", pants=None, dress="#7ad8b0", shoes="#f8f4ec",
                        armband=False, helmet=False, cap="headband", cap_c="#f2c94c", age="adult", build="slim", label="a guerreira veloz (nossa, faixa dourada)"),
    "lider_guilda_c": dict(skin="#ecc8aa", hair="#c8ccd4", hair_style="short", shirt="#b8863a", shirt2="#1e6a6a", pants="#1e4a4a", shoes="#2a2018",
                           armband=False, helmet=False, cap=None, age="adult", build="wide", mustache=True, emblema="#ff8a1e", label="o líder da guilda (nosso, escudo laranja)"),
})

# 31/12 tarde — ImaginaSó (raios na virada): salva-vidas = cabelo cacheado, regata vermelha, boné amarelo
CHARS.update({
    "salva_vidas_c": dict(skin="#b07a52", hair="#1e1410", hair_style="curly", shirt="#e5383b", shirt2="#c82a2e", pants="#f2c94c", shoes="#e8d8b0",
                          armband=False, helmet=False, cap="bone", cap_c="#f2c94c", age="adult", label="o salva-vidas (nosso)"),
})

# 01/01 manhã — Studio Anime Flash (reino onde todo mundo tem magia, menos ele — versão NOSSA, "descubra qual é"):
# garoto sem magia = cabelo castanho-avermelhado espetado, regata verde-oliva, FAIXA LARANJA na testa (marca)
# amigo gênio = cabelo loiro-claro com franja, capa azul-marinho, CACHECOL DOURADO (marca)
# ladrão = careca de bigode, casaco roxo-escuro, óculos escuros | capitão = ruivo de barba, jaqueta marrom, EMBLEMA laranja
# adversário nobre = cabelo lilás, roupa branca e dourada, fone (marca: nariz empinado, expressão convencido)
CHARS.update({
    "garoto_semmagia_c": dict(skin="#f0d0b0", hair="#8a3a22", hair_style="spiky", shirt="#5a6a2a", shirt2="#4a5a22", pants="#2a2a34", shoes="#5a3a22",
                              armband=False, helmet=False, cap="headband", cap_c="#ff8a1e", age="adult", build="slim", label="o garoto sem magia (nosso, faixa laranja)"),
    "amigo_genio_c": dict(skin="#f4dcc4", hair="#f0e0a0", hair_style="fringe", shirt="#1e2a5a", shirt2="#2a3a7a", pants="#1e1e2a", shoes="#141418",
                          armband=False, helmet=False, cap=None, age="adult", build="slim", scarf="#f2c94c", label="o amigo gênio (nosso, cachecol dourado)"),
    "ladrao_c": dict(skin="#d8a882", hair="#3a2a22", hair_style="bald", shirt="#3a1e4a", shirt2="#2a1438", pants="#1e1e24", shoes="#141418",
                     armband=False, helmet=False, cap=None, age="adult", build="wide", mustache=True, sunglasses=True, label="o ladrão (nosso, casaco roxo)"),
    "capitao_c": dict(skin="#e8bc98", hair="#c8481e", hair_style="messy", shirt="#6a4a2e", shirt2="#4a3420", pants="#2a2a30", shoes="#141418",
                      armband=False, helmet=False, cap=None, age="adult", build="wide", beard=True, emblema="#ff8a1e", label="o capitão (nosso, ruivo, emblema laranja)"),
    "nobre_c": dict(skin="#f4dcc8", hair="#b07ad8", hair_style="short", shirt="#f8f4ec", shirt2="#f2c94c", pants="#f8f4ec", shoes="#c8a23a",
                    armband=False, helmet=False, cap=None, age="adult", build="slim", label="o nobre (nosso, branco e dourado)"),
})

# 01/01 manhã — Filme em Minutos (ilha dos vikings que caçam dragões — versão NOSSA, "descubra qual é"):
# filho do chefe = cabelo loiro-palha bagunçado, túnica verde-musgo, colete de couro, ÓCULOS DE INVENTOR (marca)
# chefe = enorme, cabelo e barba pretos, casaco cinza de pele, EMBLEMA verde no peito (marca)
# vikings = marcão e seu_tonho de capacete | guerreira = cabelo castanho em tranças, azul-petróleo, faixa vermelha
CHARS.update({
    "filho_chefe_c": dict(skin="#f2d4b8", hair="#d8b86a", hair_style="messy", shirt="#5a7a3a", shirt2="#7a5232", pants="#4a3a2a", shoes="#5a3a22",
                          armband=False, helmet=False, cap=None, age="adult", build="slim", glasses=True, freckles=True, label="o filho do chefe (nosso, óculos de inventor)"),
    "chefe_viking_c": dict(skin="#e8bc98", hair="#1e1a1e", hair_style="long", shirt="#7a7a82", shirt2="#5a4a3a", pants="#3a2e24", shoes="#2a2018",
                           armband=False, helmet=False, cap=None, age="adult", build="wide", beard=True, emblema="#2ad07a", label="o chefe (nosso, barba preta, emblema verde)"),
    "viking_c": dict(skin="#e0b48e", hair="#c8a23a", hair_style="long", shirt="#8a4a2a", shirt2="#6a3a22", pants="#3a3a3a", shoes="#2a2018",
                     armband=False, helmet=False, cap=None, age="adult", build="wide", beard=True, label="viking (nosso, loiro de barba)"),
    "guerreira_viking_c": dict(skin="#f0d0b4", hair="#5a3a22", hair_style="braids", shirt="#1e6a7a", shirt2="#15505c", pants="#3a2e24", shoes="#2a2018",
                               armband=False, helmet=False, cap="headband", cap_c="#e5383b", age="adult", build="slim", label="a guerreira (nossa, tranças)"),
})

# 01/01 manhã — ImaginaSó (tornado em Curitiba): meteorologista = cabelo preto curto, capa de chuva AMARELA
CHARS.update({
    "meteorologista_c": dict(skin="#c89068", hair="#141014", hair_style="short", shirt="#ffd23a", shirt2="#e8b82a", pants="#2a3a5a", shoes="#141418",
                             armband=False, helmet=False, cap=None, age="adult", glasses=True, label="a meteorologista (nossa, capa amarela)"),
})

# 01/01 tarde — Filme em Minutos (menina da ilha que adota um bichinho do espaço — versão NOSSA, "descubra qual é"):
# menina = cabelo castanho em MARIAS-CHIQUINHAS com FLOR AMARELA (marca), vestido verde-água | irmã = cabelo preto
# cacheado, regata coral, FAIXA turquesa (marca) | assistente social = terno cinza, óculos, gravata vinho (marca)
CHARS.update({
    "menina_ilha_c": dict(skin="#c8906a", hair="#5a3a22", hair_style="pigtails", shirt="#2ad0b0", shirt2="#1eb096", pants=None, dress="#2ad0b0", shoes="#f4e0a8",
                          armband=False, helmet=False, cap=None, age="kid", flowers="#ffd23a", label="a menina (nossa, flor amarela)"),
    "irma_ilha_c": dict(skin="#b8805a", hair="#141014", hair_style="long_curly", shirt="#ff7a5a", shirt2="#e85a3a", pants="#2a3a5a", shoes="#f4e0a8",
                        armband=False, helmet=False, cap="headband", cap_c="#2ad0b0", age="adult", build="slim", label="a irmã mais velha (nossa, faixa turquesa)"),
    "assistente_c": dict(skin="#e8c4a4", hair="#3a2a22", hair_style="side", shirt="#7a7a84", shirt2="#5a5a64", pants="#5a5a64", shoes="#141418",
                         armband=False, helmet=False, cap=None, age="adult", build="wide", glasses=True, tie="#8a1e3a", label="a assistente social (nosso, terno cinza)"),
})

# 01/01 tarde — ImaginaSó (gafanhotos no Sul): agrônoma = cabelo preto cacheado, camisa verde-limão, BONÉ amarelo (marca)
CHARS.update({
    "agronoma_c": dict(skin="#a86a48", hair="#141014", hair_style="curly", shirt="#8ad03a", shirt2="#6ab02a", pants="#4a5a7a", shoes="#5a3a26",
                       armband=False, helmet=False, cap="bone", cap_c="#ffd23a", age="adult", label="a agrônoma (nossa, boné amarelo)"),
})

# 01/01 tarde — Studio Anime Flash (o baixinho que quer voar no vôlei — versão NOSSA, "descubra qual é"):
# baixinho = cabelo castanho-claro bagunçado, uniforme VINHO, MUNHEQUEIRA AMARELA (marca: faixa amarela na testa), bem menor
# rei da quadra = alto, cabelo azul-petróleo com undercut, uniforme vinho, EMBLEMA de coroa dourada (marca), cara fechada
# capitão do time = careca de barba curta, uniforme vinho, braçadeira branca | colegas antigos = leo, caio, gui
CHARS.update({
    "baixinho_c": dict(skin="#f2d0b0", hair="#c8904a", hair_style="messy", shirt="#8a1e3a", shirt2="#6a1428", pants="#141418", shoes="#f4f0e8",
                       armband=False, helmet=False, cap="headband", cap_c="#ffd23a", age="adult", build="slim", label="o baixinho (nosso, faixa amarela)"),
    "rei_quadra_c": dict(skin="#f4dcc4", hair="#1e5a6a", hair_style="undercut", shirt="#8a1e3a", shirt2="#6a1428", pants="#141418", shoes="#f4f0e8",
                         armband=False, helmet=False, cap=None, age="adult", emblema="#f2c94c", label="o rei da quadra (nosso, emblema dourado)"),
    "capitao_volei_c": dict(skin="#c89068", hair="#141014", hair_style="bald", shirt="#8a1e3a", shirt2="#6a1428", pants="#141418", shoes="#f4f0e8",
                            armband="#f8f4ec", helmet=False, cap=None, age="adult", build="wide", beard=True, label="o capitão (nosso, braçadeira branca)"),
})
CHARS.update({"baixinho_kid_c": dict(CHARS["baixinho_c"], age="kid", shirt="#f2c94c", shirt2="#d8ae34", pants="#2a3a5a", label="o baixinho criança (nosso, faixa amarela)")})

# 02/01 manhã — Studio Anime Flash (a menina que a escola evita — versão NOSSA, "descubra qual é"):
# menina = cabelo preto bem comprido, pele clara, uniforme azul-marinho, BROCHE BRANCO (marca) | garoto = castanho bagunçado, CACHECOL LARANJA (marca)
# a brava = cabelo verde-escuro de franja, BRAÇADEIRA VERMELHA (marca) | a vaidosa = cabelo lilás ondulado, BRINCOS (marca)
CHARS.update({
    "menina_sombra_c": dict(skin="#f6e6da", hair="#141018", hair_style="long", shirt="#2a3454", shirt2="#20283f", pants=None, dress="#3a4462", shoes="#2a1e1a",
                            armband=False, helmet=False, cap=None, age="adult", build="slim", emblema="#f8f4ec", label="a menina que todos evitam"),
    "garoto_sol_c": dict(skin="#efc6a2", hair="#6a3a1e", hair_style="messy", shirt="#2a3454", shirt2="#20283f", pants="#262a3a", shoes="#3a2a20",
                         armband=False, helmet=False, cap=None, age="adult", scarf="#ff8a1e", label="o garoto mais popular"),
    "amiga_brava_c": dict(skin="#e8bc96", hair="#1e4a44", hair_style="fringe", shirt="#2a3454", shirt2="#20283f", pants=None, dress="#3a4462", shoes="#2a1e1a",
                          armband="#e5383b", helmet=False, cap=None, age="adult", build="wide", label="a brava"),
    "amiga_vaidosa_c": dict(skin="#f2d0b6", hair="#9a6ad8", hair_style="waves", shirt="#2a3454", shirt2="#20283f", pants=None, dress="#3a4462", shoes="#2a1e1a",
                            armband=False, helmet=False, cap=None, age="adult", earrings=True, label="a vaidosa"),
})

# 02/01 manhã — Filme em Minutos (a arena — versão NOSSA, "descubra qual é"):
# garoto = cabelo castanho-claro de lado, sardas, jaqueta verde-oliva, LENÇO MOSTARDA (marca) | rival = cabelo preto preso, roupa vinho, BRAÇADEIRA DOURADA (marca)
# amiga = cabelo cobre em tranças, camisa verde-clara, brincos | namorada = cabelo preto cacheado, vestido rosa com flores | presidente = cabelo branco, terno grafite, BROCHE BRANCO
CHARS.update({
    "tributo_c": dict(skin="#efc6a2", hair="#8a5a2a", hair_style="side", shirt="#5a6a44", shirt2="#4a5836", pants="#3a3430", shoes="#3a2a20",
                      armband=False, helmet=False, cap=None, age="adult", build="slim", freckles=True, scarf="#e0b040", label="o garoto do sorteio"),
    "rival_machado_c": dict(skin="#d9a27c", hair="#141014", hair_style="pony", shirt="#7a1e2a", shirt2="#5e1620", pants="#2a2228", shoes="#1e1418",
                            armband=False, emblema="#f2c94c", helmet=False, cap=None, age="adult", build="wide", label="a rival"),
    "amiga_arena_c": dict(skin="#f2d8c0", hair="#c8703a", hair_style="braids", shirt="#8ab07a", shirt2="#72985e", pants="#4a4038", shoes="#3a2a20",
                          armband=False, helmet=False, cap=None, age="adult", earrings=True, label="a amiga"),
    "namorada_c": dict(skin="#c98a62", hair="#1e1410", hair_style="long_curly", shirt="#e07aa0", shirt2="#c8628a", pants=None, dress="#e07aa0", shoes="#5a3a26",
                       armband=False, helmet=False, cap=None, age="adult", flowers=True, label="a namorada"),
    "presidente_c": dict(skin="#efd6c4", hair="#ece8e0", hair_style="short", shirt="#3a3a44", shirt2="#2a2a32", pants="#2a2a32", shoes="#141418",
                         armband=False, helmet=False, cap=None, age="adult", emblema="#f8f4ec", tie="#8a1e2a", label="o presidente"),
})
CHARS.update({"mentor_c": dict(CHARS["tributo_c"], hair="#6a4a2a", beard=True, beard_c="#5a3a22", stubble=True, build=None, label="anos depois")})

# 02/01 manhã — ImaginaSó (duas semanas sem internet no celular): "você" = cabelo crespo preto, moletom laranja, BRINCOS dourados (marca)
CHARS.update({
    "voce_celular_c": dict(skin="#8a5a3a", hair="#1e1410", hair_style="afro", shirt="#ff8a3a", shirt2="#e0702a", pants="#2a3a5a", shoes="#f4f0e8",
                           armband=False, helmet=False, cap=None, age="adult", earrings=True, label="você"),
})
CHARS.update({"voce_kid_c": dict(CHARS["voce_celular_c"], age="kid", label="você, dez anos antes")})

# 02/01 tarde — Studio Anime Flash (o labirinto do dragão — versão NOSSA, "descubra qual é"):
# irmão = cabelo castanho-escuro bagunçado, armadura azul-petróleo, BRAÇADEIRA DOURADA (marca) | irmã = cabelo ruivo-escuro em tranças, túnica verde, FLOR NO CABELO (marca)
# maga = cabelo lavanda em maria-chiquinha, túnica laranja, BRINCOS (marca, + cajado) | anão = careca, barba ruiva, roupa marrom, BARBA (marca, + panela)
CHARS.update({
    "irmao_cav_c": dict(skin="#e8c0a0", hair="#4a2e1e", hair_style="messy", shirt="#3a7a8a", shirt2="#2e6270", pants="#2a2a34", shoes="#3a2a20",
                        armband="#f2c94c", helmet=False, cap=None, age="adult", label="o irmão"),
    "irma_maga_c": dict(skin="#f2d8c0", hair="#a0402a", hair_style="braids", shirt="#4a8a5a", shirt2="#3a7048", pants=None, dress="#4a8a5a", shoes="#3a2a20",
                        armband=False, helmet=False, cap=None, age="adult", flowers=True, label="a irmã"),
    "maga_elfa_c": dict(skin="#f6e0d0", hair="#c8b8e8", hair_style="pigtails", shirt="#e07a2a", shirt2="#c8621e", pants=None, dress="#e07a2a", shoes="#5a3a26",
                        armband=False, helmet=False, cap=None, age="adult", build="slim", earrings=True, label="a maga elfa"),
    "anao_coz_c": dict(skin="#d9a27c", hair="#b84a2a", hair_style="bald", shirt="#6a5a3a", shirt2="#54462c", pants="#3a3026", shoes="#2a1e14",
                       armband=False, helmet=False, cap=None, age="adult", build="wide", beard=True, beard_c="#c8582a", label="o anão cozinheiro"),
})

# 02/01 tarde — Filme em Minutos (os brinquedos no lixão — versão NOSSA): o dono (adulto jovem) usa "theo"; a menina = cabelo preto em maria-chiquinha, vestido amarelo com SARDAS (marca)
CHARS.update({
    "menina_caixa_c": dict(skin="#c98a62", hair="#1e1410", hair_style="pigtails", shirt="#f2c24a", shirt2="#d8a42a", pants=None, dress="#f2c24a", shoes="#e5484d",
                           armband=False, helmet=False, cap=None, age="kid", freckles=True, label="a menina"),
})
