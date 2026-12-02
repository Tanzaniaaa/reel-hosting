import bpy, math, sys, random, json, os
from mathutils import Vector, Euler
random.seed(7)
argv = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
RES = float(argv[0]) if argv else 0.75
OUT = argv[1] if len(argv) > 1 else '/home/claude/ep/frames/f_'
FS = int(argv[2]) if len(argv) > 2 else 0
FE = int(argv[3]) if len(argv) > 3 else None
STILLS = [int(x) for x in argv[4].split(',')] if len(argv) > 4 else None

TL = json.load(open('/home/claude/ep/timeline.json'))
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
    c.rotation_euler = q.to_euler()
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

# ================================================================= SET A: main corridor (x=0)
for i, n in enumerate([247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257]):
    carriage(-i*L, n, npcs=(3 if i > 0 else 0))
box('endcap', (0, -11*L-0.2, H/2), (W, 0.2, H), C['trim'])
box('hang', (0, -6.2, 2.25), (1.3, 0.05, 0.6), C['sign'], 0.03)
text('CARRIAGE', (0, -6.17, 2.42), 0.14, C['ink'])
text('247', (0, -6.17, 2.2), 0.34, C['ink'])
for sx in (-0.5, 0.5): box('wire', (sx, -6.2, 2.6), (0.02, 0.02, 0.2), C['pole'])
# sleeping passengers in 247 (night shot)
sleepers_A = []
for (px, py, sx) in ((-1.0, -3.6, -1), (1.0, -8.4, 1), (-1.0, -10.8, -1)):
    rt, hd = npc(Vector((px, py, 0)), random.choice(NPC_COLS), sit=True, face=(-math.pi/2 if sx > 0 else math.pi/2))
    hd.rotation_euler = (0.35, 0.25, 0)
    sleepers_A.append((rt, hd))
zz = []
for k, (px, py) in enumerate(((-0.75, -3.6), (0.75, -8.4), (-0.75, -10.8))):
    z = text('Z z', (px, py, 2.25), 0.16, C['white'], rot=FACE_NY)
    zz.append(z)

# ================================================================= SET B: last carriage + outside (x=40)
EX = 40.0
carriage(0, None, x=EX, npcs=0, poles=False, endframe=True)
ye = -L
hinge = empty('hinge', (EX-0.5, ye+0.0, 0))
box('door', (0.5, 0, 1.05), (1.0, 0.12, 2.1), C['steel'], 0.03, hinge)
for k in range(5):
    box('haz', (0.5, 0.065, 0.15 + k*0.42), (1.0, 0.01, 0.12), C['hazard'], 0, hinge)
wheel = empty('wheel', (0.5, 0.11, 1.3), hinge)
wheel.rotation_euler = (math.pi/2, 0, 0)
bpy.ops.mesh.primitive_torus_add(major_radius=0.22, minor_radius=0.035, location=(0, 0, 0))
t_ = bpy.context.object; t_.data.materials.append(C['red']); t_.parent = wheel
for k in range(3):
    box('spoke', (0, 0, 0), (0.44, 0.03, 0.03), C['red'], 0, wheel).rotation_euler = (0, k*math.pi/3, 0)
cyl('hub', (0, 0, 0), 0.05, 0.06, C['red'], rot=(math.pi/2, 0, 0), parent=wheel)
box('dsign', (EX, ye+0.3, 2.42), (1.7, 0.03, 0.46), C['white'], 0.02)
text('DO NOT OPEN', (EX, ye+0.325, 2.5), 0.2, C['red'])
text('EVER. WE MEAN IT.', (EX, ye+0.325, 2.31), 0.1, C['ink'])
sphere('redlamp', (EX+1.0, ye+0.2, 2.42), 0.08, C['red'])
box('endwall', (EX-1.2, ye, H/2), (0.9, 0.2, H), C['steel'])
box('endwall2', (EX+1.2, ye, H/2), (0.9, 0.2, H), C['steel'])
# exterior shell of the last carriages
for i in range(0, 6):
    y0 = 0 + i*L*1.02  # this carriage and the ones in front (+Y)
    yc = y0 - L/2
    for sx in (-1, 1):
        box('shell', (EX + sx*1.75, yc, 1.3), (0.06, L, 3.0), C['shell'])
        box('stripe', (EX + sx*1.785, yc, 1.0), (0.02, L, 0.25), C['shell2'])
        for k in range(4):
            box('swin', (EX + sx*1.785, y0 - 1.6 - k*2.9, 1.55), (0.02, 1.9, 0.9), C['win'])
    box('roof', (EX, yc, 2.85), (3.6, L, 0.2), C['shell2'], 0.05)
    box('under', (EX, yc, -0.45), (3.0, L-0.6, 0.8), C['ink'])
    for wy in (y0-2, y0-L+2):
        for sx in (-1, 1):
            cyl('wheel', (EX + sx*0.75, wy, -0.55), 0.36, 0.12, C['steel'], rot=(0, math.pi/2, 0))
box('backwall_top', (EX, ye-0.02, 2.85), (3.6, 0.1, 0.4), C['shell2'])
for sx in (-1, 1):
    box('backside', (EX + sx*1.68, ye-0.02, 1.3), (0.18, 0.12, 3.0), C['shell'])
# speaker above door (outside face)
spk = box('speaker', (EX+0.95, ye-0.14, 2.35), (0.5, 0.12, 0.34), C['grey'], 0.03)
for k in range(5):
    box('grille', (0, -0.065, -0.12 + k*0.06), (0.4, 0.01, 0.025), C['ink'], 0, spk)
# back platform
PY = ye - 1.2
box('platform', (EX, PY, -0.05), (3.0, 2.2, 0.12), C['steel'], 0.02)
for sx in (-1, 1):
    box('railS', (EX + sx*1.45, PY, 0.95), (0.06, 2.2, 0.06), C['ink'])
    for py in (ye-0.2, PY, ye-2.25):
        box('postS', (EX + sx*1.45, py, 0.48), (0.06, 0.06, 0.96), C['ink'])
box('railB', (EX, ye-2.25, 0.95), (2.96, 0.06, 0.06), C['ink'])
for px in (-0.9, -0.3, 0.3, 0.9):
    box('postB', (EX+px, ye-2.25, 0.48), (0.05, 0.05, 0.96), C['ink'])
# ground + world outside (moves -Y while the train runs)
box('ground', (EX, -100, -1.05), (400, 600, 0.1), C['grass'])
mover = empty('mover', (0, 0, 0))
for sx in (-1, 1):
    box('rail', (EX + sx*0.72, -60, -0.88), (0.08, 600, 0.12), C['rail'])   # rails are uniform: static
box('ballast', (EX, -60, -0.99), (2.6, 600, 0.06), C['dirt'])
for k in range(520):
    box('sl', (EX, 120 - k*0.8, -0.95), (2.0, 0.22, 0.08), C['sleeper'], 0, mover)
for k in range(140):
    side = random.choice((-1, 1)); dx = side*random.uniform(4.0, 30.0)
    ty = random.uniform(-260, 120)
    th = random.uniform(1.6, 3.2)
    cyl('trunk', (EX+dx, ty, -1.0 + th/2), 0.18, th, C['trunk'], parent=mover, verts=8)
    lc = random.choice((C['leaf'], C['leaf2']))
    box('leaves', (EX+dx, ty, -1.0 + th + 0.7), (1.6, 1.6, 1.5), lc, 0.25, mover)
for k in range(260):
    side = random.choice((-1, 1)); dx = side*random.uniform(1.8, 25.0)
    box('tuft', (EX+dx, random.uniform(-260, 120), -0.95), (0.25, 0.25, 0.18), random.choice((C['grass2'], C['flower'], C['flower2'])), 0, mover)
for k in range(12):
    sphere('hill', (EX + random.uniform(-160, 160), -330 - random.uniform(0, 80), -10), random.uniform(25, 45), C['hill'], (1.6, 1, 0.55))

# ================================================================= SET C: grandma / rules / conductor (x=-40)
CX = -40.0
carriage(0, 248, x=CX, npcs=0, seats=True, poles=False)
g_root, g_head = npc(Vector((CX-1.0, -3.6, 0)), C['purple'], sit=True, face=math.pi/2, hair=C['grey'])
for sx in (-1, 1):  # glasses
    box('glass', (sx*0.1, -0.245, 0.33), (0.13, 0.01, 0.1), C['white'], 0.01, g_head)
needles = empty('needles', (CX-0.65, -3.6, 1.15))
cyl('n1', (0, 0, 0), 0.012, 0.5, C['gold'], rot=(0.6, 0, 0.5), parent=needles, verts=8)
cyl('n2', (0, 0, 0), 0.012, 0.5, C['gold'], rot=(-0.6, 0, -0.5), parent=needles, verts=8)
# long scarf snaking along the aisle
scarf_pts = []
for k in range(70):
    u = k/69
    y = -3.6 - u*8.0
    x = CX - 0.6 + 0.55*math.sin(u*9) * (u**0.6)
    z = 1.1 - min(1.0, u*6)*1.08
    scarf_pts.append((x, y, max(0.03, z)))
for k, p in enumerate(scarf_pts):
    box('scarf', p, (0.32, 0.14, 0.05), C['red'] if (k//2) % 2 else C['white'], 0.01)
# rule poster on right wall
px_, py_ = CX + 1.53, -7.8
box('poster', (px_, py_, 1.55), (0.03, 1.9, 1.4), C['white'], 0.02)
box('posterhd', (px_-0.02, py_, 2.05), (0.01, 1.9, 0.36), C['red'])
ROT_W = (math.pi/2, 0, -math.pi/2)  # readable from -X
text('RULE #1', (px_-0.035, py_, 2.05), 0.24, C['white'], rot=ROT_W)
text('NEVER, EVER', (px_-0.025, py_, 1.62), 0.22, C['ink'], rot=ROT_W)
text('OPEN THE', (px_-0.025, py_, 1.36), 0.22, C['ink'], rot=ROT_W)
text('LAST DOOR.', (px_-0.025, py_, 1.1), 0.22, C['red'], rot=ROT_W)
# conductor (tall, navy, cap, moustache)
c_root, c_head = npc(Vector((CX, -10.6, 0)), C['navy'], sit=False, face=math.pi, scale=1.18)
box('cap', (0, 0.0, 0.55), (0.52, 0.52, 0.16), C['navy'], 0.03, c_head)
box('capband', (0, 0, 0.49), (0.53, 0.53, 0.05), C['gold'], 0, c_head)
box('visor', (0, -0.3, 0.47), (0.5, 0.18, 0.04), C['ink'], 0.01, c_head)
box('stache', (0, -0.245, 0.22), (0.26, 0.03, 0.06), C['ink'], 0.01, c_head)
for k in range(3):
    sphere('btn', (0, -0.17, 1.25 - k*0.17), 0.03, C['gold'], parent=c_root)

# ================================================================= SET D: school (x=-80)
DX = -80.0
carriage(0, 100, x=DX, npcs=0, seats=False, poles=False)
box('board', (DX, -11.7, 1.55), (2.6, 0.06, 1.3), C['board'], 0.02)
box('boardfr', (DX, -11.73, 1.55), (2.75, 0.04, 1.45), C['trunk'], 0.02)
text('TODAY: TRAINS', (DX, -11.66, 1.98), 0.15, C['chalk'], extrude=0.002)
text('TOMORROW: TRAINS', (DX, -11.66, 1.78), 0.11, C['chalk'], extrude=0.002)
# chalk drawing of a train
for k in range(3):
    box('chk', (DX - 0.6 + k*0.42, -11.665, 1.35), (0.36, 0.005, 0.22), C['chalk'])
    for sx in (-0.1, 0.1):
        cyl('chw', (DX - 0.6 + k*0.42 + sx, -11.663, 1.21), 0.04, 0.005, C['chalk'], rot=(math.pi/2, 0, 0), verts=12)
for rowy in (-4.0, -6.0, -8.0):
    for sx in (-0.85, 0.85):
        box('desk', (DX+sx, rowy-0.55, 0.72), (0.9, 0.5, 0.06), C['trunk'], 0.02)
        box('deskleg', (DX+sx, rowy-0.55, 0.36), (0.8, 0.4, 0.7), C['trunk'], 0.0)
        box('chair', (DX+sx, rowy, 0.45), (0.5, 0.5, 0.08), C['seat'], 0.02)
students = []
for rowy in (-4.0, -6.0, -8.0):
    for sx in (-0.85, 0.85):
        if rowy == -6.0 and sx < 0: continue   # hero's seat
        rt, hd = npc(Vector((DX+sx, rowy, 0)), random.choice(NPC_COLS), sit=True, face=0.0)
        students.append((rt, hd))
t_root, t_head = npc(Vector((DX+0.95, -10.9, 0)), C['npc3'], face=math.pi, hair=C['ink'])

# ================================================================= SET E: window (x=80)
WX = 80.0
carriage(0, 247, x=WX, npcs=0, seats=False, poles=False)
STREAK_COLS = [C['grass'], C['leaf'], C['leaf2'], C['hill'], C['trunk'], C['win'], C['white'], C['grass2']]
streaks = []
def window_blur(side, wyc, n=16):
    wy0, wy1, wz0, wz1 = wyc-0.95, wyc+0.95, 1.12, 1.98
    wxp = WX + side*1.538
    for k in range(n):
        ln = random.uniform(0.25, 0.9); hz = random.uniform(0.025, 0.12)
        z = random.uniform(wz0+0.03, wz1-0.03)
        st = box('streak', (wxp, 0, z), (0.004, ln, hz), random.choice(STREAK_COLS), 0)
        period = random.randint(5, 11); ph = random.randint(0, period)
        st.location.y = wy1; st.keyframe_insert('location', index=1, frame=ph)
        st.location.y = wy0; st.keyframe_insert('location', index=1, frame=ph+period)
        streaks.append(st)
    mx = WX + side*1.53
    for yy in (wy0-0.2, wy1+0.2):
        box('mask', (mx, yy, 1.55), (0.04, 0.6, 1.2), C['wall'])
    box('maskT', (mx, wyc, 2.27), (0.04, 2.4, 0.6), C['wall'])
    box('maskB', (mx, wyc, 0.83), (0.04, 2.4, 0.6), C['wall'])
for i in range(4):
    window_blur(-1, -1.6 - i*2.9)
for i in range(1, 4):
    window_blur(1, -1.6 - i*2.9)
box('sill', (WX+1.48, -4.5, 1.08), (0.14, 2.0, 0.06), C['trim'])

# ================================================================= SET F: night walk (x=-120)
FX = -120.0
for i, n in enumerate([248, 300, 400, 499, 500]):
    carriage(-i*L, n, x=FX, npcs=2)

# ================================================================= lights / world / render
w = bpy.data.worlds.new('w'); S.world = w; w.color = (0.55, 0.78, 1.0)

def anim_cyclic(o):
    ad = o.animation_data
    if not ad or not ad.action: return
    fcs = getattr(ad.action, 'fcurves', None)
    if fcs is None:
        try: fcs = ad.action.layers[0].strips[0].channelbags[0].fcurves
        except Exception: fcs = []
    for fc in fcs:
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
        fc.modifiers.new('CYCLES')

for s in streaks: anim_cyclic(s)

def all_fcurves(o):
    ad = o.animation_data
    if not ad or not ad.action: return []
    fcs = getattr(ad.action, 'fcurves', None)
    if fcs is None:
        try: fcs = ad.action.layers[0].strips[0].channelbags[0].fcurves
        except Exception: fcs = []
    return fcs

# ================================================================= SHOTS
def sh(n): return SH[n]
expo(0, EXPO_DAY)

# 1 HOOK — rocket down the endless train
a, b = sh('hook'); c = cam('c_hook', 16)
camkey(c, a, (0, -1.5, 1.55), (0, -40, 1.4), 0.3)
camkey(c, a+50, (0, -45, 1.45), (0, -90, 1.4), -0.2)
camkey(c, a+100, (0, -95, 1.5), (0, -140, 1.45), 0.15)
camkey(c, b, (0, -118, 1.55), (0, -160, 1.5), 0.0)

# 2 WAVE — hero under carriage 247 sign
a, b = sh('wave'); c = cam('c_wave', 28)
h = Hero('h_wave', (-0.5, -8.6, 0), face=math.pi); h.visible(a, b)
campath(c, a, b, (0.4, -2.0, 1.5), (-0.2, -10, 1.9), (0.3, -5.0, 1.5), (-0.25, -10, 1.95))
for i, f in enumerate(range(a, b, 10)):
    h.armR.rotation_euler = (0, 0, 0);
    h.armR.rotation_euler = (0, -2.6 + (0.35 if i % 2 else -0.35), 0); K(h.armR, 'rotation_euler', f)
h.smile(a)
for f in range(a, b, 15):
    K(h.head, 'rotation_euler', f, (0, 0.12*math.sin(f*0.2), 0))

# 3 GRANDMA — follow the scarf to grandma
a, b = sh('grandma'); c = cam('c_grandma', 24)
campath(c, a, b, (CX+0.3, -12.0, 0.45), (CX-0.5, -9.0, 0.1), (CX+0.5, -6.2, 1.35), (CX-1.0, -3.6, 1.55), n=8)
for i, f in enumerate(range(a, b, 6)):
    needles.rotation_euler = (0, 0, 0.25 if i % 2 else -0.25); K(needles, 'rotation_euler', f)
for f in range(a, b, 20):
    K(g_head, 'rotation_euler', f, (0.15, 0, 0.1*math.sin(f*0.1)))

# 4 SCHOOL — classroom, hero raises hand at "asks questions"
a, b = sh('school'); c = cam('c_school', 22)
campath(c, a, b, (DX+0.3, -0.6, 2.35), (DX, -11.7, 1.2), (DX+0.2, -2.0, 2.2), (DX-0.3, -11.7, 1.3), n=6)
h = Hero('h_school', (DX-0.85, -6.0, 0.0), face=0.0, sit=True); h.visible(a, b)
f_q = vf('4b', 0.72)
K(h.armR, 'rotation_euler', f_q-4, (0, 0, 0)); K(h.armR, 'rotation_euler', f_q+2, (0, -math.pi*0.95, 0))
K(h.armR, 'rotation_euler', b, (0, -math.pi*0.95, 0))
K(t_head, 'rotation_euler', a, (0, 0, 0)); K(t_head, 'rotation_euler', f_q, (0, 0, 0))
K(t_head, 'rotation_euler', f_q+6, (-0.1, 0, -0.35)); K(t_head, 'rotation_euler', b, (-0.1, 0, -0.35))
for rt, hd in students:
    K(hd, 'rotation_euler', f_q+2, (0, 0, 0))
    K(hd, 'rotation_euler', f_q+10, (0, 0, random.choice((-1, 1))*0.9))
    K(hd, 'rotation_euler', b, (0, 0, random.choice((-1, 1))*0.9))

# 5 WINDOW — face at the blur
a, b = sh('window'); c = cam('c_window', 30)
h = Hero('h_window', (WX+0.45, -4.95, 0), face=math.pi/2); h.visible(a, b)
campath(c, a, b, (WX+1.45, -3.3, 1.78), (WX+0.8, -5.0, 1.62), (WX+1.45, -3.65, 1.76), (WX+0.8, -5.0, 1.62))
K(h.head, 'rotation_euler', a, (0, 0, 0)); K(h.head, 'rotation_euler', vf('5', 0.6), (0, 0, 0))
K(h.head, 'rotation_euler', vf('5', 0.68), (0, 0, 1.2)); K(h.head, 'rotation_euler', b, (0, 0, 1.2))
h.armL.rotation_euler = (-1.0, 0, 0.0); K(h.armL, 'rotation_euler', a)

# 6 RULE — reading the rule poster
a, b = sh('rule'); c = cam('c_rule', 26)
h = Hero('h_rule', (CX+0.1, -6.6, 0), face=0.86); h.visible(a, b)
campath(c, a, b, (CX-0.35, -4.0, 1.85), (CX+0.95, -7.6, 1.55), (CX-0.25, -4.7, 1.8), (CX+1.05, -7.7, 1.55))
K(h.head, 'rotation_euler', a, (0.15, 0, 0)); K(h.head, 'rotation_euler', b, (0.05, 0, 0.1))
h.shock(vf('6', 0.55))

# 7 CONDUCTOR — looking up at the conductor
a, b = sh('conductor'); c = cam('c_conductor', 22)
h = Hero('h_conductor', (CX+0.15, -9.0, 0), face=0.0); h.visible(a, b)
cut7 = vf('7b') - 6
campath(c, a, cut7, (CX-0.45, -7.4, 1.2), (CX, -10.6, 2.35), (CX-0.4, -7.8, 1.15), (CX, -10.6, 2.4))
c2_ = cam('c_conductor2', 26)
campath(c2_, cut7, b, (CX+0.4, -11.85, 2.3), (CX+0.15, -9.0, 1.65), (CX+0.38, -11.7, 2.25), (CX+0.15, -9.0, 1.7))
f_ng = vf('7', 0.75)
for i, f in enumerate(range(f_ng, f_ng+30, 6)):
    K(c_head, 'rotation_euler', f, (0.1, 0, 0.3 if i % 2 else -0.3))
K(c_head, 'rotation_euler', f_ng+34, (0.15, 0, 0))
f_pr = vf('7b', 0.15)
K(h.head, 'rotation_euler', f_pr, (-0.3, 0, 0))   # looking up
for i, f in enumerate(range(vf('7b', 0.72), vf('7b', 0.72)+24, 6)):
    K(h.head, 'rotation_euler', f, (-0.3, 0, 0.0) if i % 2 else (-0.1, 0, 0))   # nodding
K(h.head, 'rotation_euler', a, (-0.35, 0, 0))
h.smile(vf('7b', 0.8))

# 8 NIGHT — sneaking with a flashlight
a, b = sh('night'); c = cam('c_night', 26)
expo(a-1, EXPO_DAY); expo(a, EXPO_NIGHT)
h = Hero('h_night', (0.0, -1.5, 0), face=0.0); h.visible(a, b)
h.walk(a, b, (0.0, -1.0, 0), (0.0, -6.0, 0), step=12, swing=0.35)
flash = empty('flash', (0, -0.05, -0.52), h.armR)
cyl('torch', (0, 0, 0), 0.05, 0.28, C['ink'], rot=(math.pi/2, 0, 0), parent=flash, verts=12)
cyl('lens', (0, -0.15, 0), 0.06, 0.02, C['flower'], rot=(math.pi/2, 0, 0), parent=flash, verts=12)
bpy.ops.mesh.primitive_cone_add(radius1=0.0, radius2=0.9, depth=4.0, location=(0, -2.15, 0), rotation=(math.pi/2, 0, 0), vertices=24)
cone = bpy.context.object; cone.data.materials.append(C['beam']); cone.parent = flash
cone.rotation_euler = (-math.pi/2, 0, 0)
vis_tree(flash, a, b)
for (rt, hd) in sleepers_A: pass
h.armR.rotation_euler = (-1.35, 0, 0)
for f in range(a, b+1, 12): K(h.armR, 'rotation_euler', f)
campath(c, a, b, (0.6, -8.8, 1.1), (0, -2.0, 1.6), (0.5, -9.4, 1.05), (0, -4.0, 1.5))
for i, z in enumerate(zz):
    for f in range(a, b, 12):
        K(z, 'location', f, (z.location.x, z.location.y, 2.2 + 0.08*((f//12 + i) % 2)))
# cut the night grade off again later
expo(sh('lastdoor')[1], EXPO_NIGHT)

# 9 WALK — speed-walk montage through carriages 248, 300, 400, 499
a, b = sh('walk'); c = cam('c_walk', 22)
h = Hero('h_walk', (FX, -1, 0), face=0.0); h.visible(a, b)
h.walk(a, b, (FX, -2.0, 0), (FX, -50.0, 0), step=6, swing=0.7)
flash2 = empty('flash2', (0, -0.05, -0.52), h.armR)
cyl('torch', (0, 0, 0), 0.05, 0.28, C['ink'], rot=(math.pi/2, 0, 0), parent=flash2, verts=12)
vis_tree(flash2, a, b)
for f in range(a, b+1, 6): K(h.armR, 'rotation_euler', f, (-1.35, 0, 0))
for i in range(9):
    u = i/8; f = round(lerp(a, b, u)); yy = lerp(-2.0, -50.0, u)
    camkey(c, f, (FX+0.35, yy+3.2, 1.75), (FX, yy-6, 1.55))

# 10 LAST DOOR — approaching in the dark
a, b = sh('lastdoor'); c = cam('c_lastdoor', 24)
h = Hero('h_last', (EX, -6, 0), face=0.0); h.visible(a, b)
h.walk(a, b-12, (EX, -6.5, 0), (EX, -10.4, 0), step=9, swing=0.4)
fl3 = empty('flash3', (0, -0.05, -0.52), h.armR)
cyl('torch', (0, 0, 0), 0.05, 0.28, C['ink'], rot=(math.pi/2, 0, 0), parent=fl3, verts=12)
vis_tree(fl3, a, b)
campath(c, a, b, (EX+0.6, -3.2, 1.85), (EX, -12, 1.7), (EX+0.5, -6.4, 1.8), (EX, -12, 1.8))
for f in range(a, b+1, 9): K(h.armR, 'rotation_euler', f, (-1.35, 0, 0))

# 11 WHEEL — hands on the wheel, turn
a, b = sh('wheel'); c = cam('c_wheel', 35)
h = Hero('h_wheel', (EX-0.15, -11.3, 0), face=0.0); h.visible(a, b)
for arm in h.arms: K(arm, 'rotation_euler', a, (-1.5, 0, 0))
h.armL.rotation_euler = (-1.5, 0, 0.35); K(h.armL, 'rotation_euler', a)
h.armR.rotation_euler = (-1.5, 0, -0.35); K(h.armR, 'rotation_euler', a)
f0 = vf('11', 0.55)
K(wheel, 'rotation_euler', a, (math.pi/2, 0, 0)); K(wheel, 'rotation_euler', f0, (math.pi/2, 0, 0))
K(wheel, 'rotation_euler', b, (math.pi/2, math.pi*1.1, 0))
camshake(c, a, b, (EX+0.95, -10.4, 2.0), (EX-0.05, -11.9, 1.3), amp=0.008, decay=999, every=3)

# 12 OPEN — door swings, daylight floods in, wind
a, b = sh('open'); c = cam('c_open', 22)
h = Hero('h_open', (EX, -11.2, 0), face=0.0); h.visible(a, b)
fo = a + 8
K(hinge, 'rotation_euler', a, (0, 0, 0)); K(hinge, 'rotation_euler', fo, (0, 0, 0))
K(hinge, 'rotation_euler', fo+28, (0, 0, math.radians(-110)))
expo(a, EXPO_NIGHT); expo(fo+4, EXPO_NIGHT); expo(fo+22, 2.2); expo(fo+50, EXPO_DAY)
for arm, s in ((h.armL, 1), (h.armR, -1)):
    K(arm, 'rotation_euler', fo+10, (0, 0, 0)); K(arm, 'rotation_euler', fo+22, (-1.9, 0, s*0.35))
    K(arm, 'rotation_euler', fo+60, (-0.3, 0, s*0.2))
for i, f in enumerate(range(fo+20, b, 4)):
    K(h.pom, 'location', f, (0.02*(1 if i % 2 else -1), 0.04, 0.69))
campath(c, a, b, (EX+0.9, -8.6, 1.0), (EX-0.1, -14, 1.6), (EX+0.6, -9.6, 1.05), (EX-0.1, -14, 1.5))

# 13 OUTSIDE — on the back platform, tracks forever
a, b = sh('outside'); c = cam('c_outside', 20)
h = Hero('h_out', (EX-0.2, ye-1.6, 0), face=0.0); h.visible(a, b + (sh('stop')[1]-sh('stop')[0]))
for arm in h.arms: K(arm, 'rotation_euler', a, (-0.2, 0, 0))
for i, f in enumerate(range(a, sh('stop')[0], 4)):
    K(h.pom, 'location', f, (0.025*(1 if i % 2 else -1), 0.05, 0.69))
campath(c, a, b, (EX+0.6, ye-0.3, 1.75), (EX-0.4, ye-14, 0.4), (EX+0.9, ye-0.6, 1.6), (EX-0.6, ye-14, 0.2))

# train motion: mover runs -Y at speed, then brakes in the STOP shot
sa, sb = sh('stop')
V = 14.0/FPS
def mover_y(f):
    if f <= sa+6: return -V*f
    t = min(f - (sa+6), 24); return -V*(sa+6) - V*(t - t*t/48)
OFF = -mover_y(sh('open')[0]) + 20
for f in [0] + list(range(sh('open')[0]-30, sa+7, 30)) + list(range(sa+6, sa+32, 2)) + [sb]:
    mover.location = (0, mover_y(f) + OFF, 0); mover.keyframe_insert('location', index=1, frame=f)
for fc in all_fcurves(mover):
    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
# keep the visible world inside the ~380 m of track we built: wrap offset per shot
# (mover only matters while the outside is visible: shots open/outside/stop/silent/speaker/voice)
off = -mover_y(sh('open')[0])
mover.location.x = 0

# 14 STOP — brake, shake, hero stumbles
a, b = sh('stop'); c = cam('c_stop', 20)
fs = a + 6
camshake(c, a, b, (EX+0.75, ye-0.45, 1.7), (EX-0.5, ye-14, 0.3), amp=0.12, decay=10, every=2)
K(h.body, 'rotation_euler', fs, (0, 0, 0)); K(h.body, 'rotation_euler', fs+5, (-0.35, 0, 0))
K(h.body, 'rotation_euler', fs+16, (0, 0, 0))
for arm in h.arms:
    K(arm, 'rotation_euler', fs, (-0.2, 0, 0)); K(arm, 'rotation_euler', fs+5, (-1.6, 0, 0))
    K(arm, 'rotation_euler', fs+20, (-1.2, 0, 0))
K(h.pom, 'location', fs+1, (0, 0.0, 0.69))
h.shock(fs+2, 4)

# 15 SILENT — wide shot of the stopped train
a, b = sh('silent'); c = cam('c_silent', 30)
h2 = Hero('h_silent', (EX-0.3, ye-1.7, 0), face=math.pi*0.0); h2.visible(a, b)
for arm in h2.arms: K(arm, 'rotation_euler', a, (-1.2, 0, 0))
campath(c, a, b, (EX-6.0, ye-16, 2.0), (EX, ye+4, 1.2), (EX-5.0, ye-14.5, 1.9), (EX, ye+4, 1.2))

# 16 SPEAKER — crackle
a, b = sh('speaker'); c = cam('c_speaker', 30)
base = Vector((EX+0.4, ye-1.5, 1.95))
for f in range(a, b+1, 2):
    j = random.uniform(-0.01, 0.01)
    camkey(c, f, base + Vector((j, 0.004*(f-a)*0.3, j)), (EX+0.95, ye-0.14, 2.35))
for f in range(a, b, 3):
    K(spk, 'location', f, (EX+0.95 + random.uniform(-0.008, 0.008), ye-0.14, 2.35 + random.uniform(-0.008, 0.008)))
h3 = Hero('h_spk', (EX-0.3, ye-1.7, 0), face=math.pi*0.85); h3.visible(a, b)

# 17 VOICE — hero shocked close-up, PART 2
a, b = sh('voice'); c = cam('c_voice', 34)
h4 = Hero('h_voice', (EX-0.2, ye-1.4, 0), face=0.0); h4.visible(a, b)
K(h4.head, 'rotation_euler', a, (0.25, 0, 0.5))   # looking up at the speaker
h4.shock(vf('17', 0.1), 5)
K(h4.head, 'rotation_euler', vf('17', 0.8), (0.25, 0, 0.5)); K(h4.head, 'rotation_euler', vf('17', 0.8)+8, (0, 0, 0))
fz = vf('17', 0.9)
camkey(c, a, (EX-0.2, ye-2.95, 1.72), (EX-0.2, ye-1.2, 1.72))
campath(c, fz, b, (EX-0.2, ye-2.95, 1.72), (EX-0.2, ye-1.2, 1.72), (EX-0.2, ye-2.35, 1.74), (EX-0.2, ye-1.2, 1.74), n=4)

# ---------------------------------------------------------------- camera switching
order = ['hook', 'wave', 'grandma', 'school', 'window', 'rule', 'conductor', 'night', 'walk',
         'lastdoor', 'wheel', 'open', 'outside', 'stop', 'silent', 'speaker', 'voice']
for n in order:
    m = S.timeline_markers.new(n, frame=sh(n)[0]); m.camera = CAMS['c_'+n]
m = S.timeline_markers.new('conductor2', frame=cut7); m.camera = CAMS['c_conductor2']
S.camera = CAMS['c_hook']
expo(sh('outside')[0], EXPO_DAY)

# constant interpolation for exposure jumps where needed
for fc in all_fcurves(S):
    pass

# ---------------------------------------------------------------- render
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.render.resolution_percentage = int(RES*100)
S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 92
S.render.filepath = OUT
S.view_settings.view_transform = 'Standard'
S.view_settings.exposure = EXPO_DAY
S.render.engine = 'BLENDER_WORKBENCH'
shd = S.display.shading
shd.light = 'STUDIO'; shd.color_type = 'MATERIAL'; shd.studio_light = 'paint.sl'
shd.show_shadows = True; shd.shadow_intensity = 0.3
shd.show_cavity = True; shd.cavity_type = 'WORLD'
shd.show_specular_highlight = True
S.display.render_aa = 'FXAA'
if STILLS:
    for f in STILLS:
        S.frame_set(f); S.render.filepath = OUT + '%04d' % f; bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
