"""Escenas de caricatura 8 (V2 Lote 1, 30-nov-2026): ESCENARIO COMPLETO.
Prueba de estilo: cada escena ocupa toda la pantalla (1080x1920), sin el fondo de atardecer.
Todo dibujado, sin logos ni marcas. Piso de los personajes: G (1165)."""
import math
from PIL import Image, ImageDraw
import caricatura2 as C
import escenas2 as E
import escenas4 as B
from caricatura import OUT, SS
from caricatura2 import L2, PINK, PINK_L, ORANGE, CREAM, GOLD, WHITE, CYAN, RED
from escenas4 import mk, S, cl, pr, eo, eb, idle, golpe, sombra, G, FLA

R = None
VERDE_PW = (70, 200, 110); VERDE_PW_D = (30, 120, 70)


def lleno(fr, im):
    """Fondo de escenario completo: la imagen cubre toda la pantalla."""
    R.put(fr, im, 540, 1920, 1, 1, anchor=(540, 1920))


_tp = {}
def titulo(fr, t, txt, size=96, y=300, t0=.05):
    """Título sobre un panel oscuro para que se lea encima del escenario."""
    k = (txt, size)
    if k not in _tp:
        im = R.rich(txt, R.F('title', size), R.W - 2 * R.MX - 60)
        pad = 34
        pan = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
        ImageDraw.Draw(pan).rounded_rectangle((0, 0, pan.width - 1, pan.height - 1), 36, fill=(26, 16, 48, 225))
        pan.alpha_composite(im, (pad, pad)); _tp[k] = pan
    R.anim_in(fr, _tp[k], R.CX, y, t, t0, 'up')


def palmera(c, x, base, h, lado=1):
    pts = [(x, base), (x + 18 * lado, base - h * .35), (x + 40 * lado, base - h * .7), (x + 70 * lado, base - h)]
    c.curva(pts, 26, (150, 100, 70))
    tx, ty = pts[-1]
    for a in (-160, -120, -70, -25, 15, 60):
        r = math.radians(a)
        ex, ey = tx + math.cos(r) * 170, ty + math.sin(r) * 90 + 40
        mx, my = tx + math.cos(r) * 90, ty + math.sin(r) * 40 - 30
        c.poli([(tx, ty), (mx, my - 18), (ex, ey), (mx, my + 18)], (60, 170, 100), ow=5)
    c.elipse(tx, ty, 22, 22, (120, 80, 50), ow=4)


def bg_villa():
    """Villa de Vespucci Island al atardecer, con garaje abierto. 1080x1920."""
    def f():
        c = L2(1080, 1920)
        cielo = [(255, 214, 150), (255, 178, 150), (236, 140, 170), (150, 110, 200)]
        for i in range(60):                                         # cielo en franjas suaves
            u = i / 59; k = min(2, int(u * 3)); v = u * 3 - k
            col = tuple(int(cielo[3 - k][j] + (cielo[2 - k][j] - cielo[3 - k][j]) * v) for j in range(3))
            c.rrect(-10, i * 12, 1090, i * 12 + 14, 0, col, ow=0)
        c.elipse(820, 420, 110, 110, (255, 236, 170), ow=0)        # sol
        for x, y, w in ((180, 230, 150), (640, 160, 120), (900, 280, 100)):
            c.elipse(x, y, w, w * .32, (255, 240, 236), ow=4); c.elipse(x + w * .45, y - 10, w * .5, w * .25, (255, 240, 236), ow=4)
        c.rrect(-10, 600, 1090, 720, 0, (70, 120, 200), ow=0)      # mar
        for k in range(12): c.linea([((k * 211) % 1040, 630 + (k * 37) % 70), ((k * 211) % 1040 + 60, 630 + (k * 37) % 70)], 5, (190, 226, 255), ow=0)
        c.rrect(-10, 700, 1090, 1170, 0, (120, 196, 120), ow=0)    # jardín
        # villa
        c.rrect(110, 520, 980, 1000, 14, (250, 238, 226), ow=7)
        c.poli([(80, 540), (545, 400), (1010, 540)], (214, 110, 90), ow=7)
        for x in (160, 330):
            c.rrect(x, 600, x + 120, 720, 10, (120, 196, 230), ow=6); c.linea([(x + 60, 600), (x + 60, 720)], 5, OUT)
        c.rrect(170, 800, 300, 1000, 10, (150, 96, 70), ow=6); c.elipse(278, 905, 8, 8, GOLD, ow=3)
        # garaje abierto, interior oscuro
        c.rrect(470, 620, 960, 1000, 12, (230, 214, 204), ow=7)
        c.rrect(500, 660, 930, 1000, 6, (46, 34, 70), ow=6)
        c.rrect(500, 660, 930, 700, 4, (200, 190, 186), ow=5)      # puerta enrollada arriba
        c.linea([(500, 680), (930, 680)], 4, OUT)
        c.elipse(715, 640, 34, 14, (255, 220, 120), ow=4)          # lámpara
        palmera(c, 60, 1060, 520, 1)
        palmera(c, 1030, 1020, 460, -1)
        for x in (360, 420, 1000): c.elipse(x, 1000, 60, 34, (70, 160, 90), ow=5)
        # piso: entrada de autos hasta abajo
        c.rrect(-10, 1000, 1090, 1920, 0, (214, 204, 214), ow=0)
        c.linea([(-10, 1000), (1090, 1000)], 7, OUT)
        for y in range(1060, 1920, 120):
            c.linea([(-10, y), (1090, y)], 4, (190, 178, 196), ow=0)
            for x in range(0 if (y // 120) % 2 else 90, 1080, 180): c.linea([(x, y), (x, y + 120)], 4, (190, 178, 196), ow=0)
        c.rrect(-10, 1500, 1090, 1920, 0, (110, 186, 116), ow=0)   # pasto de abajo
        c.linea([(-10, 1500), (1090, 1500)], 7, OUT)
        for k in range(26):
            x = (k * 97) % 1080; y = 1540 + (k * 53) % 340
            c.linea([(x, y), (x + 8, y - 26)], 5, (70, 150, 80), ow=0); c.linea([(x + 14, y), (x + 14, y - 30)], 5, (70, 150, 80), ow=0)
        for x, col in ((130, PINK), (300, GOLD), (820, (255, 120, 90)), (960, PINK_L)):
            c.elipse(x, 1600, 22, 22, col, ow=4); c.elipse(x, 1600, 8, 8, GOLD, ow=0)
        return c.fin()
    return mk('pw_villa', f)


def eclipse_verde():
    """Deportivo verde de los 90 (dibujo propio, sin marcas). 780x270, ruedas en (170,232) y (620,232)."""
    def f():
        c = L2(780, 270)
        for wx in (170, 620): c.elipse(wx, 228, 72, 64, (16, 10, 30), ow=0)
        body = [(40, 236), (30, 176), (70, 150), (200, 134), (300, 84), (440, 74), (540, 110), (680, 140), (750, 170), (764, 236)]
        c.poli(body, VERDE_PW)
        c.d.polygon(c.P([(312, 96), (440, 86), (520, 118), (470, 140), (300, 142)]), fill=(0, 0, 0, 0))
        c.d.line(c.P([(312, 96), (440, 86), (520, 118), (470, 140), (300, 142), (312, 96)]), fill=OUT, width=5 * SS, joint='curve')
        c.curva([(110, 200), (330, 160), (520, 170), (720, 196)], 12, (150, 120, 220), ow=0)   # gráfico lateral morado
        c.curva([(140, 214), (360, 178), (560, 186), (730, 208)], 6, (90, 220, 255), ow=0)
        c.poli([(20, 132), (140, 124), (142, 140), (28, 148)], VERDE_PW_D, ow=4)               # alerón
        c.linea([(92, 140), (104, 160)], 6, OUT)
        c.poli([(690, 166), (748, 182), (746, 192), (688, 178)], CREAM, ow=3)
        c.elipse(48, 200, 8, 14, RED, ow=3)
        c.linea([(80, 236), (744, 236)], 6, OUT)
        return c.fin()
    return mk('pw_eclipse', f)


def coche(fr, t, cx, base, sc, giro=0.):
    sombra(fr, cx, base + 2, 760 * sc)
    R.put(fr, eclipse_verde(), cx, base, sc, sc, anchor=(390, 236))
    f = lambda px, py: (cx + (px - 390) * sc, base + (py - 236) * sc)
    for wx in (170, 620):
        R.put(fr, S('rueda', 64), f(wx, 232)[0], f(wx, 232)[1], sc * .86, sc * .86, rot=-giro % 360, anchor=(70, 70))


# =================================================================== 1 · GANCHO
def pw_hook(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_villa())
        titulo(fr, t, '¿EL COCHE DE *PAUL WALKER*?', 92, 420, .0)
        q = eo(pr(t, .1, .5))
        coche(fr, t, 715, 1000 - 6, .54 + .02 * math.sin(t * 2), 0)
        for i, (x, y) in enumerate(((600, 880), (840, 860), (720, 930))): E.destello(fr, x, y, t, i * .33, 1.1)
        E.GU(fr, 240, G + 10, .62, 'asombro' if t > .5 else 'feliz', boca=.8, pose='senala', brazos=1., mira=(1, 0), sy=.62 * idle(t, 8, .025))
        E.FL(fr, 940, G + 30, .5, 'feliz', gafas=1, cuello=.3, ala='cadera', flip=True, sy=.5 * idle(t, 5))
        golpe(fr, '[¡ES ÉL!]', 330, 760, t, .6, 70, 8)
    return draw


# =================================================================== FONDOS EXTRA
def bg_mapa():
    """Mar con islas: Vespucci Island y Vice Beach. 1080x1920."""
    def f():
        c = L2(1080, 1920)
        c.rrect(-10, -10, 1090, 1930, 0, (64, 132, 210), ow=0)
        for k in range(40):
            x = (k * 233) % 1060; y = 120 + (k * 149) % 1700
            c.linea([(x, y), (x + 50, y)], 5, (150, 200, 245), ow=0)
        c.poli([(-10, 560), (260, 520), (380, 640), (360, 900), (420, 1180), (300, 1500), (-10, 1560)], (240, 214, 160), ow=7)   # Vice Beach (costa)
        c.poli([(-10, 600), (210, 570), (310, 670), (290, 900), (350, 1170), (250, 1450), (-10, 1500)], (120, 190, 120), ow=0)
        c.poli([(560, 700), (760, 640), (930, 720), (960, 900), (860, 1080), (640, 1100), (540, 960)], (240, 214, 160), ow=7)  # isla
        c.poli([(600, 730), (760, 680), (890, 740), (910, 890), (830, 1040), (650, 1060), (580, 940)], (120, 190, 120), ow=0)
        c.linea([(370, 860), (560, 860)], 22, (200, 196, 210))                                                                  # puente
        c.linea([(370, 860), (560, 860)], 4, (150, 140, 170), ow=0)
        for x, y in ((650, 800), (840, 790), (700, 980), (860, 960)): c.rrect(x - 24, y - 18, x + 24, y + 18, 5, (250, 238, 226), ow=4)
        return c.fin()
    return mk('pw_mapa', f)


def bg_garaje():
    """Interior del garaje de la villa. 1080x1920. Piso de los personajes en G."""
    def f():
        c = L2(1080, 1920)
        c.rrect(-10, -10, 1090, 1170, 0, (92, 84, 130), ow=0)
        for x in range(0, 1080, 120): c.linea([(x, -10), (x, 1170)], 4, (82, 74, 118), ow=0)
        c.rrect(60, 640, 360, 900, 8, (176, 132, 96), ow=6)                         # tablero de herramientas
        for i, (x, y) in enumerate(((110, 700), (180, 700), (250, 700), (310, 700), (120, 800), (220, 800), (300, 800))):
            col = (GOLD, (210, 210, 228), RED, (90, 200, 230), (210, 210, 228), GOLD, PINK)[i]
            c.rrect(x - 14, y - 36, x + 14, y + 36, 6, col, ow=4)
        c.rrect(760, 600, 1040, 900, 6, (130, 96, 80), ow=6)                         # repisa
        for y in (690, 790): c.linea([(760, y), (1040, y)], 6, OUT)
        for x, y, col in ((800, 660, RED), (860, 650, (90, 200, 230)), (930, 760, GOLD), (990, 750, (120, 200, 120)), (820, 860, PINK)):
            c.rrect(x - 22, y - 26, x + 22, y + 26, 6, col, ow=4)
        c.elipse(540, 300, 160, 40, (255, 230, 150), ow=5)                           # lámpara
        c.linea([(540, -10), (540, 262)], 6, OUT)
        c.rrect(-10, 1150, 1090, 1930, 0, (150, 150, 170), ow=0)
        c.linea([(-10, 1150), (1090, 1150)], 7, OUT)
        for x, y, r in ((230, 1300, 60), (760, 1420, 80), (480, 1680, 50)): c.elipse(x, y, r, r * .35, (120, 120, 140), ow=0)
        for y in (1350, 1600, 1850): c.linea([(-10, y), (1090, y)], 4, (134, 134, 156), ow=0)
        return c.fin()
    return mk('pw_garaje', f)


def serpiente(fase=0):
    """Serpiente asomada, 220x300, base en (110,300)."""
    def f():
        c = L2(220, 300)
        c.curva([(110, 300), (60, 240), (160, 180), (100, 110)], 46, (150, 90, 210))
        for p in ((84, 262), (122, 214), (130, 160)): c.elipse(*p, 10, 8, GOLD, ow=0)
        c.elipse(104, 90, 62, 46, (150, 90, 210), ow=6)
        for x in (82, 126): c.elipse(x, 78, 14, 16, WHITE, ow=4); c.elipse(x + 3, 80, 6, 8, OUT, ow=0)
        if fase: c.linea([(104, 128), (104, 160), (92, 172)], 5, RED, ow=0); c.linea([(104, 160), (116, 172)], 5, RED, ow=0)
        return c.fin()
    return mk(('pw_serp', fase), f)


def vidrios(fr, x, y, t, t0):
    q = pr(t, t0, .6)
    if q <= 0 or q >= 1: return
    d = ImageDraw.Draw(fr)
    for k in range(9):
        a = k * 40; r = 30 + 220 * eo(q)
        px = x + math.cos(math.radians(a)) * r; py = y + math.sin(math.radians(a)) * r * .6 + 160 * q * q
        d.polygon([(px, py - 14), (px + 12, py + 8), (px - 10, py + 6)], fill=(210, 240, 255, int(255 * (1 - q))))


def humo(fr, x, y, t, t0):
    for k in range(5):
        u = ((t - t0) * 1.4 + k * .2) % 1
        if t < t0: return
        d = ImageDraw.Draw(fr); r = 20 + 50 * u
        d.ellipse((x - 120 * u - r, y - 40 * u - r, x - 120 * u + r, y - 40 * u + r), fill=(230, 226, 240, int(200 * (1 - u))))


# =================================================================== 2 · DÓNDE
def pw_mapa(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_mapa())
        titulo(fr, t, '*VESPUCCI* ISLAND', 92, 420)
        R.anim_in(fr, E.pil('VESPUCCI ISLAND', 40, bg=(74, 38, 120)), 760, 620, t, .35, 'pop', .25)
        u = pr(t, .5, .4)
        if u > 0:
            d = ImageDraw.Draw(fr); px, py = 760, 880
            for j in (0, .5):
                r = (t + j) % 1.0
                d.ellipse((px - 60 - 70 * r, py - 24 - 34 * r, px + 60 + 70 * r, py + 24 + 34 * r), outline=(255, 60, 90, int(255 * (1 - r))), width=8)
            R.put(fr, S('pin', PINK, 70), px, py - 40 + (1 - eo(u)) * -190 - abs(math.sin(t * 6)) * 14, 1.3 * eb(u), 1.3 * eb(u), anchor=(35, 90))
        w = eo(cl((t - .3) / max(.6, D * .6)))
        gx, gy = 120 + (560 - 120) * w, 1130 - 270 * w
        E.GU(fr, gx, gy - abs(math.sin(t * 11)) * 14, .3, 'feliz', boca=.5, pose='celebra', brazos=1.)
        E.FL(fr, 170, 1200, .4, 'guino' if t > D * .5 else 'feliz', gafas=1, cuello=.3, ala='senala', flip=False, sy=.4 * idle(t, 5))
        R.pop_burbuja(fr, E.bub('Tranquilo, yo sé dónde está', 0, 40), 330, 760, t, .4, D)
    return draw


# =================================================================== 3 · ENTRA
def pw_entra(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_villa())
        titulo(fr, t, 'HASTA EL *GARAJE*', 96, 420)
        coche(fr, t, 715, 994, .54, 0)
        w = eo(cl((t - .2) / max(.8, D * .7)))
        gx = 120 + 480 * w; gy = G + 10 - abs(math.sin(t * 9)) * 26
        sombra(fr, gx, G + 14, 170)
        E.GU(fr, gx, gy, .5, 'concentrado' if w < .95 else 'feliz', boca=0, pose='pecho', brazos=1., mira=(1, 0), rot=math.sin(t * 9) * 6)
        R.pop_burbuja(fr, E.bub('Shhh...', 0, 46), max(220, gx - 30), 860, t, .3, D * .7)
        E.FL(fr, 960, G + 30, .46, 'feliz', gafas=1, cuello=.3 + .2 * math.sin(t * 6), ala='cadera', flip=True, sy=.46 * idle(t, 7))
    return draw


# =================================================================== 4 · PUENTE
def pw_puente(s):
    D = s['dur']; rompe = s.get('t_rompe', D * .3); arranca = s.get('t_arranca', D * .65)
    def draw(fr, t):
        lleno(fr, bg_garaje())
        titulo(fr, t, 'VENTANA Y *PUENTE*', 96, 420)
        tiembla = 6 * math.sin(t * 60) if t > arranca else 0
        coche(fr, t, 600 + tiembla, G - 20, .82, 0)
        vidrios(fr, 640, 1000, t, rompe)
        golpe(fr, '[¡CRASH!]', 560, 830, t, rompe, 84, -8, arranca - .1)
        if t > arranca:
            humo(fr, 300, 1100, t, arranca)
            golpe(fr, '[¡BRRUM!]', 760, 830, t, arranca, 84, 6)
        E.GU(fr, 950, G + 10, .48, 'grito' if rompe < t < arranca else ('orgullo' if t > arranca else 'concentrado'), boca=.8 if t > rompe else 0, pose='celebra' if t > arranca else 'pecho', brazos=1., mira=(-1, 0), flip=True, sy=.48 * idle(t, 9))
    return draw


# =================================================================== 5 · CAJUELA
def pw_cajuela(s):
    D = s['dur']; sale = s.get('t_sale', D * .55)
    def draw(fr, t):
        lleno(fr, bg_garaje())
        titulo(fr, t, 'YA ES *TUYO*... ¿O NO?', 92, 420)
        coche(fr, t, 640, G - 20, .82, 0)
        if t > sale:
            u = eb(pr(t, sale, .35))
            R.put(fr, serpiente(int(t * 6) % 2), 360, 1000, u, u, rot=math.sin(t * 5) * 8, anchor=(110, 300))
            golpe(fr, '[¡SSSS!]', 330, 700, t, sale + .1, 76, -6)
        asust = t > sale
        E.GU(fr, 150 - (60 * eo(pr(t, sale, .4)) if asust else 0), G + 10 - (abs(math.sin(t * 14)) * 40 if asust else 0), .46,
             'grito' if asust else 'feliz', boca=1. if asust else .4, pose='celebra' if asust else 'pecho', brazos=1., mira=(1, 0), sudor=asust)
        E.FL(fr, 970, G + 30, .44, 'guino' if asust else 'feliz', gafas=1, cuello=.4, ala='cadera', flip=True, sy=.44 * idle(t, 5))
        if asust: R.pop_burbuja(fr, E.bub('Te dije: con cuidado', 0, 40), 760, 830, t, sale + .4, D)
    return draw


# =================================================================== 6 · PREGUNTA
def pw_pregunta(s):
    D = s['dur']
    def draw(fr, t):
        lleno(fr, bg_villa())
        titulo(fr, t, '¿QUÉ COCHE DE *PELÍCULA* BUSCARÍAS?', 84, 420)
        x = 715 - 900 * eo(pr(t, .3, max(.8, D * .6)))
        coche(fr, t, x, 994, .54, t * 900)
        if t > .3: humo(fr, x + 240, 970, t, .3)
        E.GU(fr, 300, G + 10 - abs(math.sin(t * 8)) * 20, .56, 'feliz', boca=.6, pose='celebra', brazos=.5 + .5 * math.sin(t * 8), mira=(1, 0))
        R.put(fr, serpiente(int(t * 6) % 2), 300, G - 230, .5, .5, rot=math.sin(t * 4) * 10, anchor=(110, 300))
        golpe(fr, '[¿EH?]', 420, 760, t, D * .5, 60, 8)
        E.FL(fr, 930, G + 30, .5, 'feliz', gafas=1, cuello=.3, ala='senala', flip=True, sy=.5 * idle(t, 5))
    return draw
