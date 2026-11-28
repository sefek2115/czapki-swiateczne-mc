"""Generuje modele 3D, tekstury, definicje itemów, receptury i pliki językowe dla czapek.
Uruchom: python3 tools/generate_hats.py   (wymaga: pip install pillow)"""
import json, os, random
from PIL import Image

MOD = "christmashats"
ROOT = "src/main"
ASSETS = f"{ROOT}/resources/assets/{MOD}"
DATA = f"{ROOT}/resources/data/{MOD}/recipe"

# Współrzędne w "przestrzeni głowy": głowa gracza to sześcian 4..12 w każdej osi (środek = 8,8,8).
# (nazwa, from, to, kafelek)   kafelek: "body" = materiał czapki, "fur" = futerko/pompon
BOXES = [
    ("brim",   [3.0, 10.5, 3.0],  [13.0, 13.5, 13.0], "fur"),
    ("r1",     [3.5, 13.4, 3.5],  [12.5, 15.5, 12.5], "body"),
    ("r2",     [3.5, 15.5, 4.0],  [11.5, 17.5, 12.0], "body"),
    ("r3",     [3.0, 17.5, 4.5],  [10.0, 19.5, 11.5], "body"),
    ("r4",     [1.5, 18.0, 5.0],  [7.0, 20.5, 11.0],  "body"),
    ("r5",     [-0.5, 15.5, 5.5], [3.5, 19.0, 10.5],  "body"),
    ("r6",     [-2.0, 12.5, 6.0], [1.5, 16.0, 10.0],  "body"),
    ("pompom", [-3.7, 9.4, 5.8],  [0.7, 13.8, 10.2],  "fur"),
]

HATS = {
    # id: (nazwa EN, nazwa PL, kolor czapki, kolor futerka, receptura)
    "santa_hat": ("Santa Hat", "Czapka Mikołaja", (178, 12, 24), (236, 236, 236),
                  {"R": "minecraft:red_wool", "W": "minecraft:white_wool"}, [" R ", "RRR", "WWW"]),
    "elf_hat":   ("Elf Hat", "Czapka Elfa", (34, 139, 58), (200, 30, 40),
                  {"G": "minecraft:green_wool", "R": "minecraft:red_wool"}, [" G ", "GGG", "RRR"]),
    "frost_hat": ("Frost Hat", "Mroźna Czapka", (60, 130, 205), (236, 240, 250),
                  {"B": "minecraft:light_blue_wool", "W": "minecraft:white_wool"}, [" B ", "BBB", "WWW"]),
}

def tile(img, ox, base, seed):
    rnd = random.Random(seed)
    for by in range(4):          # 4x4 bloki po 2x2 px => "klockowy" wygląd jak na zdjęciu
        for bx in range(4):
            k = rnd.choice([-22, -12, -6, 0, 0, 6, 12, 18])
            c = tuple(max(0, min(255, v + k)) for v in base) + (255,)
            for y in range(2):
                for x in range(2):
                    img.putpixel((ox + bx * 2 + x, by * 2 + y), c)

def make_model(hid):
    elements = []
    for name, f, t, kind in BOXES:
        u = [0, 0, 8, 8] if kind == "body" else [8, 0, 16, 8]
        faces = {d: {"uv": u, "texture": "#0"} for d in ("north", "east", "south", "west", "up", "down")}
        elements.append({"name": name, "from": f, "to": t, "faces": faces})
    tex = f"{MOD}:item/{hid}"
    return {
        "texture_size": [16, 16],
        "textures": {"0": tex, "particle": tex},
        "elements": elements,
        "display": {
            # head: 1 jednostka modelu = 1 piksel głowy (warstwa głowy skaluje 0.625, więc 1.6)
            "head": {"rotation": [0, 0, 0], "translation": [0, 0, 0], "scale": [1.6, 1.6, 1.6]},
            "gui": {"rotation": [25, 225, 0], "translation": [0, -3.5, 0], "scale": [0.62, 0.62, 0.62]},
            "ground": {"rotation": [0, 0, 0], "translation": [0, -1, 0], "scale": [0.4, 0.4, 0.4]},
            "fixed": {"rotation": [0, 180, 0], "translation": [0, -4, 0], "scale": [0.6, 0.6, 0.6]},
            "thirdperson_righthand": {"rotation": [0, 0, 0], "translation": [0, 2, 1], "scale": [0.45, 0.45, 0.45]},
            "thirdperson_lefthand": {"rotation": [0, 0, 0], "translation": [0, 2, 1], "scale": [0.45, 0.45, 0.45]},
            "firstperson_righthand": {"rotation": [0, 45, 0], "translation": [0, 0, 0], "scale": [0.45, 0.45, 0.45]},
            "firstperson_lefthand": {"rotation": [0, 45, 0], "translation": [0, 0, 0], "scale": [0.45, 0.45, 0.45]},
        },
    }

def write(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

lang_en, lang_pl = {}, {}
for i, (hid, (en, pl, body, fur, key, pattern)) in enumerate(HATS.items()):
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    tile(img, 0, body, 100 + i)
    tile(img, 8, fur, 200 + i)
    os.makedirs(f"{ASSETS}/textures/item", exist_ok=True)
    img.save(f"{ASSETS}/textures/item/{hid}.png", optimize=True)
    write(f"{ASSETS}/models/item/{hid}.json", make_model(hid))
    write(f"{ASSETS}/items/{hid}.json", {"model": {"type": "minecraft:model", "model": f"{MOD}:item/{hid}"}})
    lang_en[f"item.{MOD}.{hid}"] = en
    lang_pl[f"item.{MOD}.{hid}"] = pl
    write(f"{DATA}/{hid}.json", {
        "type": "minecraft:crafting_shaped", "category": "equipment",
        "key": key, "pattern": pattern,
        "result": {"id": f"{MOD}:{hid}", "count": 1},
    })
write(f"{ASSETS}/lang/en_us.json", lang_en)
write(f"{ASSETS}/lang/pl_pl.json", lang_pl)
print("OK")
