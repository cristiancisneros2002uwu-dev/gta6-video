"""Escenas de caricatura 9 (V2 Lote 1, 30-nov-2026): 5 escondites con dinero (es_*).
Escenario completo (1080x1920), voz de Isaac, Flami y Gus. Todo dibujado, sin logos ni marcas."""
import math
from PIL import Image, ImageDraw
import escenas2 as E
import escenas7 as T
import escenas8 as P
from caricatura import OUT, SS
from caricatura2 import L2, PINK, PINK_L, ORANGE, CREAM, GOLD, WHITE, CYAN, RED
from escenas4 import mk, S, cl, pr, eo, eb, idle, golpe, sombra, G

R = None
lleno, titulo = P.lleno, P.titulo


def numero(fr, t, n):
    R.anim_in(fr, E.pilg(f'{n} / 5', 54, 30, 12), 900, 640, t, .1, 'pop', .25)


def dinero(fr, t, txt, x=540, y=760, t0=.35):
    golpe(fr, f'[{txt}]', x, y, t, t0, 120, -4)


def lluvia(fr, t, n=10, x0=60, x1=1020, y0=700, y1=1180):
    for k in range(n):
        u = (t * .5 + k * .19) % 1
        x = x0 + (k * 137) % (x1 - x0) + math.sin(t * 4 + k) * 30
        y = y0 + u * (y1 - y0)
        k_ = .5 + (k % 3) * .14
        R.put(fr, T.billete(), x, y, k_, k_ * (.5 + .5 * abs(math.cos(t * 5 + k))), rot=math.sin(t * 3 + k) * 35, alpha=min(1, (1 - u) * 3), anchor=(80, 48))


def piso(c, y, col, linea=(0, 0, 0)):
    c.rrect(-10, y, 1090, 1930, 0, col, ow=0)
    c.linea([(-10, y), (1090, y)], 7, OUT)


# =================================================================== FONDOS
def bg_boveda():
    def f():
        c = L2(1080, 1920)
        c.rrect(-10, -10, 1090, 1170, 0, (70, 60, 110), ow=0)
        for y in range(40, 1160, 90):
            for x in range(-40 if (y // 90) % 2 else 20, 1080, 140): c.rrect(x, y, x + 128, y + 80, 6, (82, 72, 128), ow=3)
        c.elipse(540, 860, 250, 250, (160, 160, 190), ow=8)
        c.elipse(540, 860, 190, 190, (120, 120, 150), ow=6)
        for a in range(0, 360, 60):
            r = math.radians(a); c.linea([(540 + math.cos(r) * 40, 860 + math.sin(r) * 40), (540 + math.cos(r) * 170, 860 + math.sin(r) * 170)], 12, (200, 200, 220))
        c.elipse(540, 860, 50, 50, GOLD, ow=6)
        for x, h in ((150, 150), (240, 100), (860, 130), (950, 170)):
            for k in range(int(h / 26)): c.rrect(x - 70, 1150 - 26 * (k + 1), x + 70, 1150 - 26 * k, 6, (126, 214, 142) if k % 2 else (150, 226, 164), ow=4)
        piso(c, 1150, (96, 84, 130))
        for y in (1350, 1600, 1850): c.linea([(-10, y), (1090, y)], 4, (110, 98, 146), ow=0)
        return c.fin()
    return mk('es_boveda', f)


def bg_licoreria():
    def f():
        c = L2(1080, 1920)
        c.rrect(-10, -10, 1090, 1170, 0, (150, 112, 90), ow=0)
        for x in range(0, 1080, 160): c.rrect(x, -10, x + 70, 1170, 0, (140, 102, 82), ow=0)
        for y in (640, 800):                                                   # repisas con botellas sin marca
            c.rrect(40, y + 70, 460, y + 86, 3, (110, 70, 50), ow=4)
            for i in range(7):
                x = 70 + i * 56; col = ((120, 200, 140), (200, 120, 90), (230, 200, 120), (140, 170, 230))[(i + y) % 4]
                c.rrect(x, y, x + 34, y + 70, 8, col, ow=4); c.rrect(x + 10, y - 22, x + 24, y + 2, 3, col, ow=4)
        c.rrect(640, 880, 900, 1150, 10, (120, 130, 140), ow=6)               # generador
        c.rrect(670, 910, 870, 980, 6, (90, 96, 110), ow=4); c.elipse(820, 1060, 30, 30, GOLD, ow=4)
        c.rrect(920, 800, 1040, 920, 6, (190, 190, 200), ow=6)                # rejilla
        for y in range(820, 910, 22): c.linea([(934, y), (1026, y)], 5, (120, 120, 140), ow=0)
        piso(c, 1150, (120, 90, 80))
        for x in range(0, 1080, 120): c.linea([(x, 1150), (x - 200, 1930)], 4, (108, 80, 72), ow=0)
        return c.fin()
    return mk('es_lico', f)


def jaula():
    def f():
        c = L2(220, 320)
        c.linea([(110, 0), (110, 40)], 5, OUT)
        c.d.arc([20 * SS, 40 * SS, 200 * SS, 160 * SS], 180, 360, fill=OUT, width=6 * SS)
        for x in range(30, 200, 28): c.linea([(x, 100), (x, 300)], 5, (200, 170, 90), ow=0)
        c.elipse(110, 200, 50, 60, RED, ow=5)                                   # loro
        c.elipse(110, 150, 36, 34, RED, ow=5); c.elipse(122, 146, 8, 9, WHITE, ow=3); c.elipse(124, 148, 4, 4, OUT, ow=0)
        c.poli([(140, 150), (170, 162), (140, 172)], GOLD, ow=4)
        c.elipse(96, 214, 30, 40, (60, 170, 230), ow=4)
        c.rrect(20, 296, 200, 312, 4, (200, 170, 90), ow=4)
        return c.fin()
    return mk('es_jaula', f)


def bg_lab():
    def f():
        c = L2(1080, 1920)
        c.rrect(-10, -10, 1090, 1170, 0, (110, 150, 140), ow=0)
        for y in range(0, 1170, 110): c.linea([(-10, y), (1090, y)], 4, (98, 136, 128), ow=0)
        for x in (90, 330):                                                    # peceras con cangrejos
            c.rrect(x, 700, x + 200, 900, 10, (150, 210, 230), ow=6)
            c.rrect(x + 6, 850, x + 194, 894, 6, (230, 210, 160), ow=0)
            c.elipse(x + 100, 840, 40, 26, (240, 110, 80), ow=4)
            for s in (-1, 1): c.elipse(x + 100 + s * 50, 818, 16, 12, (240, 110, 80), ow=3)
            for s in (-1, 1): c.elipse(x + 100 + s * 14, 812, 6, 6, OUT, ow=0)
            for k in range(3): c.elipse(x + 50 + k * 50, 740 + (k % 2) * 30, 8, 8, (220, 240, 255), ow=2)
            c.rrect(x - 10, 900, x + 210, 1150, 6, (90, 100, 110), ow=6)
        c.rrect(700, 760, 980, 1150, 14, (130, 130, 150), ow=7)               # caja fuerte
        c.rrect(730, 790, 950, 1120, 10, (150, 150, 170), ow=5)
        c.elipse(840, 950, 60, 60, (200, 200, 220), ow=6); c.elipse(840, 950, 14, 14, GOLD, ow=4)
        c.rrect(760, 560, 1000, 700, 8, CREAM, ow=5)                           # pizarra del acertijo
        c.texto(880, 630, '? + ? = ?', 40, OUT)
        piso(c, 1150, (90, 110, 104))
        return c.fin()
    return mk('es_lab', f)


def bg_sala():
    def f():
        c = L2(1080, 1920)
        c.rrect(-10, -10, 1090, 1170, 0, (236, 206, 176), ow=0)
        for x in range(0, 1080, 110): c.rrect(x, -10, x + 40, 1170, 0, (228, 194, 164), ow=0)
        c.rrect(100, 660, 340, 860, 12, (110, 190, 220), ow=6); c.linea([(220, 660), (220, 860)], 5, OUT)
        c.rrect(620, 700, 940, 1150, 14, (110, 110, 140), ow=7)               # caja fuerte abierta
        c.rrect(650, 730, 910, 1120, 10, (40, 30, 60), ow=5)
        c.rrect(80, 980, 520, 1150, 40, (122, 63, 191), ow=6)                 # sillón
        piso(c, 1150, (150, 100, 90))
        c.elipse(540, 1400, 440, 90, (214, 60, 110), ow=5)
        return c.fin()
    return mk('es_sala', f)


def bg_fondo_mar():
    def f():
        c = L2(1080, 1920)
        for i in range(48):
            u = i / 47; col = (int(70 - 40 * u), int(150 - 80 * u), int(220 - 90 * u))
            c.rrect(-10, i * 40, 1090, i * 40 + 42, 0, col, ow=0)
        c.poli([(560, 1150), (600, 900), (980, 860), (1000, 1150)], (120, 90, 70), ow=7)   # naufragio
        c.linea([(760, 880), (720, 600)], 14, (120, 90, 70)); c.linea([(720, 640), (860, 660)], 8, (120, 90, 70))
        for x in (640, 760, 880): c.elipse(x, 1010, 26, 26, (40, 40, 70), ow=5)
        for x in (80, 200, 420, 1030):
            c.curva([(x, 1160), (x - 30, 1040), (x + 30, 940), (x, 840)], 18, (60, 160, 110))
        piso(c, 1150, (214, 196, 150))
        for k in range(20): c.elipse((k * 97) % 1080, 1200 + (k * 131) % 700, 10, 6, (190, 170, 130), ow=0)
        return c.fin()
    return mk('es_fondo', f)


def bg_mar():
    def f():
        c = L2(1080, 1920)
        for i in range(30):
            u = i / 29; col = (int(255 - 60 * u), int(200 - 50 * u), int(160 + 40 * u))
            c.rrect(-10, i * 30, 1090, i * 30 + 32, 0, col, ow=0)
        c.rrect(-10, 880, 1090, 1930, 0, (60, 130, 210), ow=0)
        c.linea([(-10, 880), (1090, 880)], 6, OUT)
        for k in range(40):
            x = (k * 211) % 1060; y = 920 + (k * 83) % 960
            c.linea([(x, y), (x + 60, y)], 6, (150, 200, 245), ow=0)
        c.poli([(560, 900), (620, 800), (900, 800), (960, 900)], (230, 230, 240), ow=7)    # barco
        c.rrect(680, 720, 820, 800, 8, (230, 230, 240), ow=6)
        return c.fin()
    return mk('es_mar', f)


def paquete():
    def f():
        c = L2(130, 100)
        c.rrect(8, 14, 122, 92, 10, (200, 150, 90), ow=5)
        c.linea([(65, 14), (65, 92)], 6, (150, 100, 60), ow=0); c.linea([(8, 52), (122, 52)], 6, (150, 100, 60), ow=0)
        return c.fin()
    return mk('es_paq', f)


def aleta():
    def f():
        c = L2(140, 120)
        c.poli([(10, 110), (90, 10), (130, 110)], (110, 120, 140), ow=6)
        return c.fin()
    return mk('es_aleta', f)


def fuego(fr, x, y, t):
    d = ImageDraw.Draw(fr)
    for k in range(7):
        u = (t * 1.8 + k * .14) % 1
        r = 50 * (1 - u) + 10
        px = x + math.sin(k * 2 + t * 6) * 60; py = y - u * 220
        d.ellipse((px - r, py - r, px + r, py + r), fill=((255, 200, 80) if k % 2 else (255, 120, 60)) + (int(230 * (1 - u)),))


# =================================================================== ESCENAS
def es_hook(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_boveda())
        titulo(fr, t, '5 ESCONDITES CON *DINERO*', 96, 420)
        lluvia(fr, t, 12)
        E.GU(fr, 260, G + 10 - abs(math.sin(t * 9)) * 24, .6, 'amor' if t > .5 else 'asombro', boca=.8, pose='celebra', brazos=1., mira=(1, 0))
        E.FL(fr, 900, G + 30, .5, 'feliz', gafas=1, cuello=.3, ala='cadera', flip=True, sy=.5 * idle(t, 5))
        R.pop_burbuja(fr, E.bub('Tranquilo, yo sé dónde están', 0, 38), 760, 860, t, .6, D)
        golpe(fr, '[¡GUÁRDALO!]', 300, 720, t, D * .45, 74, -8)
    return draw


def es_loro(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_licoreria())
        titulo(fr, t, 'EL *LORO* DE LA LICORERÍA', 88, 420); numero(fr, t, 1)
        R.put(fr, jaula(), 560, 1000, 1 + .03 * math.sin(t * 5), 1, rot=math.sin(t * 3) * 4, anchor=(110, 0))
        abre = D * .5
        if t > abre:
            lluvia(fr, t, 6, 860, 1060, 900, 1160)
            dinero(fr, t, '$1,300', 760, 760, abre)
        E.GU(fr, 300, G + 10, .5, 'concentrado' if t < abre else 'amor', boca=.6 if t > abre else 0, pose='senala', brazos=1., mira=(1, 0))
    return draw


def es_lab(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_lab())
        titulo(fr, t, 'EL LAB DE *CANGREJOS*', 92, 420); numero(fr, t, 2)
        abre = D * .5
        if t > abre:
            dinero(fr, t, '$1,000', 840, 760, abre)
            lluvia(fr, t, 6, 700, 980, 800, 1140)
        E.GU(fr, 560, G + 10 - (abs(math.sin(t * 9)) * 20 if t > abre else 0), .48, 'concentrado' if t < abre else 'feliz', boca=.6 if t > abre else 0, pose='pecho' if t < abre else 'celebra', brazos=1., mira=(1, 0), parp=0)
        if t < abre: R.pop_burbuja(fr, E.bub('¿Y el acertijo?', 0, 40), 420, 850, t, .3, abre)
        E.FL(fr, 160, G + 30, .44, 'guino' if t > abre else 'feliz', gafas=1, cuello=.3, ala='senala', sy=.44 * idle(t, 5))
    return draw


def es_carta(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_sala())
        titulo(fr, t, 'LA CARTA *DORADA*', 96, 420); numero(fr, t, 3)
        u = eb(pr(t, .4, .5))
        if u > 0:
            for i in range(3): E.destello(fr, 700 + i * 80, 820 + (i % 2) * 120, t, i * .3, 1.3)
            R.put(fr, T.cromo(), 780, 930 - 40 * u - math.sin(t * 3) * 10, 1.1 * u, 1.1 * u, rot=math.sin(t * 2) * 8, anchor=(80, 110))
            dinero(fr, t, '$6,000', 540, 700, .6)
        E.GU(fr, 300, G + 10, .52, 'amor' if t > .6 else 'asombro', boca=.8, pose='senala', brazos=1., mira=(1, 0), sy=.52 * idle(t, 8, .025))
    return draw


def es_naufragio(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_fondo_mar())
        titulo(fr, t, 'TESOROS DE *NAUFRAGIO*', 90, 420); numero(fr, t, 4)
        d = ImageDraw.Draw(fr)
        for k in range(8):
            u = (t * .6 + k * .13) % 1; x = 300 + (k * 47) % 120; y = 1000 - u * 400
            d.ellipse((x - 10, y - 10, x + 10, y + 10), outline=(220, 240, 255, int(255 * (1 - u))), width=4)
        gx = 260 + 120 * math.sin(t * 1.2); gy = 1000 + 30 * math.sin(t * 2)
        E.GU(fr, gx, gy, .46, 'feliz', boca=0, pose='senala', brazos=1., mira=(1, 0), rot=-18 + 6 * math.sin(t * 2))
        R.put(fr, T.cofre_base(), 800, 1150, 1, 1, anchor=(110, 150))
        q = eo(pr(t, D * .4, .4))
        R.put(fr, T.cofre_tapa(), 800, 1080 - 20 * q, 1, 1, rot=-30 * q, anchor=(110, 60))
        if q > 0:
            for i in range(3): E.destello(fr, 760 + i * 40, 1020, t, i * .3, 1.2)
            dinero(fr, t, 'HASTA $4,000', 540, 760, D * .45)
    return draw


def es_barco(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_mar())
        titulo(fr, t, 'PAQUETES DEL *MAR*', 96, 420); numero(fr, t, 5)
        fuego(fr, 760, 760, t)
        golpe(fr, '[¡BOOM!]', 760, 620, t, .1, 90, 6, D * .4)
        for k, (x, y) in enumerate(((300, 1080), (520, 1180), (880, 1120))):
            R.put(fr, paquete(), x, y + math.sin(t * 3 + k) * 12, 1, 1, rot=math.sin(t * 2 + k) * 10, anchor=(65, 50))
            if int(t * 4 + k) % 2: E.destello(fr, x + 40, y - 40, t, k * .2, .9)
        ax = 1100 - ((t * 260) % 1400)
        R.put(fr, aleta(), ax, 1300, 1, 1, anchor=(70, 110))
        E.GU(fr, 160, 1000 + 20 * math.sin(t * 2), .42, 'grito' if ax < 500 else 'feliz', boca=.8 if ax < 500 else .3, pose='celebra', brazos=1., mira=(1, 0))
        dinero(fr, t, '$2,000', 540, 760, D * .4)
    return draw


def es_cierre(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_boveda())
        titulo(fr, t, '¿CUÁL VAS *PRIMERO*?', 100, 420)
        lluvia(fr, t, 8)
        golpe(fr, '[¡GUÁRDALO!]', 540, 760, t, .15, 100, -6)
        E.GU(fr, 300, G + 10 - abs(math.sin(t * 8)) * 18, .56, 'feliz', boca=.6, pose='celebra', brazos=.5 + .5 * math.sin(t * 8), mira=(1, 0))
        E.FL(fr, 860, G + 30, .5, 'guino', gafas=1, cuello=.3, ala='senala', flip=True, sy=.5 * idle(t, 5))
    return draw
