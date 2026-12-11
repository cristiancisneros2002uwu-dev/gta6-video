"""Escenas 3D (td_*): fondo = cuadros 3D low poly renderizados con Blender (escenas3d/<toma>/NNNN.jpg),
encima los textos de marca (título, píldoras, golpes y globos) como en escenas10.
V2 Lote 2 · ¿Primer DLC de GTA 6? versión 3D (11-dic-2026). Todo de diseño propio: coches, ciudad,
Flami y Gus en 3D; el cantante es una silueta genérica sin rasgos."""
import os, math
from functools import lru_cache
from PIL import Image
import escenas2 as E
import escenas8 as P
from escenas4 import pr, eb, golpe

R = None
titulo = P.titulo
DIR = os.environ.get("ESCENAS3D", os.path.join(os.path.dirname(__file__), "..", "escenas3d"))


@lru_cache(maxsize=4)
def _cuadro(toma, f):
    d = os.path.join(DIR, toma)
    p = os.path.join(d, f"{f:04d}.jpg")
    if not os.path.exists(p):                      # si falta (pasada de 15 fps), usa el vecino más cercano
        for k in range(1, 30):
            for g in (f - k, f + k):
                q = os.path.join(d, f"{g:04d}.jpg")
                if g >= 1 and os.path.exists(q):
                    p = q
                    break
            else:
                continue
            break
    return Image.open(p).convert("RGBA").resize((1080, 1920), Image.LANCZOS)


def fondo3d(fr, toma, t):
    im = _cuadro(toma, 1 + int(round(t * 30)))
    R.put(fr, im, 540, 1920, 1, 1, anchor=(540, 1920))


def td_hook(s):
    def draw(fr, t):
        fondo3d(fr, "hook", t)
        titulo(fr, t, '¿YA PREPARASTE TU *CARTERA*?', 92, 420, .0)
        golpe(fr, '[¡BOOM!]', 760, 700, t, .25, 100, 6)
    return draw


def td_persec(s):
    D = s['dur']; t_boom = 52 / 30
    def draw(fr, t):
        fondo3d(fr, "persec", t)
        titulo(fr, t, '¿PRIMER *DLC* DE GTA 6?', 100, 420, .0)
        golpe(fr, '[¡BOOM!]', 300, 760, t, t_boom, 88, -8)
    return draw


def td_show(s):
    D = s['dur']; t_fuego = 61 / 30
    def draw(fr, t):
        fondo3d(fr, "show", t)
        titulo(fr, t, '*THE WEEKND* ABRIÓ LOS GAME AWARDS', 84, 300, .0)
        R.anim_in(fr, E.pilg('MY ONLY VICE · SUENA AL FINAL', 44, 30, 12), 540, 500, t, D * .45, 'pop', .3)
        golpe(fr, '[¡FUUUSH!]', 830, 680, t, t_fuego, 76, 8, t_fuego + 1.2)
    return draw


def td_trofeo(s):
    def draw(fr, t):
        fondo3d(fr, "trofeo", t)
        titulo(fr, t, '*JUEGO DEL AÑO*', 112, 400, .0)
        golpe(fr, '[¡GOTY!]', 800, 640, t, .4, 90, 8)
    return draw


def td_planes(s):
    t_cal = 70 / 30
    def draw(fr, t):
        fondo3d(fr, "planes", t)
        titulo(fr, t, 'EXPANSIONES EN PLANES', 90, 400, .0)
        if t > t_cal:
            R.anim_in(fr, E.pilg('SIN FECHA... TODAVÍA', 48, 30, 12), 540, 560, t, t_cal + .15, 'pop', .3)
        R.pop_burbuja(fr, E.bub('Hmm... sospechoso', 0, 44), 330, 1020, t, .3, t_cal - .1)
    return draw


def td_mansion(s):
    D = s['dur']; t_pin = .5
    def draw(fr, t):
        fondo3d(fr, "mansion", t)
        titulo(fr, t, 'SU MANSIÓN *REAL* ESTÁ EN EL JUEGO', 82, 330, .0)
        R.anim_in(fr, E.pil('PEACOCK ESTATES', 44, bg=(74, 38, 120)), 540, 560, t, t_pin + .2, 'pop', .25)
        R.pop_burbuja(fr, E.bub('Tranquilo, yo sé dónde está', 0, 40), 760, 1060, t, .3, D)
    return draw


def td_cierre(s):
    def draw(fr, t):
        fondo3d(fr, "cierre", t)
        titulo(fr, t, '¿QUÉ PERSONAJE *QUIERES*?', 96, 420, .0)
        R.anim_in(fr, E.pilg('DÍMELO EN COMENTARIOS', 46, 30, 12), 540, 640, t, .5, 'pop', .3)
        golpe(fr, '[¡BOOM!]', 230, 880, t, .3, 80, -8, 1.4)
    return draw
