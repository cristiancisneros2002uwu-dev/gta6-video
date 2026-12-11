"""Tomas 3D del video ¿Primer DLC de GTA 6? (versión 3D).
Uso: python3 shots.py <toma> build|frames f1,f2,...|render
Salida: /home/claude/escena3d/dlc/out/<toma>/0001.jpg ..."""
import sys, os, math, random, time
sys.path.insert(0, os.path.dirname(__file__))
import bpy
from mathutils import Vector
from lib3d import *

OUT = "/home/claude/escena3d/dlc/out"
NFR = dict(hook=60, persec=122, show=176, trofeo=96, planes=140, mansion=128, cierre=114)


def sirens(M):
    M["sirr"] = mat("sirr", (1, 0, 0), 0.3, emit=(1, 0.02, 0.02), estr=0)
    M["sirb"] = mat("sirb", (0, 0.2, 1), 0.3, emit=(0.05, 0.25, 1), estr=0)
    for f in range(1, 200, 4):
        on = (f // 4) % 2
        key_emit(M["sirr"], f, 40 if on else 0)
        key_emit(M["sirb"], f, 0 if on else 40)
    for m in (M["sirr"], M["sirb"]):
        for fc in m.node_tree.animation_data.action.fcurves if hasattr(m.node_tree.animation_data.action, "fcurves") else []:
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT"


def bob(o, f0, f1, amp=0.12, period=10, base=None):
    base = base or o.location.copy()
    f = f0
    while f <= f1:
        keyloc(o, f, base + Vector((0, 0, amp * abs(math.sin(math.pi * (f - f0) / period)))))
        f += max(1, period // 4)


def flap(wing, f0, f1, sign, period=8, amp=50):
    f = f0
    while f <= f1:
        keyrot(wing, f, (0, sign * math.radians(amp * (0.5 + 0.5 * math.sin(2 * math.pi * (f - f0) / period))), 0))
        f += 2


def chomp(jaw, f0, f1, period=6, amp=28):
    f = f0
    while f <= f1:
        keyrot(jaw, f, (math.radians(amp * (0.5 + 0.5 * math.sin(2 * math.pi * (f - f0) / period))), 0, 0))
        f += 2


# =========================================================== tomas
def hook():
    M = std_mats(); world()
    city(M, 120, ystart=-15)
    orange = mat("paint", (1.0, 0.38, 0.04), 0.22, 0.35, coat=1.0)
    c, w = car("hero", orange, M, loc=(1.2, 9, 0), rotz=math.radians(25))
    explosion((1.2, 9, 0.8), 8, 1.6, 26)
    keyscale(c, 7, 1); keyscale(c, 9, 0.001)
    burnt = mat("burnt", (0.02, 0.02, 0.02), 0.9)
    cb, _ = car("burnt", burnt, M, loc=(1.2, 9, 0), rotz=math.radians(25))
    keyscale(cb, 1, 0.001); keyscale(cb, 8, 0.001); keyscale(cb, 10, 1)
    g, body, head, jaw, arms = gus("gus", (-1.3, 1.2, 0.0), math.radians(-20), 1.0)
    chomp(jaw, 1, 60, 8, 20)
    keyrot(arms[1], 1, (math.radians(-70), 0, 0))
    # cartera
    leather = mat("leather", (0.45, 0.22, 0.08), 0.6)
    wal = empty("wallet", (-0.8, 0.75, 1.45)); wal.rotation_euler = (0, 0, math.radians(-25))
    box("wb", (0, 0, 0), (0.5, 0.12, 0.34), leather, 0.03, parent=wal)
    lid = empty("lid", (0, -0.06, 0.17)); lid.parent = wal
    box("wl", (0, -0.02, 0.0), (0.5, 0.04, 0.3), leather, 0.02, parent=lid)
    keyrot(lid, 1, (0, 0, 0)); keyrot(lid, 12, (math.radians(-110), 0, 0))
    moth = mat("moth", (0.55, 0.5, 0.45), 0.8)
    rnd = random.Random(3)
    for i in range(5):
        m = empty("moth", (-0.8, 0.7, 1.6))
        for sx in (-1, 1):
            box("mw", (sx * 0.09, 0, 0), (0.16, 0.12, 0.01), moth, rot=(0, sx * 0.4, 0), parent=m)
        keyscale(m, 1, 0.001); keyscale(m, 11 + i * 3, 0.001); keyscale(m, 13 + i * 3, 1)
        keyloc(m, 12 + i * 3, (-0.8, 0.7, 1.6))
        keyloc(m, 60, (-0.8 + rnd.uniform(-1.2, 1.2), 0.7 + rnd.uniform(-0.5, 0.5), 3.4 + rnd.uniform(0, 1)))
    light("AREA", (-3, -2, 4), 500, (1, 0.85, 0.75), 3, rot=(math.radians(50), 0, math.radians(-40)))
    light("SUN", (0, 0, 10), 0.3, (0.55, 0.65, 1.0), rot=(math.radians(55), 0, math.radians(30)))
    cam, tgt = camera(28)
    keyloc(cam, 1, (0.4, -6.8, 1.7)); keyloc(cam, 60, (0.3, -6.0, 1.65))
    keyloc(tgt, 1, (0.4, 6, 2.0)); keyloc(tgt, 60, (0.4, 6, 2.0))
    shake(cam, 8, 14, 0.18)
    return NFR["hook"]


def persec():
    M = std_mats(); world(); sirens(M)
    city(M, 200, ystart=-60, seed=11)
    orange = mat("paint", (1.0, 0.38, 0.04), 0.22, 0.35, coat=1.0)
    pol = mat("polpaint", (0.02, 0.02, 0.03), 0.25, 0.3, coat=1.0)
    N = NFR["persec"]
    Y0, Y1 = 34, -14
    c, w = car("hero", orange, M, loc=(0, Y0, 0))
    keyloc(c, 1, (0.0, Y0, 0)); keyloc(c, N, (-0.4, Y1, 0)); linear(c)
    spin_wheels(w, 1, N, Y0 - Y1)
    g, gb, gh, gj, ga = gus("gus", (0, 0.6, 0.62), 0, 0.42)          # Gus de copiloto asomado
    g.parent = c
    keyrot(ga[0], 1, (0, 0, math.radians(-150)))
    chomp(gj, 1, N, 6, 30)
    for k, (dx, lag) in enumerate(((1.8, 6.5), (-1.9, 12))):
        p, pw = car(f"pol{k}", pol, M, police=True, loc=(dx, Y0 + lag, 0))
        keyloc(p, 1, (dx, Y0 + lag, 0)); keyloc(p, N, (dx * 0.8, Y1 + lag * 0.85, 0)); linear(p)
        spin_wheels(pw, 1, N, Y0 - Y1)
    blue = mat("bluepaint", (0.05, 0.2, 0.9), 0.25, 0.3, coat=1.0)
    pc, _ = car("parked", blue, M, loc=(-3.9, 6, 0), rotz=math.radians(180))
    explosion((-3.9, 6, 0.8), 52, 1.4, 26)
    keyscale(pc, 51, 1); keyscale(pc, 53, 0.001)
    light("SUN", (0, 0, 10), 0.3, (0.55, 0.65, 1.0), rot=(math.radians(55), 0, math.radians(30)))
    cam, tgt = camera(26)
    keyloc(cam, 1, (1.6, Y0 - 6.2, 1.15)); keyloc(cam, N, (1.2, Y1 - 6.2, 1.1)); linear(cam)
    keyloc(tgt, 1, (0.1, Y0 + 3, 1.3)); keyloc(tgt, N, (-0.3, Y1 + 3, 1.3)); linear(tgt)
    kl = light("AREA", (0, -3, 4), 900, (1, 0.85, 0.75), 4, rot=(math.radians(60), 0, 0), shadow=False)
    kl.parent = cam; kl.location = (0, 2, 0); kl.rotation_euler = (0, 0, 0)
    pass
    return N


def stage_set(M, crowd=True):
    floor = mat("stagefloor", (0.02, 0.02, 0.03), 0.15, 0.2)
    box("floor", (0, 0, -0.1), (40, 40, 0.2), floor)
    box("riser", (0, 3, 0.4), (14, 6, 0.8), mat("riser", (0.05, 0.04, 0.08), 0.3, 0.3))
    edge = mat("edge", (1, 0.3, 0.7), 0.3, emit=(1, 0.2, 0.6), estr=8)
    box("edge", (0, -0.02, 0.8), (14, 0.08, 0.06), edge)
    # pantalla de atardecer (degradado emisivo)
    scr = bpy.data.materials.new("screen"); scr.use_nodes = True
    nt = scr.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], ramp.inputs[0])
    ramp.color_ramp.elements[0].color = (1.0, 0.35, 0.05, 1); ramp.color_ramp.elements[1].color = (0.35, 0.05, 0.45, 1)
    e2 = ramp.color_ramp.elements.new(0.45); e2.color = (1.0, 0.15, 0.45, 1)
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"]); em.inputs["Strength"].default_value = 1.1
    nt.links.new(em.outputs[0], out.inputs[0])
    box("screen", (0, 6.2, 5), (13, 0.2, 9), scr)
    sun = mat("sunscr", (1, 0.85, 0.3), 0.5, emit=(1, 0.8, 0.25), estr=1.3)
    cyl("sun", (0, 6.05, 3.4), 2.6, 0.1, sun, 48, rot=(math.radians(90), 0, 0))
    stripe = mat("stripe", (0.3, 0.05, 0.35), 0.5, emit=(0.4, 0.05, 0.45), estr=1.5)
    for i in range(4):
        box("stripe", (0, 5.98, 1.6 + i * 0.45), (5.4, 0.05, 0.12 + i * 0.03), stripe)
    truss = mat("truss", (0.15, 0.15, 0.17), 0.4, 0.8)
    for sx in (-1, 1):
        box("tower", (sx * 7.5, 4, 5), (0.5, 0.5, 10), truss)
    box("trusstop", (0, 4, 9.8), (15.5, 0.5, 0.5), truss)
    beams = []
    for i, (x, col) in enumerate(((-5, (1, 0.4, 0.8)), (0, (1, 0.95, 0.8)), (5, (0.4, 0.8, 1)))):
        bm = mat(f"beam{i}", col, 0.5, emit=col, estr=1.5, alpha=0.12)
        piv = empty(f"beampiv{i}", (x, 4, 9.5))
        cone(f"beam{i}", (0, 0, -4.5), 0.15, 1.9, 9, bm, 24, parent=piv)
        beams.append(piv)
        L = light("SPOT", (x, 4, 9.5), 3000, col, 0.3, spot=math.radians(30), shadow=False)
        L.parent = None
        L.rotation_euler = (0, 0, 0)
    if crowd:
        dark = mat("crowd", (0.01, 0.01, 0.015), 0.8)
        rnd = random.Random(5)
        for row in range(2):
            for i in range(16):
                x = -9 + i * 1.2 + rnd.uniform(-0.3, 0.3) + row * 0.4
                y = -2.2 - row * 1.1
                hd = sphere("crowdh", (x, y, 1.25 + rnd.uniform(-0.1, 0.1)), 0.24, dark, 1)
                box("crowdb", (x, y, 0.5), (0.55, 0.35, 1.0), dark)
                if rnd.random() < 0.4:
                    a = box("crowda", (x + 0.22, y, 1.6), (0.12, 0.12, 0.6), dark, rot=(0, rnd.uniform(-0.3, 0.3), 0))
                    keyloc(a, 1, a.location.copy()); keyloc(a, 8, a.location + Vector((0, 0, 0.25)))
                    try:
                        a.animation_data.action.fcurves[0]  # noqa
                    except Exception:
                        pass
                    md = a.animation_data
                    if md and md.action:
                        try:
                            for fc in md.action.fcurves:
                                fc.modifiers.new("CYCLES")
                        except Exception:
                            pass
    return beams


def show():
    M = std_mats(); world((0.005, 0.004, 0.012))
    N = NFR["show"]
    beams = stage_set(M)
    for i, b in enumerate(beams):
        for f in range(1, N + 1, 10):
            keyrot(b, f, (0, math.radians(18 * math.sin(f / 14 + i * 2)), 0))
    # cantante genérico (silueta a contraluz, sin rasgos)
    sil = mat("sil", (0.005, 0.005, 0.008), 0.7)
    s = empty("singer", (0, 2.2, 0.8)); s.scale = (1.5, 1.5, 1.5)
    box("legs", (0, 0, 0.55), (0.45, 0.3, 1.1), sil, 0.03, parent=s)
    box("torso", (0, 0, 1.5), (0.62, 0.34, 0.85), sil, 0.04, parent=s)
    sphere("head", (0, 0, 2.15), 0.24, sil, 2, (1, 1, 1.15), parent=s)
    arm = empty("arm", (0.33, 0, 1.85)); arm.parent = s
    box("arm", (0, 0, -0.32), (0.15, 0.15, 0.68), sil, 0.02, parent=arm)
    box("mic", (0, -0.05, -0.72), (0.08, 0.08, 0.2), sil, parent=arm)
    arm2 = empty("arm2", (-0.33, 0, 1.85)); arm2.parent = s
    box("arm2", (0, 0, -0.32), (0.15, 0.15, 0.68), sil, 0.02, parent=arm2)
    for f in range(1, N + 1, 12):
        keyrot(arm2, f, (0, math.radians(-40 - 50 * (0.5 + 0.5 * math.sin(f / 9))), 0))
        keyrot(arm, f, (math.radians(-150), 0, math.radians(10 * math.sin(f / 7))))
        keyrot(s, f, (0, 0, math.radians(8 * math.sin(f / 15))))
    # columnas de fuego (aparecen a ~35%)
    t_f = int(N * 0.35)
    for x in (-4.5, 4.5):
        explosion((x, 2.5, 0.8), t_f, 0.8, 30)
        flame = mat(f"flame{x}", (1, 0.5, 0.1), 0.8, emit=(1, 0.45, 0.08), estr=0, alpha=0.9)
        key_emit(flame, t_f - 1, 0); key_emit(flame, t_f, 18); key_emit(flame, N, 14)
        fc = cone("flamecol", (x, 2.5, 0.8), 0.6, 0.05, 1, flame, 12)
        keyscale(fc, 1, 0.001); keyscale(fc, t_f - 1, 0.001)
        for f in range(t_f, N + 1, 3):
            h = 3.5 + 1.2 * math.sin(f * 1.7 + x)
            keyscale(fc, f, (1, 1, h))
            keyloc(fc, f, (x, 2.5, 0.8 + h / 2))
    fl, fb, fn, fw = flami("flami", (3.2, 1.0, 0.8), math.radians(-30), 1.15, M)
    flap(fw[0], 1, N, 1, 10, 70); flap(fw[1], 1, N, -1, 10, 70)
    g, gb, gh, gj, ga = gus("gus", (-3.2, 1.0, 0.8), math.radians(30), 1.2)
    bob(gb, 1, N, 0.18, 9)
    keyrot(ga[0], 1, (0, math.radians(150), 0)); keyrot(ga[1], 1, (0, math.radians(-150), 0))
    chomp(gj, 1, N, 9, 26)
    light("AREA", (0, -6, 4), 600, (1, 0.6, 0.8), 6, rot=(math.radians(75), 0, 0), shadow=False)
    cam, tgt = camera(24)
    keyloc(cam, 1, (0, -13.0, 3.4)); keyloc(cam, N, (0, -11.0, 3.1))
    keyloc(tgt, 1, (0, 2, 3.0)); keyloc(tgt, N, (0, 2, 2.8))
    return N


def trofeo():
    M = std_mats(); world((0.005, 0.004, 0.012))
    N = NFR["trofeo"]
    stage_set(M, crowd=False)
    gold = mat("gold", (1.0, 0.7, 0.15), 0.35, 0.6, emit=(1, 0.6, 0.1), estr=0.8)
    ped = mat("ped", (0.03, 0.02, 0.04), 0.3, 0.4)
    box("ped", (0, 1.2, 1.4), (1.6, 1.6, 1.2), ped, 0.04)
    box("pedtrim", (0, 1.2, 2.02), (1.7, 1.7, 0.06), gold, 0.01)
    tr = empty("trophy", (0, 1.2, 2.05))
    lathe("cup", [(0.55, 0), (0.55, 0.12), (0.18, 0.2), (0.12, 0.55), (0.2, 0.7), (0.62, 0.95),
                  (0.75, 1.35), (0.8, 1.75), (0.72, 1.78)], gold, parent=tr)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.32, minor_radius=0.07, location=(sx * 0.78, 0, 1.35), rotation=(math.radians(90), 0, 0))
        h = bpy.context.object; setmat(h, gold); bpy.ops.object.shade_smooth(); h.parent = tr
    star = mat("star", (1, 1, 1), 0.3, emit=(1, 0.95, 0.7), estr=6)
    pass
    keyscale(tr, 1, 0.001); keyscale(tr, 10, 1.15); keyscale(tr, 14, 1.0)
    for f in range(1, N + 1, 8):
        keyrot(tr, f, (0, 0, math.radians(3.2 * f)))
        tr.location.z = 2.05 + 0.12 * math.sin(f / 8); tr.keyframe_insert("location", index=2, frame=f)
    light("SPOT", (0, -2, 9), 6000, (1, 0.9, 0.6), 0.3, rot=(math.radians(-15), 0, 0), spot=math.radians(28), shadow=False)
    light("AREA", (0, -4, 4), 700, (1, 0.9, 0.7), 3, rot=(math.radians(70), 0, 0), shadow=False)
    rnd = random.Random(9)
    cols = [(1, 0.2, 0.6), (0.2, 0.9, 1), (1, 0.85, 0.2), (0.6, 0.3, 1), (1, 1, 1)]
    cms = [mat(f"conf{i}", c, 0.5, emit=c, estr=0.8) for i, c in enumerate(cols)]
    for i in range(110):
        x = rnd.uniform(-6, 6); y = rnd.uniform(-4, 3); z0 = rnd.uniform(6, 12)
        o = box("conf", (x, y, z0), (0.16, 0.08, 0.01), rnd.choice(cms))
        f0 = rnd.randint(1, 20)
        keyloc(o, f0, (x, y, z0)); keyloc(o, N, (x + rnd.uniform(-1, 1), y, z0 - rnd.uniform(5, 9)))
        keyrot(o, f0, (0, 0, 0)); keyrot(o, N, (rnd.uniform(5, 15), rnd.uniform(5, 15), rnd.uniform(0, 6)))
        linear(o)
    fl, fb, fn, fw = flami("flami", (2.3, -1.4, 0), math.radians(-35), 1.1, M)
    flap(fw[0], 1, N, 1, 8, 80); flap(fw[1], 1, N, -1, 8, 80)
    g, gb, gh, gj, ga = gus("gus", (-2.3, -1.5, 0), math.radians(35), 1.15)
    bob(gb, 1, N, 0.35, 8)
    keyrot(ga[0], 1, (0, math.radians(160), 0)); keyrot(ga[1], 1, (0, math.radians(-160), 0))
    chomp(gj, 1, N, 8, 30)
    cam, tgt = camera(26)
    keyloc(cam, 1, (0, -9.6, 3.4)); keyloc(cam, N, (0, -8.4, 3.2))
    keyloc(tgt, 1, (0, 1.2, 2.6)); keyloc(tgt, N, (0, 1.2, 2.6))
    return N


def planes():
    M = std_mats(); world((0.02, 0.015, 0.04))
    N = NFR["planes"]
    wall = mat("wall", (0.16, 0.08, 0.3), 0.8)
    flo = mat("flo", (0.08, 0.05, 0.12), 0.6)
    box("wall", (0, 3, 4), (20, 0.2, 8), wall)
    box("floorr", (0, 0, -0.05), (20, 12, 0.1), flo)
    frame_m = mat("frame", (0.3, 0.16, 0.08), 0.6)
    cork = mat("cork", (0.72, 0.5, 0.3), 0.9)
    box("bframe", (0, 2.85, 3.6), (6.6, 0.12, 3.8), frame_m, 0.03)
    box("cork", (0, 2.77, 3.6), (6.2, 0.06, 3.4), cork)
    ink = mat("ink", (0.05, 0.03, 0.08), 0.5)
    notes = [((-1.9, 4.35), (1.7, 1.25), (0.55, 0.8, 1.0), None),
             ((0.3, 4.6), (1.4, 0.95), (1.0, 0.9, 0.35), "¿DLC?"),
             ((2.2, 4.25), (1.6, 1.0), (1.0, 0.6, 0.75), "¿FECHA?"),
             ((-2.1, 2.6), (1.4, 0.8), (0.6, 0.95, 0.65), "LEONIDA"),
             ((0.2, 2.75), (1.3, 0.9), (0.6, 0.85, 1.0), "EXP"),
             ]
    pins = []
    for i, ((x, z), (w, h), col, t) in enumerate(notes):
        m = mat(f"note{i}", col, 0.7)
        box("note", (x, 2.72, z), (w, 0.03, h), m, rot=(0, math.radians((-1) ** i * 3), 0))
        if t:
            text("nt", t, (x, 2.69, z - 0.05), 0.32 if len(t) < 6 else 0.26, ink, extrude=0.005)
        pins.append((x, 2.66, z + h / 2 - 0.12))
    # mini mapa
    land = mat("land", (0.3, 0.7, 0.35), 0.7)
    box("land", (-2.0, 2.69, 4.25), (1.0, 0.02, 0.6), land, rot=(0, math.radians(20), 0))
    pinm = mat("pinm", (0.9, 0.1, 0.15), 0.4)
    for p in pins:
        sphere("pin", p, 0.07, pinm, 1)
    string = mat("string", (0.85, 0.08, 0.12), 0.6)
    for a, b in ((0, 1), (1, 2), (1, 4), (0, 3)):
        pa, pb = Vector(pins[a]), Vector(pins[b])
        mid = (pa + pb) / 2; d = pb - pa
        o = cyl("str", mid, 0.015, d.length, string, 6, smooth=False)
        o.rotation_euler = (0, math.atan2(d.x, d.z), 0)
    # calendario que aparece a la mitad
    t_cal = int(N * 0.5)
    cal = empty("cal", (1.2, 0.6, 0))
    paper = mat("paper", (0.97, 0.96, 0.93), 0.7)
    red = mat("calred", (0.85, 0.12, 0.15), 0.5)
    box("calb", (0, 0, 1.0), (1.5, 0.1, 1.7), paper, 0.03, parent=cal)
    box("calt", (0, -0.01, 1.75), (1.52, 0.12, 0.35), red, 0.03, parent=cal)
    for sx in (-0.4, 0.4):
        cyl("ring", (sx, -0.02, 1.95), 0.06, 0.25, M["rim"], 12, parent=cal)
    text("calq", "¿?", (0, -0.07, 0.95), 0.85, ink, extrude=0.03, parent=cal)
    keyscale(cal, 1, 0.001); keyscale(cal, t_cal, 0.001); keyscale(cal, t_cal + 6, 1.25); keyscale(cal, t_cal + 10, 1.0)
    for f in range(t_cal, N + 1, 6):
        keyrot(cal, f, (0, math.radians(6 * math.sin(f / 3)), math.radians(-15)))
    fl, fb, fn, fw = flami("flami", (-2.2, -0.2, 0), math.radians(-20), 1.05, M)
    keyrot(fw[1], 1, (0, math.radians(-100), 0))
    for f in range(1, N + 1, 10):
        keyrot(fn, f, (math.radians(8 * math.sin(f / 9)), 0, math.radians(10 * math.sin(f / 13))))
    g, gb, gh, gj, ga = gus("gus", (2.9, -1.3, 0), math.radians(25), 1.0)
    for f in range(1, N + 1, 2):
        keyloc(gb, f, (0.03 * math.sin(f * 2.1), 0, 0.02 * abs(math.sin(f * 1.3))))
    keyrot(ga[0], 1, (math.radians(-60), 0, math.radians(20))); keyrot(ga[1], 1, (math.radians(-60), 0, math.radians(-20)))
    keyrot(gj, 1, (0, 0, 0)); keyrot(gj, t_cal, (0, 0, 0)); keyrot(gj, t_cal + 4, (math.radians(35), 0, 0))
    light("AREA", (0, -4, 6), 900, (1, 0.9, 0.8), 6, rot=(math.radians(45), 0, 0))
    light("POINT", (-4, -2, 3), 300, (1, 0.4, 0.8), 1, shadow=False)
    light("POINT", (4, -2, 3), 300, (0.4, 0.7, 1), 1, shadow=False)
    cam, tgt = camera(24)
    keyloc(cam, 1, (0.4, -9.6, 3.0)); keyloc(cam, N, (0.2, -8.6, 2.9))
    keyloc(tgt, 1, (0.2, 1.5, 2.9)); keyloc(tgt, N, (0.2, 1.5, 2.9))
    return N


def mansion():
    M = std_mats(); world((0.01, 0.015, 0.06))
    N = NFR["mansion"]
    sea = mat("sea", (0.01, 0.03, 0.08), 0.08, 0.2)
    box("sea", (0, 60, -0.3), (200, 80, 0.2), sea)
    sand = mat("deck", (0.55, 0.5, 0.45), 0.6)
    box("lawn", (0, 6, -0.1), (60, 40, 0.2), mat("lawn", (0.06, 0.18, 0.08), 0.8))
    box("deck", (0, 2.5, 0.0), (16, 9, 0.12), sand)
    water = mat("water", (0.1, 0.8, 1.0), 0.05, emit=(0.1, 0.75, 1.0), estr=3)
    box("poolrim", (0, 0.5, 0.1), (8.4, 3.4, 0.2), mat("rim2", (0.9, 0.9, 0.88), 0.5), 0.02)
    box("pool", (0, 0.5, 0.15), (8, 3, 0.12), water)
    wall = mat("villa", (0.92, 0.9, 0.86), 0.5)
    winm = mat("vwin", (1, 0.8, 0.5), 0.3, emit=(1, 0.72, 0.4), estr=3)
    box("v1", (0, 9, 1.8), (14, 6, 3.6), wall, 0.03)
    box("v2", (1.5, 9.5, 5.2), (10, 5, 3.0), wall, 0.03)
    box("roof1", (0, 8.6, 3.7), (15, 7, 0.25), wall)
    box("roof2", (1.5, 9.1, 6.8), (11, 6, 0.25), wall)
    for i in range(5):
        box("vw", (-5 + i * 2.5, 5.97, 1.7), (1.9, 0.05, 2.6), winm)
    for i in range(4):
        box("vw2", (-1.8 + i * 2.2, 6.97, 5.2), (1.6, 0.05, 2.0), winm)
    glass = mat("rail", (0.7, 0.9, 1.0), 0.05, alpha=0.25)
    box("railg", (1.5, 6.7, 4.25), (11, 0.05, 0.9), glass)
    for x in (-7.5, 7.5, -9, 9):
        palm(x, 4 + abs(x) * 0.3, 6.5, 0.6 if x > 0 else -0.6)
    moon = mat("moon", (1, 0.97, 0.85), 0.5, emit=(1, 0.96, 0.85), estr=6)
    sphere("moon", (-9, 70, 20), 4, moon, 2)
    stars = mat("stars", (1, 1, 1), 0.5, emit=(1, 1, 1), estr=8)
    rnd = random.Random(2)
    for i in range(60):
        sphere("st", (rnd.uniform(-60, 60), 95, rnd.uniform(8, 45)), 0.15, stars, 1, smooth=False)
    # pin del mapa
    pinm = mat("pinred", (1, 0.12, 0.3), 0.3, emit=(1, 0.1, 0.3), estr=1.5)
    pin = empty("pin", (0.5, 7.5, 10))
    sphere("pinb", (0, 0, 0.6), 0.6, pinm, 2, parent=pin)
    cone("pint", (0, 0, -0.1), 0.0, 0.5, 1.2, pinm, 24, parent=pin)
    sphere("pinh", (0, -0.5, 0.65), 0.22, mat("pinw", (1, 1, 1), 0.4), 2, parent=pin)
    keyscale(pin, 1, 0.001); keyscale(pin, 14, 0.001); keyscale(pin, 20, 1.2); keyscale(pin, 24, 1)
    for f in range(14, N + 1, 6):
        keyloc(pin, f, (0.5, 7.5, 9.5 + 0.4 * abs(math.sin(f / 6))))
        keyrot(pin, f, (0, 0, math.radians(4 * f)))
    fl, fb, fn, fw = flami("flami", (2.6, -2.2, 0.06), math.radians(-25), 1.0, M)
    keyrot(fw[0], 1, (0, math.radians(100), 0))
    for f in range(1, N + 1, 10):
        keyrot(fn, f, (0, 0, math.radians(12 * math.sin(f / 10))))
    g, gb, gh, gj, ga = gus("gus", (-2.8, -2.3, 0.06), math.radians(25), 1.0)
    bob(gb, 1, N, 0.25, 11)
    keyrot(ga[1], 1, (math.radians(-150), 0, 0))
    chomp(gj, 1, N, 10, 30)
    light("AREA", (0, -6, 6), 700, (0.7, 0.8, 1.0), 6, rot=(math.radians(50), 0, 0))
    light("POINT", (0, 0.5, 1.0), 400, (0.2, 0.8, 1.0), 2, shadow=False)
    light("SUN", (0, 0, 10), 0.4, (0.5, 0.6, 1.0), rot=(math.radians(60), 0, math.radians(-30)))
    cam, tgt = camera(24)
    keyloc(cam, 1, (0, -12.0, 3.2)); keyloc(cam, N, (0, -10.6, 2.8))
    keyloc(tgt, 1, (0, 4, 4.4)); keyloc(tgt, N, (0, 4, 4.2))
    return N


def cierre():
    M = std_mats(); world()
    city(M, 120, ystart=-15, seed=21)
    N = NFR["cierre"]
    for k, (x, y, f0, col) in enumerate(((-3.8, 14, 9, (0.05, 0.2, 0.9)), (3.6, 22, 27, (0.9, 0.85, 0.1)))):
        p = mat(f"cp{k}", col, 0.25, 0.3, coat=1.0)
        c, _ = car(f"c{k}", p, M, loc=(x, y, 0), rotz=math.radians(160 + 40 * k))
        explosion((x, y, 0.8), f0, 1.6, 26)
        keyscale(c, f0 - 1, 1); keyscale(c, f0 + 1, 0.001)
    fl, fb, fn, fw = flami("flami", (1.4, 2.0, 0), math.radians(-15), 1.0, M)
    keyrot(fw[1], 1, (0, math.radians(-110), 0))
    for f in range(1, N + 1, 10):
        keyrot(fn, f, (0, 0, math.radians(10 * math.sin(f / 9))))
    g, gb, gh, gj, ga = gus("gus", (-1.5, 1.8, 0), math.radians(20), 1.05)
    bob(gb, 1, N, 0.3, 10)
    keyrot(ga[0], 1, (0, math.radians(150), 0)); keyrot(ga[1], 1, (0, math.radians(-150), 0))
    chomp(gj, 1, N, 10, 26)
    light("AREA", (0, -3, 4), 500, (1, 0.85, 0.75), 4, rot=(math.radians(60), 0, 0))
    light("SUN", (0, 0, 10), 0.3, (0.55, 0.65, 1.0), rot=(math.radians(55), 0, math.radians(30)))
    cam, tgt = camera(26)
    keyloc(cam, 1, (0, -5.4, 1.6)); keyloc(cam, N, (0, -4.6, 1.5))
    keyloc(tgt, 1, (0, 6, 2.6)); keyloc(tgt, N, (0, 6, 2.6))
    shake(cam, 9, 12, 0.15); shake(cam, 27, 12, 0.15)
    return N


SHOTS = dict(hook=hook, persec=persec, show=show, trofeo=trofeo, planes=planes, mansion=mansion, cierre=cierre)

if __name__ == "__main__":
    shot, mode = sys.argv[1], sys.argv[2]
    reset()
    n = SHOTS[shot]()
    render_setup(n)
    s = bpy.context.scene
    os.makedirs(f"{OUT}/{shot}", exist_ok=True)
    if mode == "frames":
        fl = [int(x) for x in sys.argv[3].split(",")]
    else:
        fl = [f for f in range(1, n + 1) if not os.path.exists(f"{OUT}/{shot}/{f:04d}.jpg")]
        if mode == "render" and len(sys.argv) > 3:      # reparto: k/m
            k, m = map(int, sys.argv[3].split("/"))
            fl = [f for f in fl if f % m == k]
    for f in fl:
        s.frame_set(f)
        s.render.filepath = f"{OUT}/{shot}/{f:04d}.jpg" if mode != "frames" else f"{OUT}/prev_{shot}_{f:04d}.jpg"
        t = time.time()
        bpy.ops.render.render(write_still=True)
        print("DONE", shot, f, round(time.time() - t, 2), flush=True)
