#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BRAVIESTALE — generador de placeholders para pruebas

Uso:
    python crear_placeholders_ui_enemigos.py /ruta/a/la/carpeta/game
o, desde la raíz del proyecto:
    python crear_placeholders_ui_enemigos.py .

Requiere:
    pip install pillow

El script:
- escanea los .rpy;
- crea SOLO recursos PNG que falten;
- NO sobrescribe arte existente;
- crea UI temporal, flechas, mochila, enemigos y variantes de sprites faltantes;
- deja PLACEHOLDERS_GENERADOS.txt con el informe.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("ERROR: Pillow no está instalado.")
    print("Instálalo con: pip install pillow")
    raise SystemExit(1)

CANVAS_UI = (1920, 1080)
SPRITE_SIZE = (600, 1000)

KNOWN_ENEMY_FILES = {
    "alraune1.webp": ("ALRAUNE", "planta"),
    "goblin1.webp": ("GOBLIN", "goblin"),
    "goblin_arquero1.webp": ("GOBLIN ARQUERO", "goblin"),
    "lobo_salvaje1.webp": ("LOBO SALVAJE", "bestia"),
    "troll1.webp": ("TROLL", "troll"),
}

ENEMY_KEYWORDS = (
    "goblin", "troll", "lobo", "loba", "alraune", "jefe", "boss",
    "quimera", "zombi", "cuervo", "monstruo", "bestia", "enemigo",
)

ACCENT = (190, 157, 89, 255)
DANGER = (150, 62, 56, 255)
LIGHT = (242, 239, 230, 255)
MUTED = (155, 158, 166, 255)
PARCHMENT = (226, 214, 185, 255)


def font(size: int, bold: bool = False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for p in candidates:
        try:
            if Path(p).exists():
                return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()


def fit_text(draw, text, max_width, start=48, minimum=16):
    size = start
    while size > minimum:
        f = font(size, True)
        box = draw.textbbox((0, 0), text, font=f)
        if box[2] - box[0] <= max_width:
            return f
        size -= 2
    return font(minimum, True)


def ensure_parent(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)


def save_if_missing(path: Path, image: Image.Image, made: list[Path]):
    if path.exists():
        return False
    ensure_parent(path)
    image.save(path)
    made.append(path)
    return True


def silhouette(draw, cx, top, scale=1.0):
    head_r = int(54 * scale)
    body_w = int(140 * scale)
    body_h = int(290 * scale)
    leg_w = int(48 * scale)
    leg_h = int(240 * scale)
    arm_w = int(42 * scale)
    arm_h = int(260 * scale)

    draw.ellipse(
        (cx-head_r, top, cx+head_r, top+head_r*2),
        fill=(105,108,117,255),
        outline=(235,230,215,255),
        width=4,
    )
    y = top + head_r*2 + 15
    draw.rounded_rectangle(
        (cx-body_w//2, y, cx+body_w//2, y+body_h),
        radius=35, fill=(91,94,104,255),
        outline=(235,230,215,255), width=4,
    )
    draw.rounded_rectangle(
        (cx-body_w//2-arm_w, y+20, cx-body_w//2, y+arm_h),
        radius=20, fill=(91,94,104,255),
    )
    draw.rounded_rectangle(
        (cx+body_w//2, y+20, cx+body_w//2+arm_w, y+arm_h),
        radius=20, fill=(91,94,104,255),
    )
    ly = y + body_h - 10
    draw.rounded_rectangle(
        (cx-leg_w-15, ly, cx-15, ly+leg_h),
        radius=18, fill=(82,85,94,255),
    )
    draw.rounded_rectangle(
        (cx+15, ly, cx+leg_w+15, ly+leg_h),
        radius=18, fill=(82,85,94,255),
    )


def enemy_placeholder(label: str, kind="enemigo"):
    im = Image.new("RGBA", SPRITE_SIZE, (0,0,0,0))
    d = ImageDraw.Draw(im)
    d.ellipse((70,120,530,840), fill=(112,37,39,80))
    silhouette(d, 300, 135, 1.05)
    d.ellipse((261,200,278,215), fill=DANGER)
    d.ellipse((322,200,339,215), fill=DANGER)
    d.rounded_rectangle(
        (32,790,568,970), radius=22,
        fill=(22,22,26,235), outline=DANGER, width=5
    )
    d.text((300,820), "PLACEHOLDER ENEMIGO", anchor="ma",
           font=font(28,True), fill=(238,184,177,255))
    f = fit_text(d, label.upper(), 490, 46)
    d.text((300,870), label.upper(), anchor="ma", font=f, fill=LIGHT)
    d.text((300,925), kind.upper(), anchor="ma", font=font(20), fill=MUTED)
    return im


def generic_sprite_placeholder(label: str):
    im = Image.new("RGBA", SPRITE_SIZE, (0,0,0,0))
    d = ImageDraw.Draw(im)
    d.ellipse((82,130,518,840), fill=(72,81,101,70))
    silhouette(d, 300, 135, 1.02)
    d.rounded_rectangle(
        (35,805,565,970), radius=20,
        fill=(24,27,34,235), outline=ACCENT, width=4
    )
    d.text((300,830), "SPRITE TEMPORAL", anchor="ma",
           font=font(26,True), fill=(221,198,141,255))
    f = fit_text(d, label.replace("_"," ").upper(), 490, 42)
    d.text((300,882), label.replace("_"," ").upper(), anchor="ma", font=f, fill=LIGHT)
    d.text((300,933), "NO ES ARTE FINAL", anchor="ma",
           font=font(18), fill=MUTED)
    return im


def make_textbox(size=(1920,185)):
    w,h = size
    im = Image.new("RGBA", size, (0,0,0,0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(
        (6,6,w-6,h-6), radius=28,
        fill=(20,22,26,222), outline=(179,152,96,220), width=3
    )
    d.line((45,22,w-45,22), fill=(212,192,145,120), width=2)
    return im


def make_namebox(size=(360,64)):
    w,h=size
    im=Image.new("RGBA", size, (0,0,0,0))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle(
        (4,4,w-4,h-4), radius=16,
        fill=(32,34,39,235), outline=ACCENT, width=3
    )
    return im


def make_confirm(size=CANVAS_UI):
    w,h=size
    im=Image.new("RGBA", size, (0,0,0,135))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle(
        (500,275,1420,805), radius=30,
        fill=(28,29,33,235), outline=ACCENT, width=4
    )
    d.text((960,490), "PLACEHOLDER UI", anchor="mm",
           font=font(52,True), fill=LIGHT)
    d.text((960,560), "Confirmación", anchor="mm",
           font=font(30), fill=MUTED)
    return im


def make_main_menu(size=CANVAS_UI):
    w,h=size
    im=Image.new("RGBA", size, (34,43,43,255))
    d=ImageDraw.Draw(im)
    for y in range(h):
        t=y/max(1,h-1)
        r=int(52*(1-t)+19*t)
        g=int(69*(1-t)+24*t)
        b=int(65*(1-t)+31*t)
        d.line((0,y,w,y), fill=(r,g,b,255))
    d.rectangle((40,40,w-40,h-40), outline=(198,172,111,180), width=3)
    d.rectangle((55,55,w-55,h-55), outline=(198,172,111,80), width=1)
    d.text((w//2,340), "BRAVIESTALE", anchor="mm",
           font=font(86,True), fill=(236,225,198,255))
    d.text((w//2,435), "PLACEHOLDER — MENÚ PRINCIPAL", anchor="mm",
           font=font(28), fill=(202,180,125,255))
    d.text((w//2,505), "Arte final pendiente", anchor="mm",
           font=font(22), fill=MUTED)
    return im


def arrow_icon(direction: str, state="idle", size=(128,128)):
    im=Image.new("RGBA", size, (0,0,0,0))
    alpha={"idle":210,"hover":255,"locked":100}.get(state,210)
    col=(221,197,139,alpha)
    dark=(24,27,31,min(220,alpha))

    temp=Image.new("RGBA", size, (0,0,0,0))
    td=ImageDraw.Draw(temp)
    pts=[(64,12),(108,60),(80,60),(80,112),(48,112),(48,60),(20,60)]
    td.polygon(pts, fill=col, outline=dark)

    angle_map={
        "norte":0,"n":0,
        "noreste":45,"ne":45,
        "este":90,"e":90,
        "sureste":135,"se":135,
        "sur":180,"s":180,
        "suroeste":225,"so":225,"sw":225,
        "oeste":270,"o":270,"w":270,
        "noroeste":315,"no":315,"nw":315,
    }
    angle=angle_map.get(direction.lower(),0)
    temp=temp.rotate(-angle, resample=Image.Resampling.BICUBIC, expand=False)
    im.alpha_composite(temp)
    return im


def mochila_icon(size=(512,512)):
    im=Image.new("RGBA", size, (0,0,0,0))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle(
        (125,105,387,445), radius=70,
        fill=(105,71,45,255), outline=(210,176,113,255), width=8
    )
    d.arc((155,25,357,210),195,345,fill=(210,176,113,255),width=18)
    d.rounded_rectangle(
        (165,245,347,390), radius=35,
        fill=(82,55,38,255), outline=(205,169,105,255), width=6
    )
    d.line((160,175,352,175), fill=(206,169,106,255), width=9)
    d.text((256,318), "TEST", anchor="mm", font=font(42,True), fill=PARCHMENT)
    return im


PNG_LITERAL_RE = re.compile(r"[\"']([^\"']+\.webp)[\"']", re.IGNORECASE)


def scan_png_refs(root: Path):
    refs=set()
    for p in root.rglob("*.rpy"):
        try:
            text=p.read_text(encoding="utf-8",errors="ignore")
        except Exception:
            continue
        refs.update(m.group(1).replace("\\","/") for m in PNG_LITERAL_RE.finditer(text))
    return refs


def is_enemy_path(rel: str):
    name=Path(rel).name.lower()
    if name in KNOWN_ENEMY_FILES:
        return True
    return any(k in name for k in ENEMY_KEYWORDS)


def create_ui(root: Path, made: list[Path]):
    save_if_missing(root/"gui/textbox.webp", make_textbox(), made)
    save_if_missing(root/"gui/namebox.webp", make_namebox(), made)
    save_if_missing(root/"gui/main_menu.webp", make_main_menu(), made)
    save_if_missing(root/"gui/overlay/confirm.webp", make_confirm(), made)
    save_if_missing(root/"images/ui/mochila.webp", mochila_icon(), made)

    dirs=["norte","sur","este","oeste","noreste","noroeste","sureste","suroeste"]
    for direction in dirs:
        for state in ("idle","hover","locked"):
            suffix="" if state=="idle" else "_"+state
            path=root/f"images/ui/nodos/flecha_{direction}{suffix}.webp"
            save_if_missing(path, arrow_icon(direction,state), made)

    for alias,direction in {"n":"norte","s":"sur","e":"este","o":"oeste"}.items():
        path=root/f"images/ui/flecha_{alias}.webp"
        save_if_missing(path, arrow_icon(direction,"idle"), made)


def create_missing_sprite_refs(root: Path, refs, made: list[Path]):
    for rel in sorted(refs):
        norm=rel.replace("\\","/")
        if not norm.lower().startswith("images/sprites/"):
            continue
        path=root/norm
        if path.exists():
            continue

        filename=path.name.lower()
        stem=path.stem
        if filename in KNOWN_ENEMY_FILES:
            label,kind=KNOWN_ENEMY_FILES[filename]
            img=enemy_placeholder(label,kind)
        elif is_enemy_path(norm):
            img=enemy_placeholder(stem,"enemigo")
        else:
            img=generic_sprite_placeholder(stem)

        save_if_missing(path,img,made)


def create_report(root: Path, made: list[Path], refs):
    report=root/"PLACEHOLDERS_GENERADOS.txt"
    lines=[
        "BRAVIESTALE — PLACEHOLDERS GENERADOS",
        "="*44,
        "",
        "No sustituyen arte final.",
        "El script NO sobrescribe archivos existentes.",
        "",
        f"PNG literales detectados en .rpy: {len(refs)}",
        f"Archivos nuevos creados: {len(made)}",
        "",
        "ARCHIVOS CREADOS:",
    ]
    if made:
        for p in made:
            lines.append(" - "+str(p.relative_to(root)).replace("\\","/"))
    else:
        lines.append(" - Ninguno. Los recursos ya existían.")
    report.write_text("\n".join(lines)+"\n",encoding="utf-8")


def main():
    ap=argparse.ArgumentParser(
        description="Genera placeholders para probar Braviestale sin sobrescribir arte real."
    )
    ap.add_argument(
        "game_dir", nargs="?", default=".",
        help="Carpeta que contiene los .rpy (por defecto: directorio actual)."
    )
    args=ap.parse_args()
    root=Path(args.game_dir).expanduser().resolve()

    if not root.exists():
        print(f"ERROR: no existe: {root}")
        raise SystemExit(2)

    if not list(root.rglob("*.rpy")):
        print(f"ERROR: no encontré .rpy dentro de: {root}")
        raise SystemExit(3)

    made=[]
    refs=scan_png_refs(root)
    create_ui(root,made)
    create_missing_sprite_refs(root,refs,made)
    create_report(root,made,refs)

    print("\nBRAVIESTALE — placeholders listos")
    print("--------------------------------")
    print(f"Proyecto: {root}")
    print(f"Referencias PNG encontradas: {len(refs)}")
    print(f"Archivos creados: {len(made)}")
    print("No se sobrescribió ningún archivo existente.")
    print("Informe: PLACEHOLDERS_GENERADOS.txt")


if __name__=="__main__":
    main()
