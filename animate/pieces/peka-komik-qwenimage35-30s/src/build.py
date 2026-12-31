#!/usr/bin/env python3
"""Komik Peka #12 Qwen-Image-3.5, anime-yellow theme pinned, 2160x3840 30s.
Deterministic PIL render piped to ffmpeg, sequential single encode."""
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

S = 2
W, H = 1080 * S, 1920 * S
FPS, DUR = 24, 30.0
PIECE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND = "/home/hatch/workspace/peka-content/brand"
FONTS = "/home/hatch/workspace/sertiku-poster/fonts"
FB, FX, FS = f"{FONTS}/Poppins-Bold.ttf", f"{FONTS}/Poppins-ExtraBold.ttf", f"{FONTS}/Poppins-SemiBold.ttf"
BLACK, YELLOW, ORANGE, CREAM, WHITE = (17,17,17), (255,208,48), (232,93,0), (255,246,224), (255,255,255)
NAVY, GREEN, PINK = (20,28,64), (61,124,70), (232,67,122)
THEME_NAME = "anime-yellow"
SHORTLINK = "s.peka.ai.id/JKvRzb"

def F(path, size): return ImageFont.truetype(path, int(size * S))
def ease_out_back(x):
    x = max(0.0, min(1.0, x)); c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def pop_scale(t, t0, dur=0.35):
    if t < t0: return 0.0
    return max(0.01, ease_out_back((t - t0) / dur))

def sparkle(d, sx, sy, r, fill=ORANGE):
    sx, sy, r = sx*S, sy*S, r*S
    d.polygon([(sx,sy-r),(sx+r*.22,sy-r*.22),(sx+r,sy),(sx+r*.22,sy+r*.22),
               (sx,sy+r),(sx-r*.22,sy+r*.22),(sx-r,sy),(sx-r*.22,sy-r*.22)], fill=fill)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= maxw * S or not cur: cur = trial
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def bubble_layer(text, x, y, w=520, size=46):
    pad = 40
    tmp = Image.new("RGBA", (10,10)); d = ImageDraw.Draw(tmp)
    lines = wrap(d, text, F(FB, size), w - 2*pad)
    lh = int(size * 1.25); h = lh * len(lines) + 2*pad - 14
    img = Image.new("RGBA", ((w+30)*S, (h+30)*S), (0,0,0,0)); d = ImageDraw.Draw(img)
    d.polygon([((w-90)*S, 16*S), ((w+24)*S, -20*S), ((w-24)*S, 70*S)], fill=WHITE, outline=BLACK, width=6*S)
    d.rounded_rectangle([0,0,w*S,h*S], radius=42*S, fill=WHITE, outline=BLACK, width=6*S)
    yy = (pad-8)*S
    for ln in lines:
        d.text((pad*S, yy), ln, font=F(FB, size), fill=BLACK); yy += lh*S
    return img, (x*S, y*S)

def burst_layer(text, r=150, size=44):
    img = Image.new("RGBA", (2*r*S, 2*r*S), (0,0,0,0)); d = ImageDraw.Draw(img)
    pts = []
    for i in range(24):
        ang = i * math.pi / 12; rad = r if i % 2 == 0 else r*0.78
        pts.append(((r + rad*math.cos(ang))*S, (r + rad*math.sin(ang))*S))
    d.polygon(pts, fill=ORANGE, outline=BLACK, width=6*S)
    lines = wrap(d, text, F(FX, size), r*1.25)
    lh = int(size*1.15); yy = (r - lh*len(lines)/2)*S
    for ln in lines:
        tw = d.textlength(ln, font=F(FX, size))
        d.text(((2*r*S-tw)/2, yy), ln, font=F(FX, size), fill=WHITE); yy += lh*S
    return img

def card_layer(title, rows, w=520, title_size=40, row_size=38, accent=ORANGE):
    pad, lh = 36, int(row_size*1.55)
    h = 96 + lh*len(rows) + 28
    img = Image.new("RGBA", (w*S, h*S), (0,0,0,0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0,0,w*S,h*S], radius=36*S, fill=WHITE, outline=BLACK, width=6*S)
    d.rounded_rectangle([0,0,w*S,84*S], radius=36*S, fill=BLACK)
    d.rectangle([0,48*S,w*S,84*S], fill=BLACK)
    d.text((pad*S, 16*S), title, font=F(FX, title_size), fill=YELLOW)
    yy = 104
    for row in rows:
        d.ellipse([pad*S,(yy+8)*S,(pad+30)*S,(yy+38)*S], fill=GREEN)
        d.text(((pad+7)*S,(yy+6)*S), "v", font=F(FX, 26), fill=WHITE)
        d.text(((pad+48)*S, yy*S), row, font=F(FB, row_size), fill=BLACK)
        yy += lh
    return img

def tile_layer(n, color):
    img = Image.new("RGBA", (96*S, 96*S), (0,0,0,0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0,0,96*S,96*S], radius=18*S, fill=color, outline=BLACK, width=5*S)
    d.ellipse([30*S,18*S,66*S,54*S], fill=WHITE)
    d.polygon([(8*S,88*S),(40*S,52*S),(62*S,74*S),(76*S,60*S),(90*S,88*S)], fill=BLACK)
    d.text((8*S,4*S), str(n), font=F(FX, 26), fill=BLACK)
    return img

def base_canvas():
    img = Image.new("RGB", (W,H), YELLOW); d = ImageDraw.Draw(img)
    for gy in range(36, 1920, 72):
        for gx in range(36, 1080, 72):
            d.ellipse([(gx-5)*S,(gy-5)*S,(gx+5)*S,(gy+5)*S], fill=(242,178,40))
    d.rounded_rectangle([36*S,36*S,(1080-37)*S,(1920-37)*S], radius=44*S, outline=BLACK, width=10*S)
    d.ellipse([540*S,650*S,1520*S,(1920+430)*S], fill=CREAM)
    # pill
    d.rounded_rectangle([70*S,100*S,470*S,182*S], radius=41*S, fill=BLACK)
    pill = "KOMIK PEKA #12"
    tw = d.textlength(pill, font=F(FX, 40))
    d.text(((70+400/2)*S - tw/2, 116*S), pill, font=F(FX, 40), fill=YELLOW)
    # small real logo bottom left
    logo = Image.open(f"{BRAND}/peka-avatar-1080.png").convert("RGB").resize((64*S,64*S), Image.LANCZOS)
    mask = Image.new("L", (64*S,64*S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0,0,64*S-1,64*S-1], radius=15*S, fill=255)
    tile = Image.new("RGBA", (64*S,64*S), (0,0,0,0)); tile.paste(logo,(0,0)); tile.putalpha(mask)
    img.paste(tile, (70*S,(1920-170)*S), tile)
    d = ImageDraw.Draw(img)
    d.text((150*S,(1920-158)*S), "Peka AI | @peka.ai.id", font=F(FB,30), fill=BLACK)
    return img

def headline(d, lines, x=70, y=230, size=86, colors=None, lh=None):
    lh = lh or int(size*1.12)
    for i, ln in enumerate(lines):
        col = (colors[i] if colors else BLACK)
        d.text(((x+4)*S,(y+4)*S), ln, font=F(FX,size), fill=BLACK)
        d.text((x*S,y*S), ln, font=F(FX,size), fill=col)
        y += lh
    return y

SCENES = []
def build_scenes():
    # scene 1 hook
    img = base_canvas(); d = ImageDraw.Draw(img)
    y = headline(d, ["10 FOTO","JADI 1","POSTER"], size=104, colors=[ORANGE,BLACK,BLACK])
    d.text((70*S,(y+16)*S), "Qwen-Image-3.5", font=F(FX,58), fill=BLACK)
    d.text((70*S,(y+92)*S), "rilis 30 Desember", font=F(FS,42), fill=BLACK)
    els = []
    b, pos = bubble_layer("Sepuluh foto, satu poster?!", 70, 1080, 500, 46)
    els.append((b, pos, 0.55))
    colors = [(255,107,53),(34,211,238),(232,67,122),(61,124,70),(124,58,237)]
    for i in range(10):
        tx, ty = 70 + (i%5)*104, 1330 + (i//5)*112
        els.append((tile_layer(i+1, colors[i%5]), (tx*S, ty*S), 0.9 + i*0.14))
    SCENES.append((img, els))
    # scene 2 pain, navy inset
    img = base_canvas(); d = ImageDraw.Draw(img)
    d.rounded_rectangle([60*S,220*S,600*S,760*S], radius=40*S, fill=NAVY, outline=BLACK, width=7*S)
    yy = 270
    for ln in ["EDIT DIKIT,","WAJAH","BERUBAH?"]:
        d.text((100*S,yy*S), ln, font=F(FX,76), fill=WHITE); yy += 92
    d.text((100*S,(yy+10)*S), "detail kecil ikut rusak", font=F(FS,38), fill=(255,214,10))
    sparkle(d, 520, 300, 24, (255,214,10))
    els = []
    b, pos = bubble_layer("Detailnya jangan rusak dong...", 70, 830, 520, 44)
    els.append((b, pos, 5.55))
    b2, pos2 = bubble_layer("Kata Qwen, yang nggak diubah tetap dijaga.", 70, 1120, 520, 42)
    els.append((b2, pos2, 7.2))
    SCENES.append((img, els))
    # scene 3 payoff 100+
    img = base_canvas(); d = ImageDraw.Draw(img)
    y = headline(d, ["100+","EDIT"], size=150, colors=[ORANGE,BLACK], lh=168)
    d.text((70*S,(y+10)*S), "detail tetap dijaga*", font=F(FX,50), fill=BLACK)
    els = [(card_layer("YANG NYATU", ["Orang + produk","Properti + latar","Skala + cahaya"], row_size=36), (70*S, 880*S), 10.55),
           (burst_layer("NGGAK RUSAK?!", 148, 42), (240*S, 1320*S), 12.4)]
    d.text((70*S,1640*S), "*klaim Qwen, belum tes independen", font=F(FS,30), fill=BLACK)
    SCENES.append((img, els))
    # scene 4 try steps
    img = base_canvas(); d = ImageDraw.Draw(img)
    y = headline(d, ["COBA","SENDIRI"], size=96, colors=[BLACK,ORANGE])
    els = [(card_layer("LANGKAHNYA", ["Buka QwenCloud","Cari qwen-image-3.5","Upload 3 foto dulu","Tulis mau jadi apa"], row_size=34), (70*S, 560*S), 15.55),
           (burst_layer("$0,012 / GAMBAR 1K", 155, 38), (240*S, 1180*S), 17.2)]
    d.text((70*S,1520*S), "Berbayar per gambar.", font=F(FB,40), fill=BLACK)
    d.text((70*S,1580*S), "Cloud saja, bukan unduhan.", font=F(FS,36), fill=BLACK)
    SCENES.append((img, els))
    # scene 5 cheat sheet save
    img = base_canvas(); d = ImageDraw.Draw(img)
    y = headline(d, ["SIMPAN","INI DULU"], size=96, colors=[BLACK,ORANGE])
    els = [(card_layer("QWEN-IMAGE-3.5", ["Maks 10 foto referensi","Hasil sampai 2K","Latar transparan","Teks puluhan bahasa","Input $0,008 / foto"], row_size=33), (70*S, 560*S), 20.55)]
    b, pos = bubble_layer("Save dulu, biar gampang dicari lagi.", 70, 1260, 520, 42)
    els.append((b, pos, 22.4))
    SCENES.append((img, els))
    # scene 6 closing
    img = base_canvas(); d = ImageDraw.Draw(img)
    y = headline(d, ["TIM 10","FOTO ATAU","1 PROMPT?"], size=92, colors=[BLACK,ORANGE,BLACK])
    els = []
    b, pos = bubble_layer("Kamu tim yang mana?", 70, 700, 470, 48)
    els.append((b, pos, 25.35))
    d.text((70*S,1010*S), "Follow @peka.ai.id,", font=F(FX,46), fill=BLACK)
    d.text((70*S,1072*S), "kalau kontennya kepakai.", font=F(FS,40), fill=BLACK)
    d.rounded_rectangle([70*S,1180*S,590*S,1300*S], radius=30*S, fill=BLACK)
    d.text((100*S,1202*S), "Link resmi di visual ini:", font=F(FS,32), fill=WHITE)
    d.text((100*S,1246*S), SHORTLINK, font=F(FX,40), fill=YELLOW)
    d.text((70*S,1360*S), "Gabung komunitas:", font=F(FB,38), fill=BLACK)
    d.text((70*S,1416*S), "s.peka.ai.id/gabung", font=F(FX,42), fill=ORANGE)
    SCENES.append((img, els))

def character():
    src = Image.open(f"{BRAND}/peka-anime-character-fullbody-adult-tall.png").convert("RGBA")
    src = src.crop(src.getchannel("A").getbbox())
    h = 1280 * S; w = round(h * src.width / src.height)
    return src.resize((w,h), Image.LANCZOS)

def paste_pop(canvas, layer, pos, scale):
    if scale <= 0: return
    if abs(scale-1) < 0.01:
        canvas.paste(layer, pos, layer); return
    w, h = max(1,int(layer.width*scale)), max(1,int(layer.height*scale))
    small = layer.resize((w,h), Image.LANCZOS)
    canvas.paste(small, (pos[0]+(layer.width-w)//2, pos[1]+(layer.height-h)//2), small)

def main():
    build_scenes(); char = character()
    out = os.path.join(PIECE, "renders", "silent.mp4")
    ff = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24",
        "-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-pix_fmt","yuv420p",
        "-crf","18","-preset","fast","-movflags","+faststart", out], stdin=subprocess.PIPE)
    total = int(FPS*DUR)
    for fi in range(total):
        t = fi / FPS; scene = min(5, int(t // 5))
        base, els = SCENES[scene]
        frame = base.copy()
        # character: spring in first scene, gentle bob always, shoes at bottom edge
        slide = 0
        if t < 0.7: slide = int((1-ease_out_back(t/0.7)) * 420 * S)
        bob = int(math.sin(t*2*math.pi*0.45) * 8 * S)
        cx = 592*S + slide; cy = H + 6*S - char.height + bob
        frame.paste(char, (cx, cy), char)
        d = ImageDraw.Draw(frame)
        for i,(sx,sy) in enumerate([(560,210),(120,1580),(560,1560)]):
            sparkle(d, sx, sy + int(math.sin(t*3+i)*10), 20 + int(4*math.sin(t*4+i)), ORANGE)
        for layer, pos, t0 in els:
            paste_pop(frame, layer, pos, pop_scale(t, t0))
        ff.stdin.write(frame.tobytes())
        if fi % 120 == 0: print(f"frame {fi}/{total}", flush=True)
    ff.stdin.close(); ff.wait()
    print("silent done", ff.returncode)

if __name__ == "__main__":
    main()
