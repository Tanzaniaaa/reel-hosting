import bpy, math, sys, random, json, os
from mathutils import Vector, Euler
random.seed(7)
argv = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
RES = float(argv[0]) if argv else 0.75
OUT = argv[1] if len(argv) > 1 else '/home/claude/ep/frames/f_'
FS = int(argv[2]) if len(argv) > 2 else 0
FE = int(argv[3]) if len(argv) > 3 else None
STILLS = [int(x) for x in argv[4].split(',')] if len(argv) > 4 else None

TL = json.load(open(os.environ.get('TIMELINE', 'timeline.json')))
SH = {s['name']: (s['a'], s['b']) for s in TL['shots']}
VO = {v['line']: v for v in TL['vo']}
FPS = 30
def vf(line, frac=0.0):   # frame at a fraction through a VO line
    v = VO[line]; return round((v['start'] + frac*v['dur'])*FPS)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.fps = FPS
S.frame_start, S.frame_end = FS, (FE if FE is not None else TL['frames']-1)

# ---------------------------------------------------------------- helpers
MATS = {}
def mat(name, col, alpha=1.0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.diffuse_color = (*col, alpha)
    m.roughness = 0.5
    if alpha < 1: m.blend_method = 'BLEND'
    MATS[name] = m; return m

import bmesh
MESH = {}
def _link(name, me, loc, m, parent):
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o)
    o.location = loc
    if m is not None and len(me.materials) == 0: me.materials.append(m)
    if parent: o.parent = parent
    return o

def box(name, loc, size, m, bevel=0.0, parent=None):
    key = ('box', tuple(round(v, 3) for v in size), round(bevel, 3), m.name)
    me = MESH.get(key)
    if me is None:
        me = bpy.data.meshes.new('box'); bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        for v in bm.verts: v.co = Vector((v.co.x*size[0], v.co.y*size[1], v.co.z*size[2]))
        if bevel:
            bmesh.ops.bevel(bm, geom=list(bm.edges), offset=min(bevel, min(size)*0.45), segments=2, affect='EDGES', profile=0.5)
        bm.to_mesh(me); bm.free()
        if bevel:
            for pl in me.polygons: pl.use_smooth = True
        me.materials.append(m); MESH[key] = me
    o = _link(name, me, loc, None, parent)
    return o

def cyl(name, loc, r, depth, m, rot=(0, 0, 0), parent=None, verts=24):
    key = ('cyl', round(r, 3), round(depth, 3), verts, m.name)
    me = MESH.get(key)
    if me is None:
        me = bpy.data.meshes.new('cyl'); bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r, radius2=r, depth=depth)
        bm.to_mesh(me); bm.free()
        for pl in me.polygons: pl.use_smooth = True
        me.materials.append(m); MESH[key] = me
    o = _link(name, me, loc, None, parent); o.rotation_euler = rot
    return o

def sphere(name, loc, r, m, scale=(1, 1, 1), parent=None):
    key = ('sph', round(r, 3), m.name)
    me = MESH.get(key)
    if me is None:
        me = bpy.data.meshes.new('sph'); bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r)
        bm.to_mesh(me); bm.free()
        for pl in me.polygons: pl.use_smooth = True
        me.materials.append(m); MESH[key] = me
    o = _link(name, me, loc, None, parent); o.scale = scale
    return o

FACE_PY = (math.pi/2, 0, math.pi)   # text readable from +Y side
FACE_NY = (math.pi/2, 0, 0)         # readable from -Y side
def text(body, loc, size, m, rot=FACE_PY, parent=None, extrude=0.008):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = body
    cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = extrude
    cu.materials.append(m)
    o = bpy.data.objects.new('txt', cu); S.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    if parent: o.parent = parent
    return o

def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); S.collection.objects.link(e)
    e.location = loc
    if parent: e.parent = parent
    return e

def K(o, path, f, val=None):
    if val is not None: setattr(o, path, val)
    o.keyframe_insert(path, frame=f)

def all_fcurves(o):
    ad = o.animation_data
    if not ad or not ad.action: return []
    fcs = getattr(ad.action, 'fcurves', None)
    if fcs is None:
        try: fcs = ad.action.layers[0].strips[0].channelbags[0].fcurves
        except Exception: fcs = []
    return fcs

def lerp(a, b, u): return a + (b - a)*u
def ease(u): return u*u*(3 - 2*u)

# ---------------------------------------------------------------- palette
C = dict(
    floor=mat('floor', (0.55, 0.38, 0.22)), wall=mat('wall', (0.98, 0.9, 0.72)),
    trim=mat('trim', (0.78, 0.13, 0.11)), ceil=mat('ceil', (1.0, 1.0, 0.97)),
    seat=mat('seat', (0.14, 0.42, 0.75)), pole=mat('pole', (0.95, 0.78, 0.2)),
    lamp=mat('lamp', (1.0, 1.0, 0.95)), win=mat('win', (0.62, 0.86, 1.0)),
    sign=mat('sign', (1.0, 0.85, 0.15)), ink=mat('ink', (0.06, 0.06, 0.07)),
    white=mat('white', (1, 1, 1)), steel=mat('steel', (0.55, 0.58, 0.62)),
    hazard=mat('hazard', (1.0, 0.8, 0.05)), red=mat('red', (1, 0.12, 0.08)),
    skin=mat('skin', (1.0, 0.76, 0.52)), hood=mat('hood', (1.0, 0.47, 0.1)),
    hood2=mat('hood2', (0.88, 0.36, 0.06)), pants=mat('pants', (0.16, 0.25, 0.52)),
    beanie=mat('beanie', (0.18, 0.75, 0.4)), shoe=mat('shoe', (0.96, 0.96, 0.96)),
    eye=mat('eye', (0.02, 0.02, 0.03)), carpet=mat('carpet', (0.85, 0.14, 0.16)),
    npc1=mat('npc1', (0.55, 0.25, 0.8)), npc2=mat('npc2', (0.2, 0.65, 0.65)),
    npc3=mat('npc3', (0.9, 0.3, 0.45)), npc4=mat('npc4', (0.95, 0.75, 0.2)),
    navy=mat('navy', (0.1, 0.14, 0.32)), gold=mat('gold', (1.0, 0.8, 0.25)),
    grey=mat('grey', (0.82, 0.82, 0.85)), board=mat('board', (0.12, 0.32, 0.22)),
    chalk=mat('chalk', (0.95, 0.97, 0.95)), grass=mat('grass', (0.35, 0.78, 0.3)),
    grass2=mat('grass2', (0.28, 0.66, 0.25)), dirt=mat('dirt', (0.5, 0.36, 0.25)),
    rail=mat('rail', (0.6, 0.6, 0.65)), sleeper=mat('sleeper', (0.42, 0.28, 0.18)),
    trunk=mat('trunk', (0.45, 0.3, 0.18)), leaf=mat('leaf', (0.2, 0.62, 0.25)),
    leaf2=mat('leaf2', (0.45, 0.78, 0.25)), hill=mat('hill', (0.42, 0.72, 0.4)),
    shell=mat('shell', (0.85, 0.15, 0.13)), shell2=mat('shell2', (0.98, 0.92, 0.78)),
    flower=mat('flower', (1, 0.95, 0.3)), flower2=mat('flower2', (1, 0.45, 0.7)),
    beam=mat('beam', (1, 0.95, 0.6), 0.22), purple=mat('purple', (0.6, 0.3, 0.75)),
)
NPC_COLS = [C['npc1'], C['npc2'], C['npc3'], C['npc4']]

# ---------------------------------------------------------------- carriage
W, H, L = 3.2, 2.7, 12.0
def carriage(y0, num, x=0.0, npcs=0, seats=True, poles=True, windows=True, endframe=True):
    yc = y0 - L/2
    box('floor', (x, yc, -0.05), (W, L, 0.1), C['floor'])
    box('carpet', (x, yc, 0.005), (0.9, L, 0.01), C['carpet'])
    box('ceil', (x, yc, H+0.05), (W, L, 0.1), C['ceil'])
    for sx in (-1, 1):
        wx = x + sx*W/2
        box('wall', (wx, yc, H/2), (0.1, L, H), C['wall'])
        box('trimw', (wx - sx*0.06, yc, 0.55), (0.02, L, 0.12), C['trim'])
        if windows:
            for i in range(4):
                wy = y0 - 1.6 - i*2.9
                box('win', (wx - sx*0.052, wy, 1.55), (0.01, 1.9, 0.9), C['win'])
        if seats:
            for i in range(5):
                sy = y0 - 1.2 - i*2.4
                box('seat', (x + sx*1.05, sy, 0.45), (0.9, 0.7, 0.18), C['seat'], 0.04)
                box('seatb', (x + sx*1.45, sy, 0.8), (0.14, 0.7, 0.7), C['seat'], 0.04)
    for i in range(6):
        box('lamp', (x, y0 - 1 - i*2, H-0.02), (0.5, 1.2, 0.04), C['lamp'])
    if poles:
        for i in range(3):
            cyl('pole', (x + 0.55*(1 if i % 2 else -1), y0-3-i*3, H/2), 0.035, H, C['pole'], verts=12)
    ye = y0 - L
    if endframe:
        for sx in (-1, 1):
            box('frame', (x + sx*1.05, ye, H/2), (1.1, 0.25, H), C['trim'])
        box('frametop', (x, ye, H-0.25), (1.0, 0.25, 0.5), C['trim'])
    if num:
        box('signbg', (x, ye+0.14, H-0.28), (1.0, 0.03, 0.48), C['sign'], 0.02)
        text(str(num), (x, ye+0.165, H-0.28), 0.42, C['ink'])
    seats_free = [(x + sx*1.0, y0 - 1.2 - i*2.4) for sx in (-1, 1) for i in range(5)]
    random.shuffle(seats_free)
    out = []
    for i in range(npcs):
        px, py = seats_free[i]
        out.append(npc(Vector((px, py, 0.0)), random.choice(NPC_COLS), sit=True,
                       face=(-math.pi/2 if px > x else math.pi/2)))
    return out

def npc(p, shirt, sit=False, face=0.0, hair=None, scale=1.0):
    root = empty('npc', p); root.rotation_euler = (0, 0, face); root.scale = (scale,)*3
    z0 = -0.18 if sit else 0.0
    box('npc_t', (0, 0, z0+1.05), (0.6, 0.32, 0.64), shirt, 0.04, root)
    head = empty('npc_head', (0, 0, z0+1.4), root)
    box('npc_h', (0, 0, 0.27), (0.46, 0.46, 0.46), C['skin'], 0.08, head)
    for sx in (-1, 1):
        box('npc_e', (sx*0.09, -0.235, 0.32), (0.06, 0.02, 0.09), C['eye'], 0.01, head)
    box('npc_m', (0, -0.235, 0.17), (0.12, 0.02, 0.03), C['eye'], 0.005, head)
    if hair: box('npc_hair', (0, 0.03, 0.52), (0.5, 0.5, 0.12), hair, 0.05, head)
    for sx in (-1, 1):
        box('npc_a', (sx*0.44, 0, z0+1.05), (0.26, 0.3, 0.62), shirt, 0.04, root)
        if sit:
            box('npc_lt', (sx*0.15, -0.25, 0.62), (0.28, 0.62, 0.24), C['pants'], 0.03, root)
            box('npc_ll', (sx*0.15, -0.55, 0.25), (0.28, 0.28, 0.5), C['pants'], 0.03, root)
        else:
            box('npc_l', (sx*0.15, 0, 0.38), (0.28, 0.3, 0.72), C['pants'], 0.03, root)
    return root, head

# ---------------------------------------------------------------- hero rig
class Hero:
    def __init__(self, name, loc, face=0.0, sit=False):
        self.root = r = empty(name, loc); r.rotation_euler = (0, 0, face)
        self.body = b = empty(name+'_body', (0, 0, 0), r)
        box('torso', (0, 0, 1.05), (0.62, 0.34, 0.66), C['hood'], 0.04, b)
        box('pocket', (0, -0.175, 0.92), (0.36, 0.02, 0.16), C['hood2'], 0.01, b)
        self.head = h = empty(name+'_head', (0, 0, 1.4), b)
        box('head', (0, 0, 0.3), (0.5, 0.5, 0.5), C['skin'], 0.09, h)
        box('beanie', (0, 0, 0.57), (0.54, 0.54, 0.16), C['beanie'], 0.06, h)
        self.pom = sphere('pom', (0, 0, 0.69), 0.07, C['white'], parent=h)
        self.eyes = []
        for sx in (-1, 1):
            e = sphere('eye', (sx*0.1, -0.245, 0.34), 0.05, C['eye'], (0.75, 0.3, 1.25), h)
            sphere('shine', (sx*0.1+0.014, -0.262, 0.37), 0.014, C['white'], parent=h)
            self.eyes.append(e)
        self.mouth = box('mouth', (0, -0.258, 0.18), (0.14, 0.04, 0.035), C['eye'], 0.01, h)
        self.mouthO = sphere('mouthO', (0, -0.25, 0.15), 0.05, C['eye'], (1.0, 0.35, 1.3), h)
        self.mouthO.scale = (0.001, 0.001, 0.001)
        self.arms = []
        for sx in (-1, 1):
            a = empty(name+'_arm', (sx*0.46, 0, 1.36), b)
            box('sleeve', (0, 0, -0.18), (0.28, 0.3, 0.4), C['hood'], 0.04, a)
            box('hand', (0, 0, -0.5), (0.26, 0.28, 0.26), C['skin'], 0.05, a)
            self.arms.append(a)
        self.legs = []
        for sx in (-1, 1):
            lg = empty(name+'_leg', (sx*0.16, 0, 0.73), b)
            box('leg', (0, 0, -0.31), (0.29, 0.31, 0.62), C['pants'], 0.04, lg)
            box('shoe', (0, -0.03, -0.67), (0.31, 0.38, 0.12), C['shoe'], 0.03, lg)
            self.legs.append(lg)
        if sit:
            for lg in self.legs: lg.rotation_euler = (-math.pi/2, 0, 0)
            b.location.z = -0.2
        self.armL, self.armR = self.arms

    def walk(self, a, b, p0, p1, step=8, swing=0.6):
        r = self.root
        K(r, 'location', a, Vector(p0)); K(r, 'location', b, Vector(p1))
        for fc in all_fcurves(r):
            if fc.data_path == 'location':
                for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
        for i, f in enumerate(range(a, b+1, step)):
            s = 1 if i % 2 else -1
            self.arms[0].rotation_euler = (s*swing, 0, 0); K(self.arms[0], 'rotation_euler', f)
            self.arms[1].rotation_euler = (-s*swing, 0, 0); K(self.arms[1], 'rotation_euler', f)
            self.legs[0].rotation_euler = (-s*swing*0.8, 0, 0); K(self.legs[0], 'rotation_euler', f)
            self.legs[1].rotation_euler = (s*swing*0.8, 0, 0); K(self.legs[1], 'rotation_euler', f)
            self.body.location = (0, 0, 0.0); K(self.body, 'location', f)
            if f + step//2 <= b:
                self.body.location = (0, 0, 0.06); K(self.body, 'location', f + step//2)
        for lst in (self.arms, self.legs):
            for p in lst:
                p.rotation_euler = (0, 0, 0); K(p, 'rotation_euler', b + 4)
        self.body.location = (0, 0, 0); K(self.body, 'location', b + 4)

    def shock(self, f, d=5):
        for e in self.eyes:
            K(e, 'scale', f, (0.75, 0.3, 1.25)); K(e, 'scale', f+d, (1.15, 0.3, 1.85))
        K(self.mouth, 'scale', f, (1, 1, 1)); K(self.mouth, 'scale', f+d, (0.001, 0.001, 0.001))
        K(self.mouthO, 'scale', f, (0.001, 0.001, 0.001)); K(self.mouthO, 'scale', f+d, (1.0, 0.35, 1.3))

    def smile(self, f):
        K(self.mouth, 'scale', f, (1.3, 1, 1.4))

    def visible(self, a, b): vis_tree(self.root, a, b)

def vis_tree(root, a, b):
    for ob in [root] + list(root.children_recursive):
        ob.hide_render = True; ob.keyframe_insert('hide_render', frame=0)
        ob.hide_render = False; ob.keyframe_insert('hide_render', frame=a)
        ob.hide_render = True; ob.keyframe_insert('hide_render', frame=b)

# ---------------------------------------------------------------- cameras
CAMS = {}
def cam(name, lens=24):
    c = bpy.data.objects.new(name, bpy.data.cameras.new(name)); S.collection.objects.link(c)
    c.data.lens = lens; c.data.sensor_width = 36; c.data.clip_end = 600
    CAMS[name] = c; return c
def camkey(c, f, frm, to, roll=0.0):
    c.location = Vector(frm)
    q = (Vector(to) - Vector(frm)).to_track_quat('-Z', 'Y')
    c.rotation_euler = q.to_euler('XYZ', c.rotation_euler)   # compatible with the previous key: no upside-down flips between keys
    if roll: c.rotation_euler.rotate_axis('Z', roll)
    c.keyframe_insert('location', frame=f); c.keyframe_insert('rotation_euler', frame=f)
def campath(c, a, b, frm0, to0, frm1, to1, n=6, shake=0.0, e=True):
    for i in range(n+1):
        u = i/n; uu = ease(u) if e else u
        f = round(lerp(a, b, u))
        fr = Vector(frm0).lerp(Vector(frm1), uu); tt = Vector(to0).lerp(Vector(to1), uu)
        camkey(c, f, fr, tt)
def camshake(c, a, b, base, to, amp=0.08, decay=15.0, every=2):
    for f in range(a, b+1, every):
        t = f - a; am = amp*math.exp(-t/decay)
        j = Vector((random.uniform(-am, am), random.uniform(-am, am)*0.3, random.uniform(-am, am)))
        camkey(c, f, Vector(base) + j, Vector(to) + j*0.5)

# exposure (night) keys
EXPO_DAY, EXPO_NIGHT = 0.55, -1.25
def expo(f, v):
    return  # night/flash grading is done in post


# ================================================================= reel helpers (shared by every reel)
NF = TL['frames']
SH = {s['name']: (s['a'], s['b']) for s in TL['shots']}
VO = {v['line']: v for v in TL['vo']}
S.frame_start, S.frame_end = FS, (FE if FE is not None else NF - 1)
def sh(n): return SH[n]
def vf(line, frac=0.0): v = VO[line]; return round((v['start'] + frac*v['dur'])*30)
OFF = (0.001, 0.001, 0.001); ON = (1, 1, 1)
CAM_SWITCH = []
def lin(o):
    for fc in all_fcurves(o):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
def talk(h, line, every=5, amp=0.05):
    for i, f in enumerate(range(vf(line), vf(line, 1.0), every)):
        K(h.head, 'rotation_euler', f, (amp*(1 if i % 2 else 0), 0, 0.03*math.sin(i)))
def snapshot(): return set(bpy.data.objects.keys())
def localize(new_names, tag):
    """give every object built for one carriage its own material copies (so the carriage can go dark)"""
    mats = {}
    for nm in new_names:
        o = bpy.data.objects[nm]
        if o.type not in ('MESH', 'FONT') or not o.material_slots: continue
        sl = o.material_slots[0]; base = sl.material
        if base is None: continue
        if base.name not in mats:
            mm = base.copy(); mm.name = f'{base.name}_{tag}'; mats[base.name] = mm
        sl.link = 'OBJECT'; sl.material = mats[base.name]
    return list(mats.values())
def darken(mats, f, k=0.08, dur=3, back=None):
    for m in mats:
        c = list(m.diffuse_color)
        dk = [c[0]*k, c[1]*k, c[2]*k*1.4, c[3]]
        m.diffuse_color = c; m.keyframe_insert('diffuse_color', frame=f)
        m.diffuse_color = dk; m.keyframe_insert('diffuse_color', frame=f+dur)
        if back is not None:
            m.keyframe_insert('diffuse_color', frame=back-1)
            m.diffuse_color = c; m.keyframe_insert('diffuse_color', frame=back)
        m.diffuse_color = c
        for fc in all_fcurves(m):
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT' if back else 'LINEAR'


# ---------------------------------------------------------------- face kit
TEAR = mat('tear', (0.55, 0.8, 1.0)); BLUSH = mat('blush', (1.0, 0.6, 0.6))
SMILE_PTS = ((-0.085, 0.205, 0.75), (-0.045, 0.172, 0.35), (0.0, 0.162, 0.0), (0.045, 0.172, -0.35), (0.085, 0.205, -0.75))
def face_kit(h, mode='smile', tears=False, wide=False):
    K(h.mouth, 'scale', 0, OFF)
    h.sm = empty('smile', (0, 0, 0), h.head); h.fr = empty('frown', (0, 0, 0), h.head); h.fl = empty('flat', (0, 0, 0), h.head)
    for x, z, ang in SMILE_PTS:
        box('sm', (x*(1.25 if wide else 1), -0.258, z - (0.01 if wide else 0)), (0.055*(1.2 if wide else 1), 0.04, 0.032), C['eye'], 0.012, h.sm).rotation_euler = (0, ang, 0)
        box('fr', (x, -0.258, 0.36 - z + 0.02), (0.055, 0.04, 0.032), C['eye'], 0.012, h.fr).rotation_euler = (0, -ang, 0)
    box('fl', (0, -0.258, 0.18), (0.15, 0.04, 0.032), C['eye'], 0.01, h.fl)
    set_face(h, 0, mode)
    h.tears = []
    for sx in (-1, 1):
        tr = box('tear', (sx*0.13, -0.258, 0.27), (0.03, 0.02, 0.06), TEAR, 0.01, h.head); h.tears.append(tr)
        K(tr, 'scale', 0, ON if tears else OFF)
        for i, f in enumerate(range(0, NF, 18)):
            tr.location = (sx*0.13, -0.258, 0.27); tr.keyframe_insert('location', frame=f)
            tr.location = (sx*0.13, -0.258, 0.1); tr.keyframe_insert('location', frame=f + 17)
    return h
def set_face(h, f, mode):
    for g, m in ((h.sm, 'smile'), (h.fr, 'frown'), (h.fl, 'flat')):
        g.scale = ON if mode == m else OFF; g.keyframe_insert('scale', frame=f)
        for fc in all_fcurves(g):
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
def set_tears(h, f, on):
    for tr in h.tears:
        tr.scale = ON if on else OFF; tr.keyframe_insert('scale', frame=f)
        for fc in all_fcurves(tr):
            for kp in fc.keyframe_points:
                if fc.data_path == 'scale': kp.interpolation = 'CONSTANT'
def wink(h, f):
    e = h.eyes[1]
    K(e, 'scale', f, (0.75, 0.3, 1.25)); K(e, 'scale', f + 3, (0.95, 0.3, 0.12)); K(e, 'scale', f + 12, (0.95, 0.3, 0.12)); K(e, 'scale', f + 16, (0.75, 0.3, 1.25))

# ---------------------------------------------------------------- family members (recoloured heroes)
def member(name, loc, face, kind, sit=False, mode='smile', tears=False, wide=False, scale=1.0):
    h = Hero(name, loc, face=face, sit=sit)
    h.root.scale = (scale,)*3
    cols = {'mom': ((0.96, 0.5, 0.66), (0.32, 0.25, 0.42), (0.45, 0.27, 0.14)),
            'dad': ((0.25, 0.47, 0.88), (0.25, 0.25, 0.3), (0.12, 0.1, 0.1)),
            'sis': ((1.0, 0.85, 0.3), (0.95, 0.6, 0.75), (0.85, 0.6, 0.3)),
            'hero': None}[kind]
    if cols:
        top, legs, hair = (mat(f'{kind}_top', cols[0]), mat(f'{kind}_legs', cols[1]), mat(f'{kind}_hair', cols[2]))
        for ob in list(h.root.children_recursive):
            if ob.type != 'MESH' or not ob.material_slots or not ob.material_slots[0].material: continue
            nm = ob.material_slots[0].material.name; sl = ob.material_slots[0]
            if nm in ('hood', 'hood2'): sl.link = 'OBJECT'; sl.material = top
            elif nm == 'pants': sl.link = 'OBJECT'; sl.material = legs
            elif nm == 'beanie': sl.link = 'OBJECT'; sl.material = hair
            if ob.name.startswith('pom'): bpy.data.objects.remove(ob, do_unlink=True)
        if kind == 'mom':
            box('mhair', (0, 0.16, 0.25), (0.54, 0.2, 0.6), hair, 0.05, h.head)
        if kind == 'dad':
            box('dstache', (0, -0.266, 0.215), (0.2, 0.03, 0.05), hair, 0.01, h.head)
        if kind == 'sis':
            box('bow', (0.18, 0, 0.62), (0.14, 0.06, 0.1), mat('bow', (1, 0.3, 0.5)), 0.02, h.head)
    face_kit(h, mode, tears, wide)
    return h


def life_pass(punches=()):
    """blinks, breathing, idle heads, handheld camera noise, quick zoom punch-ins: [(cam_name, frame), ...]"""
    global CAMS
    rnd = random.Random(5)
    heads = {}
    for ob in bpy.data.objects:
        if ob.name.startswith('eye') and ob.parent and ob.parent.name.endswith('_head'):
            heads.setdefault(ob.parent.name, []).append(ob)
    for hn, eyes in heads.items():
        if any(e.animation_data for e in eyes): continue
        f = rnd.randint(10, 60)
        while f < NF:
            for e in eyes:
                e.scale = (0.75, 0.3, 1.25); e.keyframe_insert('scale', frame=f)
                e.scale = (0.8, 0.3, 0.12); e.keyframe_insert('scale', frame=f + 2)
                e.scale = (0.75, 0.3, 1.25); e.keyframe_insert('scale', frame=f + 5)
            f += rnd.randint(55, 120)
    for ob in bpy.data.objects:
        if ob.name.endswith('_body') and not ob.animation_data:
            ph = rnd.uniform(0, 6)
            for f in range(0, NF, 20):
                ob.location = (0, 0, 0.012*math.sin(f*0.1 + ph)); ob.keyframe_insert('location', frame=f)
        if ob.name.endswith('_head') and not ob.animation_data:
            ph = rnd.uniform(0, 6)
            for f in range(0, NF, 24):
                ob.rotation_euler = (0.03*math.sin(f*0.05 + ph), 0.02*math.sin(f*0.03 + ph), 0.07*math.sin(f*0.04 + ph))
                ob.keyframe_insert('rotation_euler', frame=f)
    for c_ in CAMS.values():
        for fc in all_fcurves(c_):
            if fc.data_path == 'rotation_euler':
                m = fc.modifiers.new('NOISE'); m.scale = 40; m.strength = 0.012; m.phase = rnd.uniform(0, 50)
    def punch(cname, f, amt=1.25, hold=None):
        c_ = CAMS[cname]; L0 = c_.data.lens
        c_.data.lens = L0; c_.data.keyframe_insert('lens', frame=f)
        c_.data.lens = L0*amt; c_.data.keyframe_insert('lens', frame=f + 5)
        if hold: c_.data.lens = L0*amt; c_.data.keyframe_insert('lens', frame=hold)
    for cname, f in punches:
        punch(cname, f)


def finish(world_col=(0.55, 0.78, 1.0), exposure=0.75, first_cam=None):
    """bind cameras to markers, set the house look, render stills (argv[4]) or the animation"""
    for name, f in CAM_SWITCH:
        m = S.timeline_markers.new(name, frame=f); m.camera = CAMS[name]
    S.camera = CAMS[first_cam or CAM_SWITCH[0][0]]
    w = bpy.data.worlds.new('w'); S.world = w; w.color = world_col
    S.render.resolution_x, S.render.resolution_y = 1080, 1920
    S.render.resolution_percentage = int(RES*100)
    S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 92
    S.render.filepath = OUT
    S.view_settings.view_transform = 'Standard'; S.view_settings.exposure = exposure
    S.render.engine = 'BLENDER_WORKBENCH'
    shd = S.display.shading
    shd.light = 'STUDIO'; shd.color_type = 'MATERIAL'; shd.studio_light = 'paint.sl'
    shd.show_shadows = True; shd.shadow_intensity = 0.2
    shd.show_cavity = True; shd.cavity_type = 'WORLD'; shd.show_specular_highlight = True
    S.display.render_aa = 'FXAA'
    for c_ in CAMS.values(): c_.data.clip_end = 3000
    if STILLS:
        for f in STILLS:
            S.frame_set(f); S.render.filepath = OUT + '%04d' % f; bpy.ops.render.render(write_still=True)
    else:
        bpy.ops.render.render(animation=True)
