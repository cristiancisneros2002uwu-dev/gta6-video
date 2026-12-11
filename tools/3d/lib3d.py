"""Biblioteca 3D low poly (Blender bpy) para los videos 3D de GTA 6 Encyclopedia.
Todo es de diseño propio: coches, ciudad, Flami (flamenco) y Gus (cocodrilo)."""
import bpy, bmesh, math, random
from mathutils import Vector

FPS = 30
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene


def sc():
    return bpy.context.scene


# ------------------------------------------------------------------ materiales
_M = {}


def mat(name, color, rough=0.5, metal=0.0, emit=None, estr=0.0, coat=0.0, alpha=1.0):
    if name in _M and name in bpy.data.materials:
        return _M[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.05
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = estr
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        try:
            m.surface_render_method = "BLENDED"
        except Exception:
            pass
    _M[name] = m
    return m


def bsdf(m):
    return m.node_tree.nodes["Principled BSDF"]


def key_emit(m, f, v):
    i = bsdf(m).inputs["Emission Strength"]
    i.default_value = v
    i.keyframe_insert("default_value", frame=f)


def key_alpha(m, f, v):
    i = bsdf(m).inputs["Alpha"]
    i.default_value = v
    i.keyframe_insert("default_value", frame=f)


def std_mats():
    return dict(
        tire=mat("tire", (0.015, 0.015, 0.015), 0.85),
        rim=mat("rim", (0.75, 0.75, 0.78), 0.2, 1.0),
        black=mat("black", (0.01, 0.01, 0.01), 0.6),
        glass=mat("glass", (0.01, 0.012, 0.02), 0.05, coat=1.0),
        head=mat("head", (1, 1, 1), 0.3, emit=(1, 0.97, 0.9), estr=12),
        tail=mat("tail", (1, 0, 0), 0.3, emit=(1, 0.02, 0.02), estr=10),
        white=mat("white", (0.9, 0.9, 0.92), 0.4),
        eye=mat("eye", (1, 1, 1), 0.4),
        pupil=mat("pupil", (0.01, 0.01, 0.01), 0.3),
        lens=mat("lens", (0.0, 0.0, 0.0), 0.05, 0.5, coat=1.0),
    )


def setmat(o, m):
    o.data.materials.clear()
    o.data.materials.append(m)


def link(o, parent):
    o.parent = parent
    return o


def empty(name, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None)
    sc().collection.objects.link(e)
    e.location = loc
    return e


def box(name, loc, size, m, bevel=0.0, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        md = o.modifiers.new("bv", "BEVEL")
        md.width = bevel
        md.segments = 2
    setmat(o, m)
    if parent:
        o.parent = parent
    return o


def sphere(name, loc, r, m, sub=2, scale=(1, 1, 1), parent=None, smooth=True):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    setmat(o, m)
    if smooth:
        bpy.ops.object.shade_smooth()
    if parent:
        o.parent = parent
    return o


def cyl(name, loc, r, depth, m, verts=24, rot=(0, 0, 0), parent=None, smooth=True):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = name
    setmat(o, m)
    if smooth:
        bpy.ops.object.shade_smooth()
    if parent:
        o.parent = parent
    return o


def cone(name, loc, r1, r2, depth, m, verts=16, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = name
    setmat(o, m)
    if parent:
        o.parent = parent
    return o


def text(name, s, loc, size, m, rot=(math.radians(90), 0, 0), extrude=0.02, parent=None, align="CENTER"):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = s
    try:
        cu.font = bpy.data.fonts.load(FONT, check_existing=True)
    except Exception:
        pass
    cu.size = size
    cu.extrude = extrude
    cu.align_x = align
    cu.align_y = "CENTER"
    o = bpy.data.objects.new(name, cu)
    sc().collection.objects.link(o)
    o.location = loc
    o.rotation_euler = rot
    cu.materials.append(m)
    if parent:
        o.parent = parent
    return o


def profile_solid(name, pts, half_w, m, top_scale=1.0, subd=2, bevel=0.06, parent=None):
    bm = bmesh.new()
    vl = [bm.verts.new((-half_w, y, z)) for y, z in pts]
    vr = [bm.verts.new((half_w, y, z)) for y, z in pts]
    n = len(pts)
    bm.faces.new(vl[::-1])
    bm.faces.new(vr)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((vl[i], vl[j], vr[j], vr[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    o = bpy.data.objects.new(name, me)
    sc().collection.objects.link(o)
    if top_scale != 1.0:
        zs = [p[1] for p in pts]
        zmin, zmax = min(zs), max(zs)
        for v in me.vertices:
            t = (v.co.z - zmin) / (zmax - zmin)
            v.co.x *= 1 - (1 - top_scale) * t
    b = o.modifiers.new("bv", "BEVEL")
    b.width = bevel
    b.segments = 3
    s = o.modifiers.new("sd", "SUBSURF")
    s.levels = subd
    s.render_levels = subd
    me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    if parent:
        o.parent = parent
    return o


def lathe(name, prof, m, seg=40, parent=None, loc=(0, 0, 0)):
    """prof = [(r, z), ...] de abajo hacia arriba; superficie de revolución en Z."""
    bm = bmesh.new()
    rings = []
    for r, z in prof:
        ring = [bm.verts.new((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), z)) for k in range(seg)]
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for k in range(seg):
            k2 = (k + 1) % seg
            bm.faces.new((a[k], a[k2], b[k2], b[k]))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    o = bpy.data.objects.new(name, me)
    sc().collection.objects.link(o)
    me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    o.location = loc
    if parent:
        o.parent = parent
    return o


def keyloc(o, f, loc):
    o.location = loc
    o.keyframe_insert("location", frame=f)


def keyrot(o, f, rot):
    o.rotation_euler = rot
    o.keyframe_insert("rotation_euler", frame=f)


def keyscale(o, f, s):
    o.scale = (s, s, s) if isinstance(s, (int, float)) else s
    o.keyframe_insert("scale", frame=f)


def linear(o):
    ad = o.animation_data
    if ad and ad.action:
        try:
            fcs = ad.action.fcurves
        except AttributeError:
            fcs = [fc for layer in ad.action.layers for st in layer.strips for cb in st.channelbags for fc in cb.fcurves]
        for fc in fcs:
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"


# ------------------------------------------------------------------ coche
def car(name, paint, M, police=False, loc=(0, 0, 0), rotz=0.0):
    """Superdeportivo de diseño propio (cuña). Frente hacia -Y."""
    root = empty(name, loc)
    root.rotation_euler = (0, 0, rotz)
    body_pts = [(-2.2, 0.26), (-2.36, 0.36), (-2.3, 0.52), (-1.2, 0.72), (-0.55, 0.82),
                (1.5, 0.86), (2.2, 0.84), (2.3, 0.62), (2.26, 0.30), (1.9, 0.24), (-1.9, 0.24)]
    profile_solid(name + "_body", body_pts, 1.0, paint, top_scale=0.92, parent=root)
    profile_solid(name + "_cab", [(-0.62, 0.80), (0.15, 1.20), (1.05, 1.19), (1.75, 0.86)], 0.74, M["glass"],
                  top_scale=0.82, bevel=0.05, parent=root)
    profile_solid(name + "_roof", [(0.12, 1.17), (0.2, 1.215), (1.02, 1.21), (1.1, 1.16)], 0.6,
                  M["white"] if police else paint, subd=1, bevel=0.02, parent=root)
    for sx in (-1, 1):
        box("hl", (sx * 0.62, -2.08, 0.6), (0.42, 0.18, 0.07), M["black"], 0.02, rot=(math.radians(-14), 0, 0), parent=root)
        for k in range(3):
            box("led", (sx * (0.48 + k * 0.13), -2.18, 0.615), (0.07, 0.04, 0.035), M["head"], rot=(math.radians(-14), 0, 0), parent=root)
        box("tl", (sx * 0.62, 2.27, 0.64), (0.5, 0.05, 0.08), M["tail"], 0.01, parent=root)
        box("vent", (sx * 0.5, -2.3, 0.36), (0.6, 0.06, 0.08), M["black"], 0.02, parent=root)
    if police:
        for sx in (-1, 1):
            box("door", (sx * 0.99, 0.2, 0.5), (0.04, 1.6, 0.36), M["white"], 0.01, parent=root)
        bar = empty(name + "_bar")
        bar.parent = root
        box("barb", (0, 0.6, 1.26), (0.9, 0.22, 0.06), M["black"], 0.01, parent=bar)
        box("red", (-0.24, 0.6, 1.32), (0.4, 0.2, 0.09), M["sirr"], 0.01, parent=bar)
        box("blu", (0.24, 0.6, 1.32), (0.4, 0.2, 0.09), M["sirb"], 0.01, parent=bar)
    else:
        box("spoiler", (0, 2.12, 0.97), (1.5, 0.26, 0.04), paint, 0.015, parent=root)
        for sx in (-1, 1):
            box("spost", (sx * 0.55, 2.12, 0.9), (0.05, 0.12, 0.12), M["black"], parent=root)
    wheels = []
    for sx in (-1, 1):
        for sy in (-1.45, 1.45):
            w = cyl("wheel", (sx * 0.8, sy, 0.36), 0.36, 0.28, M["tire"], 32, rot=(0, math.radians(90), 0), parent=root)
            w.rotation_mode = "ZYX"
            r = cyl("rim", (0, 0, 0), 0.24, 0.04, M["rim"], 5, smooth=False)
            r.parent = w
            r.location = (0, 0, -0.13 if sx < 0 else 0.13)
            wheels.append(w)
    root["wheels"] = [w.name for w in wheels]
    return root, wheels


def spin_wheels(wheels, f0, f1, dist):
    for w in wheels:
        keyrot(w, f0, (0, math.radians(90), 0))
        keyrot(w, f1, (0, math.radians(90), -dist / 0.36))
        linear(w)


# ------------------------------------------------------------------ personajes
def flami(name, loc=(0, 0, 0), rotz=0.0, s=1.0, M=None):
    pink = mat("pink", (1.0, 0.25, 0.45), 0.55)
    pink2 = mat("pink2", (0.85, 0.12, 0.32), 0.55)
    beak = mat("beak", (0.02, 0.02, 0.02), 0.5)
    beak2 = mat("beak2", (1.0, 0.85, 0.6), 0.5)
    root = empty(name, loc)
    root.rotation_euler = (0, 0, rotz)
    root.scale = (s, s, s)
    body = empty(name + "_body")
    body.parent = root
    box("body", (0, 0, 1.55), (0.62, 0.9, 0.62), pink, 0.04, parent=body)
    box("tail", (0, 0.5, 1.68), (0.4, 0.3, 0.3), pink2, 0.03, rot=(math.radians(25), 0, 0), parent=body)
    neck = empty(name + "_neck", (0, -0.32, 1.8))
    neck.parent = body
    box("neck", (0, 0, 0.4), (0.18, 0.18, 0.8), pink, 0.03, parent=neck)
    box("head", (0, -0.06, 0.92), (0.42, 0.5, 0.4), pink, 0.04, parent=neck)
    box("beak1", (0, -0.43, 0.88), (0.22, 0.3, 0.18), beak2, 0.03, parent=neck)
    box("beak2", (0, -0.63, 0.82), (0.16, 0.16, 0.14), beak, 0.03, parent=neck)
    box("glasses", (0, -0.32, 1.0), (0.5, 0.04, 0.13), M["lens"] if M else beak, 0.01, parent=neck)
    for sx in (-1, 1):
        box("lens2", (sx * 0.12, -0.33, 0.99), (0.18, 0.03, 0.12), M["lens"] if M else beak, 0.02, parent=neck)
    legs = []
    for sx in (-1, 1):
        box("leg", (sx * 0.14, 0, 0.62), (0.08, 0.08, 1.25), pink2, parent=root)
        box("foot", (sx * 0.14, -0.12, 0.03), (0.16, 0.32, 0.06), pink2, 0.02, parent=root)
    wings = []
    for sx in (-1, 1):
        wp = empty(name + ("_wl" if sx < 0 else "_wr"), (sx * 0.33, 0.05, 1.78))
        wp.parent = body
        box("wing", (sx * 0.04, 0, -0.2), (0.1, 0.65, 0.42), pink2, 0.03, parent=wp)
        wings.append(wp)
    return root, body, neck, wings


def gus(name, loc=(0, 0, 0), rotz=0.0, s=1.0):
    g = mat("gus", (0.25, 0.75, 0.32), 0.55)
    g2 = mat("gus2", (0.14, 0.5, 0.2), 0.55)
    bel = mat("belly", (0.98, 0.93, 0.68), 0.6)
    eye = mat("eye", (1, 1, 1), 0.4)
    pup = mat("pupil", (0.01, 0.01, 0.01), 0.3)
    mouth = mat("mouth", (0.55, 0.06, 0.12), 0.6)
    root = empty(name, loc)
    root.rotation_euler = (0, 0, rotz)
    root.scale = (s, s, s)
    body = empty(name + "_body")
    body.parent = root
    box("torso", (0, 0, 0.85), (0.72, 0.6, 0.85), g, 0.06, parent=body)
    box("belly", (0, -0.29, 0.8), (0.5, 0.06, 0.66), bel, 0.03, parent=body)
    for i in range(3):
        box("spike", (0, 0.3 + i * 0.02, 1.15 - i * 0.28), (0.12, 0.12, 0.12), g2, 0.01, rot=(math.radians(45), 0, 0), parent=body)
    tail = empty(name + "_tail", (0, 0.3, 0.5))
    tail.parent = body
    for i in range(3):
        box("tail", (0, 0.25 + i * 0.32, -0.2 - i * 0.08), (0.42 - i * 0.11, 0.36, 0.3 - i * 0.06), g, 0.03, parent=tail)
    head = empty(name + "_head", (0, 0, 1.28))
    head.parent = body
    box("skull", (0, 0.02, 0.2), (0.66, 0.6, 0.42), g, 0.06, parent=head)
    jawp = empty(name + "_jaw", (0, -0.15, 0.04))
    jawp.parent = head
    box("snout", (0, -0.5, 0.26), (0.56, 0.7, 0.2), g, 0.05, parent=head)
    box("jaw", (0, -0.35, -0.03), (0.54, 0.66, 0.14), g, 0.05, parent=jawp)
    box("mouthin", (0, -0.42, 0.13), (0.46, 0.6, 0.1), mouth, 0.01, parent=head)
    for k in range(4):
        for sx in (-1, 1):
            box("tooth", (sx * 0.22, -0.3 - k * 0.15, 0.13), (0.06, 0.06, 0.09), eye, parent=head)
    for sx in (-1, 1):
        box("nost", (sx * 0.12, -0.85, 0.37), (0.06, 0.04, 0.03), g2, parent=head)
        box("eyew", (sx * 0.17, 0.05, 0.5), (0.22, 0.2, 0.22), eye, 0.04, parent=head)
        box("pup", (sx * 0.17, -0.06, 0.5), (0.1, 0.03, 0.12), pup, 0.01, parent=head)
    arms = []
    for sx in (-1, 1):
        ap = empty(name + ("_al" if sx < 0 else "_ar"), (sx * 0.42, -0.05, 1.12))
        ap.parent = body
        box("arm", (sx * 0.05, 0, -0.22), (0.14, 0.16, 0.46), g, 0.03, parent=ap)
        arms.append(ap)
    for sx in (-1, 1):
        box("leg", (sx * 0.2, 0, 0.2), (0.2, 0.24, 0.4), g, 0.03, parent=root)
        box("foot", (sx * 0.2, -0.12, 0.04), (0.24, 0.36, 0.08), g2, 0.02, parent=root)
    return root, body, head, jawp, arms


# ------------------------------------------------------------------ escenografía
def palm(x, y, h=6.0, lean=0.0, parent=None):
    trunk = mat("trunk", (0.35, 0.22, 0.12), 0.8)
    leaf = mat("leaf", (0.1, 0.55, 0.2), 0.7)
    n = 6
    top = Vector((x, y, 0))
    for i in range(n):
        z = (i + 0.5) * h / n
        px = x + lean * (z / h) ** 2
        cyl("trunk", (px, y, z), 0.17 - i * 0.012, h / n + 0.05, trunk, 8, smooth=False)
        top = Vector((px, y, h))
    for k in range(7):
        a = 2 * math.pi * k / 7
        box("leaf", (top.x + math.cos(a) * 0.9, top.y + math.sin(a) * 0.9, top.z - 0.25),
            (1.9, 0.42, 0.06), leaf, 0.0, rot=(0, math.radians(22), a))


def city(M, length=140, lamps=True, ystart=-20, seed=7, palms=True):
    random.seed(seed)
    asphalt = mat("asphalt", (0.03, 0.03, 0.04), 0.45)
    walk = mat("walk", (0.22, 0.2, 0.25), 0.8)
    line = mat("line", (0.9, 0.7, 0.05), 0.6, emit=(1, 0.75, 0.1), estr=0.6)
    bm = [mat("bld1", (0.06, 0.05, 0.2), 0.8), mat("bld2", (0.12, 0.05, 0.2), 0.8),
          mat("bld3", (0.2, 0.06, 0.12), 0.8), mat("bld4", (0.05, 0.1, 0.22), 0.8)]
    win = mat("win", (1, 0.75, 0.3), 0.5, emit=(1, 0.72, 0.25), estr=2.2)
    neons = [mat("neonp", (1, 0.2, 0.6), 0.3, emit=(1, 0.15, 0.55), estr=9),
             mat("neonc", (0.2, 0.9, 1), 0.3, emit=(0.15, 0.85, 1), estr=9)]
    lampm = mat("lamp", (1, 0.9, 0.7), 0.3, emit=(1, 0.85, 0.6), estr=25)
    pole = mat("pole", (0.1, 0.1, 0.11), 0.4, 0.8)
    yend = ystart + length
    box("road", (0, (ystart + yend) / 2, -0.05), (10, length, 0.1), asphalt)
    for sx in (-1, 1):
        box("walk", (sx * 7.5, (ystart + yend) / 2, 0.08), (5, length, 0.26), walk)
    y = ystart
    while y < yend:
        box("dash", (0, y, 0.005), (0.16, 1.8, 0.02), line)
        y += 4.2
    for sx in (-1, 1):
        y = ystart
        while y < yend:
            w = random.uniform(6, 11); h = random.uniform(7, 26); d = random.uniform(8, 14)
            box("bld", (sx * (10.2 + d / 2), y + w / 2, h / 2), (d, w - 0.4, h), random.choice(bm))
            face_x = sx * 10.15
            if random.random() < 0.5:
                box("neon", (face_x, y + w / 2, h - 0.6), (0.1, w - 1.4, 0.18), random.choice(neons))
            rows = int((h - 2) / 2.2); cols = int((w - 1.5) / 1.6)
            for r_ in range(rows):
                for c in range(cols):
                    if random.random() < 0.5:
                        box("win", (face_x, y + 1.6 + c * 1.6, 2.2 + r_ * 2.2), (0.08, 0.9, 0.35), win)
            y += w
    if palms:
        for sx in (-1, 1):
            for y in range(ystart + 4, yend, 12):
                palm(sx * 6.4, y + (0 if sx > 0 else 6), random.uniform(5, 7), sx * -0.8)
    if lamps:
        for sx in (-1, 1):
            for i, y in enumerate(range(ystart + 8, yend, 16)):
                yy = y + (0 if sx > 0 else 8)
                box("pole", (sx * 5.6, yy, 2.4), (0.14, 0.14, 4.6), pole)
                box("arm", (sx * 5.0, yy, 4.65), (1.3, 0.12, 0.1), pole)
                box("lamph", (sx * 4.4, yy, 4.55), (0.5, 0.25, 0.08), lampm)
                if i < 4:
                    bpy.ops.object.light_add(type="POINT", location=(sx * 4.4, yy, 4.3))
                    L = bpy.context.object
                    L.data.energy = 900
                    L.data.color = (1, 0.7, 0.5)
                    L.data.use_shadow = False
    join_static(("road", "walk", "dash", "bld", "neon", "win", "pole", "arm", "lamph", "trunk", "leaf"))


def join_static(names):
    groups = {}
    for o in list(sc().objects):
        if o.type == "MESH" and o.parent is None and o.name.split(".")[0] in names and not o.animation_data:
            mname = o.data.materials[0].name if o.data.materials else ""
            groups.setdefault(mname, []).append(o)
    for objs in groups.values():
        if len(objs) < 2:
            continue
        for o in objs:
            bpy.context.view_layer.objects.active = o
            for md in list(o.modifiers):
                bpy.ops.object.modifier_apply(modifier=md.name)
        bpy.ops.object.select_all(action="DESELECT")
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[0]
        bpy.ops.object.join()


_EXP = [0]


def explosion(loc, f0, size=1.0, dur=24):
    """Bola de fuego low poly: esferas emisivas que crecen y se encogen, humo, chispas y flash de luz."""
    _EXP[0] += 1
    n = _EXP[0]
    fire = mat("fire", (0.3, 0.05, 0.0), 0.8, emit=(1, 0.28, 0.02), estr=1.6)
    core = mat("core", (0.6, 0.4, 0.1), 0.8, emit=(1, 0.62, 0.1), estr=2.2)
    smoke = mat("smoke", (0.05, 0.045, 0.06), 0.9)
    rnd = random.Random(n * 13)
    x, y, z = loc
    for i in range(8):
        m = core if i < 3 else fire
        off = Vector((rnd.uniform(-1, 1), rnd.uniform(-0.6, 0.6), rnd.uniform(0, 1.3))) * size * 0.7
        o = sphere("fb", (x + off.x, y + off.y, z + off.z), 1.0, m, 2, smooth=False)
        r = size * rnd.uniform(0.45, 0.8) * (0.8 if i < 3 else 1)
        keyscale(o, 1, 0.001); keyscale(o, f0 - 1, 0.001); keyscale(o, f0 + 3, r)
        keyscale(o, f0 + int(dur * 0.6), r * 1.25); keyscale(o, f0 + dur, 0.001)
        keyloc(o, f0, o.location.copy()); keyloc(o, f0 + dur, o.location + Vector((0, 0, 1.2 * size)))
    for i in range(6):
        off = Vector((rnd.uniform(-1, 1), rnd.uniform(-0.5, 0.5), rnd.uniform(1.2, 2.2))) * size
        o = sphere("sm", (x + off.x, y + off.y, z + off.z), 1.0, smoke, 2, smooth=False)
        r = size * rnd.uniform(0.5, 0.9)
        keyscale(o, 1, 0.001); keyscale(o, f0 + 4, 0.001); keyscale(o, f0 + dur, r); keyscale(o, f0 + dur * 2, 0.001)
        keyloc(o, f0 + 4, o.location.copy()); keyloc(o, f0 + dur * 2, o.location + Vector((0, 0, 3 * size)))
    deb = mat("debris", (0.05, 0.04, 0.04), 0.6, emit=(1, 0.5, 0.1), estr=3)
    for i in range(10):
        o = box("deb", (x, y, z + 0.5), (0.18, 0.18, 0.12), deb)
        v = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(0.8, 1.6))).normalized() * size * rnd.uniform(3, 6)
        keyscale(o, 1, 0.001); keyscale(o, f0 - 1, 0.001); keyscale(o, f0, 1)
        keyloc(o, f0, (x, y, z + 0.5)); keyloc(o, f0 + dur, (x + v.x, y + v.y, max(0.1, z + v.z - 2)))
        keyscale(o, f0 + dur, 0.001)
    bpy.ops.object.light_add(type="POINT", location=(x, y - 1, z + 2))
    L = bpy.context.object
    L.data.color = (1, 0.5, 0.15)
    L.data.use_shadow = False
    L.data.shadow_soft_size = 1.0
    for f, e in ((f0 - 1, 0), (f0 + 1, 9000 * size), (f0 + dur * 0.5, 4000 * size), (f0 + dur * 1.3, 0)):
        L.data.energy = e
        L.data.keyframe_insert("energy", frame=f)


def world(col=(0.012, 0.02, 0.07), strength=1.0):
    w = bpy.data.worlds.new("w")
    sc().world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (*col, 1)
    bg.inputs["Strength"].default_value = strength


def light(kind, loc, energy, color=(1, 1, 1), size=1.0, rot=(0, 0, 0), shadow=True, spot=None):
    bpy.ops.object.light_add(type=kind, location=loc, rotation=rot)
    L = bpy.context.object
    L.data.energy = energy
    L.data.color = color
    L.data.use_shadow = shadow
    if kind == "AREA":
        L.data.size = size
    elif kind in ("POINT", "SPOT"):
        L.data.shadow_soft_size = size
    if kind == "SPOT" and spot:
        L.data.spot_size = spot
        L.data.spot_blend = 0.3
    return L


def camera(lens=30):
    bpy.ops.object.camera_add()
    cam = bpy.context.object
    sc().camera = cam
    cam.data.lens = lens
    tgt = empty("TGT")
    tc = cam.constraints.new("TRACK_TO")
    tc.target = tgt
    tc.track_axis = "TRACK_NEGATIVE_Z"
    tc.up_axis = "UP_Y"
    return cam, tgt


def shake(cam, f0, frames=12, amp=0.25):
    base = cam.location.copy()
    rnd = random.Random(int(f0))
    keyloc(cam, f0, base)
    for i in range(1, frames):
        a = amp * (1 - i / frames)
        keyloc(cam, f0 + i, base + Vector((rnd.uniform(-a, a), 0, rnd.uniform(-a, a))))
    keyloc(cam, f0 + frames, base)


def render_setup(frames, res=(540, 960), samples=2):
    s = sc()
    s.frame_start, s.frame_end = 1, frames
    s.render.fps = FPS
    s.render.resolution_x, s.render.resolution_y = res
    s.eevee.taa_render_samples = samples
    s.render.use_persistent_data = True
    s.view_settings.view_transform = "Standard"
    s.view_settings.look = "None"
    s.view_settings.exposure = -0.3
    s.render.image_settings.file_format = "JPEG"
    s.render.image_settings.quality = 92
    try:
        s.eevee.use_raytracing = False
    except Exception:
        pass
