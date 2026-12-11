"""Escenas de caricatura 10 (V2 Lote 2, 11-dic-2026): ¿primer DLC de GTA 6? (dl_*).
Escenario completo (1080x1920), voz de Isaac, Flami y Gus. Estilo tráiler: noche neón, persecución,
explosiones de coches y fogonazos. Todo dibujado, sin logos ni marcas, sin personas reales
(el cantante es una silueta genérica a contraluz)."""
import math
from PIL import Image, ImageDraw
import caricatura as K
import caricatura2 as C
import escenas2 as E
import escenas6 as V
import escenas7 as T
import escenas8 as P
from caricatura import OUT, SS
from caricatura2 import L2, PINK, PINK_L, ORANGE, CREAM, GOLD, WHITE, CYAN, RED
from escenas4 import mk, cl, pr, eo, eb, idle, golpe, sombra, G

R = None
titulo = P.titulo
MORADO = (194, 89, 255)


def lleno(fr, im, dx=0, dy=0):
    R.put(fr, im, 540 + dx, 1920 + dy, 1, 1, anchor=(540, 1920))


def temblor(t, t0, f=26., dur=.5):
    """Sacudida de cámara después de una explosión."""
    q = pr(t, t0, dur)
    if q <= 0 or q >= 1: return 0, 0
    a = f * (1 - q)
    return math.sin(t * 90) * a, math.cos(t * 77) * a * .6


def piso(c, y, col):
    c.rrect(-10, y, 1090, 1930, 0, col, ow=0)
    c.linea([(-10, y), (1090, y)], 7, OUT)


# =================================================================== FONDOS
def _cielo(c, h, a=(18, 10, 48), b=(110, 34, 120)):
    for i in range(50):
        u = i / 49
        col = tuple(int(a[j] + (b[j] - a[j]) * u) for j in range(3))
        c.rrect(-10, i * h / 50, 1090, (i + 1) * h / 50 + 2, 0, col, ow=0)
    for k in range(30): c.estrella((k * 191) % 1060 + 10, (k * 67) % 380 + 20, 4 + k % 3, (255, 240, 220), ow=0)


def bg_ciudad():
    """Avenida de Vice City de noche: edificios con neón, palmeras y asfalto mojado. 1080x1920."""
    def f():
        c = L2(1080, 1920)
        _cielo(c, 1000)
        c.elipse(860, 300, 70, 70, (255, 246, 210), ow=0)
        torres = ((-20, 230, 560, (52, 30, 96)), (200, 170, 430, (74, 38, 120)), (360, 210, 640, (60, 32, 108)),
                  (560, 160, 470, (82, 44, 132)), (710, 200, 600, (58, 30, 104)), (900, 200, 520, (74, 38, 120)))
        for i, (x, w, h, col) in enumerate(torres):
            c.rrect(x, 1000 - h, x + w, 1010, 10, col, ow=5)
            neon = (PINK, CYAN, MORADO, GOLD)[i % 4]
            c.linea([(x + 14, 1000 - h + 26), (x + w - 14, 1000 - h + 26)], 8, neon, ow=0)
            for j in range(int((h - 90) / 60)):
                for m in range(int((w - 30) / 50)):
                    on = (i * 7 + j * 3 + m * 5) % 4
                    c.rrect(x + 22 + m * 50, 1000 - h + 60 + j * 60, x + 50 + m * 50, 1000 - h + 92 + j * 60, 4,
                            (GOLD, (34, 20, 70), CYAN, (34, 20, 70))[on], ow=0)
        for x, y, w, col in ((90, 640, 200, PINK), (610, 600, 220, CYAN), (380, 470, 160, GOLD)):   # letreros sin texto
            c.rrect(x, y, x + w, y + 70, 30, (30, 16, 60), ow=0)
            c.rrect(x + 8, y + 8, x + w - 8, y + 62, 26, col, ow=0)
            c.rrect(x + 18, y + 18, x + w - 18, y + 52, 18, (30, 16, 60), ow=0)
        lay = c.fin()
        c2 = L2(1080, 1920)
        for x, h, lado in ((30, 560, 1), (1050, 520, -1), (330, 420, 1)):
            P.palmera(c2, x, 1040, h, lado)
        c2.rrect(-10, 1000, 1090, 1070, 0, (90, 70, 120), ow=5)                     # banqueta
        c2.rrect(-10, 1070, 1090, 1930, 0, (36, 26, 58), ow=0)                      # asfalto
        c2.linea([(-10, 1070), (1090, 1070)], 7, OUT)
        for y in (1380, 1700):
            for x in range(-40, 1100, 220): c2.rrect(x, y, x + 120, y + 16, 6, (255, 241, 234), ow=0)
        for x, w, col in ((120, 260, PINK), (640, 300, CYAN), (380, 200, MORADO)):     # reflejos de neón en el piso mojado
            c2.elipse(x + w / 2, 1530 + (x % 3) * 90, w / 2, 26, tuple(int(v * .55 + 36 * .45) for v in col), ow=0)
        lay.alpha_composite(c2.fin())
        return lay
    return mk('dl_ciudad', f)


def bg_escenario():
    """Escenario de premiación: pantalla gigante, trusses y público. 1080x1920."""
    def f():
        c = L2(1080, 1920)
        c.rrect(-10, -10, 1090, 1930, 0, (16, 8, 36), ow=0)
        c.rrect(120, 520, 960, 1000, 20, (40, 20, 80), ow=7)                         # pantalla
        for i in range(24):
            u = i / 23; col = (int(255 - 60 * u), int(90 + 40 * u), int(140 + 110 * u))
            c.rrect(140, 540 + i * 18.5, 940, 540 + (i + 1) * 18.5 + 1, 0, col, ow=0)
        c.elipse(540, 900, 300, 120, (255, 180, 120), ow=0)                           # sol de la pantalla
        for k in range(6): c.linea([(140, 920 + k * 14), (940, 920 + k * 14)], 5, (120, 40, 140), ow=0)
        for x in (60, 1020): c.rrect(x - 26, 380, x + 26, 1190, 6, (70, 70, 96), ow=5)  # trusses
        c.rrect(30, 380, 1050, 430, 6, (70, 70, 96), ow=5)
        for x in range(90, 1000, 120): c.elipse(x, 440, 22, 16, (200, 200, 220), ow=4)
        c.rrect(-10, 1150, 1090, 1240, 0, (60, 40, 100), ow=6)                         # tarima
        for x in range(40, 1080, 140): c.rrect(x, 1170, x + 60, 1184, 4, CYAN, ow=0)
        c.rrect(-10, 1240, 1090, 1930, 0, (22, 12, 44), ow=0)
        return c.fin()
    return mk('dl_esc', f)


def publico():
    """Cabezas del público a contraluz (genéricas). 1080x300."""
    def f():
        c = L2(1080, 300)
        for fila, (y, col) in enumerate(((150, (44, 26, 80)), (230, (30, 16, 58)))):
            for k in range(12):
                x = (k * 96 + fila * 48) % 1140 - 30
                c.elipse(x, y, 40, 46, col, ow=0); c.rrect(x - 60, y + 30, x + 60, 320, 40, col, ow=0)
            for k in range(5):
                x = (k * 233 + fila * 90) % 1060
                c.linea([(x, y - 10), (x + 20 * (1 if k % 2 else -1), y - 110)], 16, col, ow=0)   # brazos arriba
        return c.fin()
    return mk('dl_pub', f)


def silueta(brazo=0.):
    """Cantante genérico a contraluz con micrófono (sin rasgos). 340x720, pies en (170,710)."""
    def f():
        c = L2(340, 720)
        col = (14, 6, 30)
        c.elipse(170, 110, 62, 74, col, ow=0)
        c.rrect(146, 170, 194, 220, 10, col, ow=0)
        c.poli([(84, 230), (256, 230), (238, 480), (102, 480)], col, ow=0)
        c.poli([(102, 470), (238, 470), (250, 710), (196, 710), (170, 520), (144, 710), (90, 710)], col, ow=0)
        ang = -40 - 60 * brazo
        r = math.radians(ang)
        hx, hy = 250 + math.cos(r) * 130, 250 + math.sin(r) * 130
        c.linea([(240, 250), (hx, hy)], 40, col, ow=0)
        c.linea([(100, 250), (70, 380)], 40, col, ow=0)
        c.linea([(70, 380), (140, 300)], 34, col, ow=0)                               # mano con micrófono a la cara
        c.rrect(126, 270, 160, 330, 12, (60, 60, 80), ow=3)
        c.elipse(143, 262, 20, 20, (120, 120, 140), ow=3)
        return c.fin()
    return mk(('dl_sil', round(brazo, 1)), f)


def trofeo():
    """Copa dorada sin marcas. 360x480, base en (180,470)."""
    def f():
        c = L2(360, 480)
        d = (214, 160, 40)
        c.rrect(80, 400, 280, 470, 12, (90, 60, 130), ow=6)
        c.rrect(110, 370, 250, 404, 8, d, ow=5)
        c.rrect(160, 280, 200, 372, 6, GOLD, ow=5)
        for s in (-1, 1): c.curva([(180 + s * 110, 110), (180 + s * 175, 120), (180 + s * 160, 220), (180 + s * 80, 250)], 18, d)
        c.poli([(60, 60), (300, 60), (270, 220), (220, 280), (140, 280), (90, 220)], GOLD)
        c.poli([(96, 76), (140, 76), (130, 220), (110, 210)], (255, 240, 170), ow=0)
        c.estrella(180, 160, 52, WHITE, ow=5)
        c.estrella(180, 20, 26, GOLD, ow=4)
        return c.fin()
    return mk('dl_trofeo', f)


def bg_tablero():
    """Cuarto con tablero de corcho estilo investigación. 1080x1920."""
    def f():
        c = L2(1080, 1920)
        c.rrect(-10, -10, 1090, 1170, 0, (52, 36, 84), ow=0)
        for x in range(0, 1080, 120): c.rrect(x, -10, x + 50, 1170, 0, (58, 40, 92), ow=0)
        c.rrect(80, 560, 1000, 1080, 16, (120, 70, 40), ow=8)
        c.rrect(104, 584, 976, 1056, 8, (200, 150, 100), ow=4)
        for k in range(40): c.elipse(130 + (k * 97) % 830, 610 + (k * 61) % 430, 4, 4, (170, 120, 80), ow=0)
        c.rrect(140, 620, 420, 820, 6, (150, 200, 230), ow=5)                         # mapa de la costa
        c.poli([(160, 800), (200, 700), (260, 680), (300, 720), (380, 640), (400, 800)], (120, 196, 120), ow=4)
        for x0, y0, txt, col, rot in ((470, 630, '¿DLC?', (255, 236, 130), 0), (700, 660, '¿FECHA?', (255, 170, 200), 0),
                                       (520, 860, 'EXPANSIONES', (170, 230, 255), 0), (180, 880, 'LEONIDA', (190, 240, 170), 0)):
            w = 60 + len(txt) * 26
            c.rrect(x0, y0, x0 + w, y0 + 120, 4, col, ow=4)
            c.texto(x0 + w / 2, y0 + 60, txt, 40 if len(txt) < 8 else 34, OUT)
            c.elipse(x0 + w / 2, y0 + 8, 10, 10, RED, ow=3)
        for a, b in (((280, 720), (560, 640)), ((560, 640), (800, 670)), ((560, 640), (680, 870)), ((280, 720), (280, 890))):
            c.linea([a, b], 5, (226, 58, 70), ow=0)
        piso(c, 1150, (70, 50, 100))
        for x in range(0, 1080, 140): c.linea([(x, 1150), (x - 180, 1930)], 4, (80, 58, 112), ow=0)
        return c.fin()
    return mk('dl_tab', f)


def calendario_vacio():
    def f():
        c = L2(270, 300)
        c.rrect(10, 30, 260, 290, 22, CREAM)
        c.rrect(10, 30, 260, 110, 22, (226, 58, 70)); c.rrect(10, 76, 260, 110, 0, (226, 58, 70), ow=0)
        c.d.line(c.P([(10, 110), (260, 110)]), fill=OUT, width=6 * SS)
        c.texto(135, 205, '¿?', 110, OUT, kind='title')
        for x in (70, 200): c.linea([(x, 8), (x, 52)], 14, (200, 198, 220), ow=3)
        return c.fin()
    return mk('dl_cal', f)


def bg_mansion():
    """Mansión moderna frente a la bahía, de noche, con alberca iluminada y muelle. 1080x1920."""
    def f():
        c = L2(1080, 1920)
        _cielo(c, 760, (14, 10, 44), (120, 50, 130))
        c.elipse(200, 260, 64, 64, (255, 246, 210), ow=0)
        c.rrect(-10, 700, 1090, 860, 0, (40, 60, 130), ow=0)                          # bahía
        for k in range(16): c.linea([((k * 211) % 1040, 720 + (k * 37) % 120), ((k * 211) % 1040 + 70, 720 + (k * 37) % 120)], 5, (120, 160, 230), ow=0)
        c.poli([(700, 790), (730, 750), (940, 750), (980, 790)], (240, 240, 250), ow=6)   # yate
        c.rrect(770, 714, 900, 752, 8, (240, 240, 250), ow=5)
        c.rrect(-10, 840, 1090, 1180, 0, (40, 90, 70), ow=0)                           # jardín
        c.rrect(140, 560, 960, 900, 10, (238, 236, 246), ow=7)                         # casa baja
        c.rrect(260, 420, 820, 570, 10, (238, 236, 246), ow=7)                         # segundo piso
        c.rrect(120, 548, 980, 572, 6, (60, 50, 90), ow=5); c.rrect(240, 408, 840, 428, 6, (60, 50, 90), ow=5)
        for x in range(180, 940, 130): c.rrect(x, 610, x + 100, 860, 6, (255, 214, 140), ow=5)
        for x in range(300, 800, 120): c.rrect(x, 450, x + 90, 540, 6, (255, 214, 140), ow=5)
        for x, h, lado in ((60, 520, 1), (1030, 480, -1)):
            P.palmera(c, x, 1000, h, lado)
        c.rrect(-10, 1000, 1090, 1930, 0, (214, 204, 224), ow=0)                       # terraza
        c.linea([(-10, 1000), (1090, 1000)], 7, OUT)
        c.rrect(140, 1020, 940, 1150, 30, (60, 210, 240), ow=7)                         # alberca iluminada
        for k in range(8): c.curva([(180 + k * 100, 1060), (210 + k * 100, 1050), (240 + k * 100, 1070), (260 + k * 100, 1060)], 5, (200, 250, 255), ow=0)
        for y in range(1240, 1920, 130):
            c.linea([(-10, y), (1090, y)], 4, (196, 186, 210), ow=0)
        return c.fin()
    return mk('dl_mans', f)


def polilla():
    def f():
        c = L2(90, 60)
        for s in (-1, 1): c.elipse(45 + s * 20, 26, 22, 16, (190, 180, 170), ow=4)
        c.elipse(45, 32, 8, 20, (120, 110, 100), ow=3)
        return c.fin()
    return mk('dl_polilla', f)


def coche_heroe(llama=0.):
    return mk(('dl_heroe', round(llama, 1)), lambda: K.coche(llama))


# =================================================================== EFECTOS
def boom(fr, x, y, t, t0, sc=1.):
    """Explosión de coche: bola de fuego, onda, chispas y humo."""
    if t < t0: return
    q = t - t0
    d = ImageDraw.Draw(fr)
    if q < .35:                                                                     # destello blanco
        r = 220 * sc * (q / .35 + .3)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 220, int(200 * (1 - q / .35))))
    u = eo(cl(q / .45))
    R.put(fr, R.spr('explosion', 1.6), x, y, sc * (.4 + .9 * u), sc * (.4 + .9 * u), rot=q * 40, alpha=cl(1.6 - q), anchor=(212, 212))
    for k in range(10):                                                             # chispas
        a = k * 36 + 10; v = 420 * sc
        px = x + math.cos(math.radians(a)) * v * q; py = y + math.sin(math.radians(a)) * v * q + 600 * q * q
        if q < 1.1: d.ellipse((px - 9, py - 9, px + 9, py + 9), fill=(255, 210, 90, int(255 * cl(1 - q))))
    for k in range(6):                                                              # humo que sube
        u2 = (q * .6 + k * .17) % 1
        r = (50 + 90 * u2) * sc
        px = x + math.sin(k * 2.1 + q) * 70 * sc; py = y - 60 - u2 * 360 * sc
        d.ellipse((px - r, py - r, px + r, py + r), fill=(70, 60, 90, int(170 * (1 - u2) * cl(q * 2))))
    if q > .25:                                                                     # fuego que se queda
        for k in range(8):
            u3 = (q * 1.8 + k * .13) % 1
            r = (60 * (1 - u3) + 14) * sc
            px = x + math.sin(k * 2 + q * 6) * 80 * sc; py = y + 40 * sc - u3 * 240 * sc
            d.ellipse((px - r, py - r, px + r, py + r), fill=((255, 200, 80) if k % 2 else (255, 110, 50)) + (int(230 * (1 - u3)),))


def fogonazo(fr, x, y, t, ph=0., dir=1, sc=1.):
    """Fogonazo intermitente y trazador (sin mostrar armas)."""
    on = int(t * 14 + ph * 7) % 3 == 0
    if not on: return
    d = ImageDraw.Draw(fr)
    pts = []
    for k in range(10):
        rr = (46 if k % 2 == 0 else 18) * sc
        a = math.radians(k * 36 + t * 200)
        pts.append((x + math.cos(a) * rr * (1.6 if k % 4 == 0 else 1), y + math.sin(a) * rr))
    d.polygon(pts, fill=(255, 236, 140, 255))
    d.ellipse((x - 14 * sc, y - 14 * sc, x + 14 * sc, y + 14 * sc), fill=(255, 255, 255, 255))
    d.line([(x + 30 * dir * sc, y), (x + 360 * dir * sc, y - 20 * sc)], fill=(255, 230, 150, 200), width=int(6 * sc))


def sirena(fr, x, y, t, r=420, a=80):
    d = ImageDraw.Draw(fr)
    for k, col in enumerate((V.ROJO_S, V.AZUL_S)):
        g = t * 6.5 + k * math.pi
        d.polygon([(x, y), (x + math.cos(g - .3) * r, y + math.sin(g - .3) * r * .6), (x + math.cos(g + .3) * r, y + math.sin(g + .3) * r * .6)], fill=col + (a,))


def patrulla(fr, t, x, base, sc, flip=False):
    sombra(fr, x, base + 4, 760 * sc)
    R.put(fr, V.patrulla(), x, base, sc, sc, flip=flip, anchor=(390, 266))
    tx = x + (-(375 - 390) if flip else (375 - 390)) * sc
    R.put(fr, V.torreta(int(t * 6) % 2), tx, base - 190 * sc, sc, sc, anchor=(60, 26))
    sirena(fr, tx, base - 190 * sc, t, 380 * sc / .6, 70)


def heroe(fr, t, x, base, sc, llama=1.):
    sombra(fr, x, base + 4, 700 * sc)
    R.put(fr, coche_heroe(llama * (.7 + .3 * abs(math.sin(t * 20)))), x, base, sc, sc, anchor=(380, 320))


def lineas(fr, t, y0, y1, n=10, alpha=150):
    E.lineas_vel(fr, t, y0, y1, n, alpha)


def confeti(fr, t, n=26):
    d = ImageDraw.Draw(fr)
    for k in range(n):
        u = (t * .45 + k * .137) % 1
        x = (k * 173) % 1080 + math.sin(t * 3 + k) * 40
        y = 380 + u * 900
        col = (PINK, GOLD, CYAN, MORADO, ORANGE)[k % 5]
        w = 10 + 6 * abs(math.sin(t * 6 + k))
        d.rectangle((x - w, y - 8, x + w, y + 8), fill=col + (230,))


def foco(fr, t, x, y, ph, col=(255, 240, 200), a=55):
    g = math.sin(t * 1.6 + ph) * .45
    d = ImageDraw.Draw(fr)
    L = 1300
    d.polygon([(x, y), (x + math.sin(g - .12) * L, y + math.cos(g - .12) * L), (x + math.sin(g + .12) * L, y + math.cos(g + .12) * L)], fill=col + (a,))


# =================================================================== ESCENAS
def dl_hook(s):
    D = s['dur']; t0 = .25
    def draw(fr, t):
        dx, dy = temblor(t, t0)
        lleno(fr, bg_ciudad(), dx, dy)
        heroe(fr, t, 770 + dx, 1150 + dy, .6, 0)
        boom(fr, 780 + dx, 980 + dy, t, t0, 1.25)
        titulo(fr, t, '¿YA PREPARASTE TU *CARTERA*?', 92, 420, .0)
        golpe(fr, '[¡BOOM!]', 760, 700, t, t0, 100, 6)
        gx, gy = 280, G + 10
        E.GU(fr, gx, gy, .62, 'grito' if t > t0 else 'nervioso', boca=1. if t > t0 else .2, pose='pecho', brazos=1., mira=(1, 0), sudor=t > t0)
        R.put(fr, T.cartera(), gx + 120, gy - 300, 1.1, 1.1, rot=math.sin(t * 8) * 6, anchor=(110, 80))
        if t > .5:
            for k in range(4):
                u = ((t - .5) * .8 + k * .25) % 1
                R.put(fr, polilla(), gx + 120 + math.sin(t * 7 + k) * 80 + k * 30, gy - 330 - u * 520, 1., .5 + .5 * abs(math.sin(t * 14 + k)), alpha=1 - u, anchor=(45, 30))
    return draw


def dl_persec(s):
    D = s['dur']; t_boom = s.get('t_boom', D * .45)
    def draw(fr, t):
        dx, dy = temblor(t, t_boom, 18)
        lleno(fr, bg_ciudad(), dx, dy)
        boom(fr, 220 + dx, 1000 + dy, t, t_boom, 1.)
        u = t / max(D, .1)
        hx = -360 + 1500 * eo(cl(u * 1.05))
        lineas(fr, t, 1000, 1320, 12, 170)
        heroe(fr, t, hx + dx, 1160 + dy, .62, 1.)
        E.GU(fr, hx - 20 + dx, 1160 - 196 + dy - abs(math.sin(t * 12)) * 10, .34, 'grito', boca=1., pose='celebra', brazos=1., mira=(-1, 0))
        for k, off in enumerate((-560, -1040)):
            px = hx + off + 40 * math.sin(t * 3 + k)
            patrulla(fr, t, px + dx, 1215 + k * 90 + dy, .5 - k * .04)
            fogonazo(fr, px + 140, 1215 + k * 90 - 120, t, k * .5, 1, .8)
        titulo(fr, t, '¿PRIMER *DLC* DE GTA 6?', 100, 420, .0)
        for i, (x, y) in enumerate(((180, 720), (900, 640), (560, 780))):
            R.put(fr, C.signo('?', 130, (PINK, CYAN, GOLD)[i]), x, y + math.sin(t * 4 + i) * 16, 1, 1, rot=math.sin(t * 3 + i) * 12, anchor=(58, 78))
        golpe(fr, '[¡BOOM!]', 260, 900, t, t_boom, 88, -8)
    return draw


def dl_show(s):
    D = s['dur']; t_fuego = s.get('t_fuego', D * .35)
    def draw(fr, t):
        lleno(fr, bg_escenario())
        for i, (x, ph, col) in enumerate(((160, 0, (255, 120, 200)), (540, 1.5, (255, 240, 200)), (920, 3, (120, 220, 255)))):
            foco(fr, t, x, 430, ph, col, 38)
        pulso = .5 + .5 * math.sin(t * 8)
        R.put(fr, C.neon_suelo(PINK, 700), 540, 1200, 1, 1, alpha=.5 + .4 * pulso, anchor=(350, 75))
        R.put(fr, silueta(.5 + .5 * math.sin(t * 2)), 540, 1170, .95, .95, anchor=(170, 710))
        if t > t_fuego:                                                              # columnas de fuego de escenario
            for x in (290, 790):
                for k in range(6):
                    u = ((t - t_fuego) * 2.2 + k * .16) % 1
                    r = 50 * (1 - u) + 14
                    d = ImageDraw.Draw(fr)
                    px = x + math.sin(k * 2 + t * 9) * 26; py = 1150 - u * 520
                    d.ellipse((px - r, py - r, px + r, py + r), fill=((255, 200, 80) if k % 2 else (255, 110, 50)) + (int(240 * (1 - u)),))
            golpe(fr, '[¡FUUUSH!]', 830, 640, t, t_fuego, 76, 8, t_fuego + 1.2)
        for k in range(5):
            u = (t * .5 + k * .2) % 1
            R.put(fr, C.nota((PINK, CYAN, GOLD)[k % 3], False), 260 + k * 150 + math.sin(t * 3 + k) * 30, 1000 - u * 460, 1.3, 1.3, alpha=1 - u, anchor=(35, 50))
        R.put(fr, publico(), 540, 1920, 1, 1, anchor=(540, 300))
        titulo(fr, t, '*THE WEEKND* ABRIÓ LOS GAME AWARDS', 84, 300, .0)
        R.anim_in(fr, E.pilg('MY ONLY VICE · SUENA AL FINAL', 44, 30, 12), 540, 500, t, D * .45, 'pop', .3)
        E.GU(fr, 130, G + 10 - abs(math.sin(t * 9)) * 20, .42, 'amor', boca=.8, pose='celebra', brazos=.5 + .5 * math.sin(t * 9), mira=(1, -1))
        E.FL(fr, 960, G + 30, .4, 'feliz', gafas=1, cuello=.3 + .2 * math.sin(t * 5), ala='abre', flip=True, sy=.44 * idle(t, 6))
    return draw


def dl_trofeo(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_escenario())
        for i, (x, ph) in enumerate(((200, 0), (880, 2))): foco(fr, t, x, 430, ph, (255, 220, 120), 60)
        q = eb(pr(t, .05, .45))
        R.put(fr, C.neon_suelo(GOLD, 640), 540, 1180, 1, 1, alpha=.7, anchor=(320, 75))
        R.put(fr, trofeo(), 540, 1170 - 30 * math.sin(t * 3), 1.15 * q, 1.15 * q, rot=math.sin(t * 2.4) * 6, anchor=(180, 470))
        for i in range(4): E.destello(fr, 420 + i * 80, 760 + (i % 2) * 140, t, i * .25, 1.4)
        confeti(fr, t)
        titulo(fr, t, '*JUEGO DEL AÑO*', 112, 400, .0)
        golpe(fr, '[¡GOTY!]', 800, 640, t, .4, 90, 8)
        E.GU(fr, 170, G + 10 - abs(math.sin(t * 10)) * 30, .46, 'amor', boca=.8, pose='celebra', brazos=1., mira=(1, -1))
        E.FL(fr, 920, G + 30, .42, 'guino', gafas=1, cuello=.4, ala='abre', flip=True, sy=.46 * idle(t, 6))
        R.put(fr, publico(), 540, 1920, 1, 1, anchor=(540, 300))
    return draw


def dl_planes(s):
    D = s['dur']; t_cal = s.get('t_cal', D * .5)
    def draw(fr, t):
        lleno(fr, bg_tablero())
        titulo(fr, t, 'EXPANSIONES EN PLANES', 90, 400, .0)
        q = eb(pr(t, t_cal, .35))
        if q > 0:
            R.put(fr, calendario_vacio(), 760, 1150, 1.1 * q, 1.1 * q, rot=math.sin(t * 4) * 6, anchor=(135, 290))
            R.anim_in(fr, E.pilg('SIN FECHA... TODAVÍA', 48, 30, 12), 540, 540, t, t_cal + .15, 'pop', .3)
        E.FL(fr, 300, G + 30, .56, 'asombro' if t < t_cal else 'guino', gafas=1, cuello=.3, ala='senala', sy=.56 * idle(t, 5))
        R.pop_burbuja(fr, E.bub('Hmm... sospechoso', 0, 44), 380, 900, t, .3, t_cal - .1)
        E.GU(fr, 980, G + 10 - abs(math.sin(t * 12)) * 14, .4, 'nervioso' if t < t_cal else 'grito', boca=.6 if t > t_cal else .1, pose='pecho', brazos=1., mira=(-1, 0), flip=True)
    return draw


def dl_mansion(s):
    D = s['dur']; t_pin = s.get('t_pin', .5)
    def draw(fr, t):
        lleno(fr, bg_mansion())
        for i in range(3): E.destello(fr, 300 + i * 220, 1080, t, i * .3, 1.0)
        titulo(fr, t, 'SU MANSIÓN *REAL* ESTÁ EN EL JUEGO', 82, 330, .0)
        u = pr(t, t_pin, .4)
        if u > 0:
            px, py = 540, 640
            d = ImageDraw.Draw(fr)
            for j in (0, .5):
                r = (t + j) % 1.0
                d.ellipse((px - 70 - 80 * r, py - 26 - 36 * r, px + 70 + 80 * r, py + 26 + 36 * r), outline=(255, 60, 90, int(255 * (1 - r))), width=8)
            R.put(fr, E.S('pin', PINK, 70), px, py - 40 + (1 - eo(u)) * -190 - abs(math.sin(t * 6)) * 14, 1.4 * eb(u), 1.4 * eb(u), anchor=(35, 90))
            R.anim_in(fr, E.pil('PEACOCK ESTATES', 44, bg=(74, 38, 120)), 320, 765, t, t_pin + .2, 'pop', .25)
        E.FL(fr, 860, G + 30, .5, 'guino' if t > D * .5 else 'feliz', gafas=1, cuello=.3, ala='senala', flip=True, sy=.56 * idle(t, 5))
        R.pop_burbuja(fr, E.bub('Tranquilo, yo sé dónde está', 0, 40), 780, 880, t, .3, D)
        E.GU(fr, 230, G + 10 - abs(math.sin(t * 9)) * 22, .46, 'asombro', boca=.8, pose='senala', brazos=1., mira=(1, -1))
    return draw


def dl_cierre(s):
    D = s['dur']
    def draw(fr, t):
        dx, dy = temblor(t, .3, 14)
        lleno(fr, bg_ciudad(), dx, dy)
        boom(fr, 180 + dx, 980 + dy, t, .3, .9)
        boom(fr, 900 + dx, 1000 + dy, t, .9, .9)
        titulo(fr, t, '¿QUÉ PERSONAJE *QUIERES*?', 96, 420, .0)
        R.anim_in(fr, E.pilg('DÍMELO EN COMENTARIOS', 46, 30, 12), 540, 740, t, .5, 'pop', .3)
        E.GU(fr, 300, G + 10 - abs(math.sin(t * 8)) * 18, .56, 'feliz', boca=.6, pose='celebra', brazos=.5 + .5 * math.sin(t * 8), mira=(1, 0))
        E.FL(fr, 820, G + 30, .52, 'guino', gafas=1, cuello=.3, ala='senala', flip=True, sy=.56 * idle(t, 5))
    return draw
