import sys, json, math, random
SRC = open('/home/claude/ep/episode.py').read()
exec(SRC[:SRC.index('# ================================================================= SET A')])
random.seed(88)
TL = json.load(open('/home/claude/smile/timeline.json'))
SH = {s['name']: (s['a'], s['b']) for s in TL['shots']}
VO = {v['line']: v for v in TL['vo']}
S.frame_start, S.frame_end = FS, (FE if FE is not None else TL['frames']-1)
NF = TL['frames']
def sh(n): return SH[n]
def vf(line, frac=0.0): v = VO[line]; return round((v['start'] + frac*v['dur'])*30)
CAM_SWITCH = []
OFF = (0.001, 0.001, 0.001); ON = (1, 1, 1)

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

# ================================================================= SET L: dining room (x=0)
WALL = mat('wallp', (0.78, 0.93, 0.9)); WALL2 = mat('wallp2', (0.7, 0.88, 0.85)); WOOD = mat('woodf', (0.62, 0.42, 0.25))
box('floorL', (0, 0, -0.05), (9, 8, 0.1), WOOD)
box('wallLB', (0, 4, 1.6), (9, 0.1, 3.2), WALL); box('wallLL', (-4.5, 0, 1.6), (0.1, 8, 3.2), WALL); box('wallLR', (4.5, 0, 1.6), (0.1, 8, 3.2), WALL)
for k in range(9): box('wstripe', (-4 + k, 3.94, 1.6), (0.25, 0.01, 3.2), WALL2)
box('ceilL', (0, 0, 3.25), (9, 8, 0.1), mat('ceilb', (1, 1, 1)))
box('table', (0, 1.0, 0.78), (2.4, 1.4, 0.08), WOOD, 0.02)
for sx in (-1, 1):
    for sy in (-1, 1): box('tleg', (sx*1.05, 1.0 + sy*0.55, 0.38), (0.08, 0.08, 0.76), WOOD)
box('cloth', (0, 1.0, 0.83), (2.0, 1.1, 0.01), mat('cloth', (1, 0.95, 0.9)))
for (x, y) in ((-0.7, 0.6), (0.7, 0.6), (-0.7, 1.4), (0.7, 1.4)):
    cyl('plate', (x, y, 0.85), 0.17, 0.02, C['white']); box('food', (x, y, 0.88), (0.14, 0.12, 0.05), mat('food', (0.9, 0.55, 0.2)), 0.02)
cyl('vase', (0, 1.0, 0.98), 0.07, 0.28, C['red']); sphere('flowerv', (0, 1.0, 1.18), 0.11, C['flower'])
# smiling photos on the back wall
for k, x in enumerate((-3.2, -1.9, 1.9, 3.2)):
    box('pframe', (x, 3.93, 2.1), (0.9, 0.04, 0.7), C['gold'], 0.02)
    box('pic', (x, 3.9, 2.1), (0.76, 0.01, 0.56), mat(f'pic{k}', [(1, 0.9, 0.5), (0.7, 0.9, 1), (1, 0.75, 0.8), (0.8, 1, 0.75)][k]))
    for (px, pz, ang) in ((-0.1, 2.05, 0.6), (0, 2.02, 0), (0.1, 2.05, -0.6)):
        box('psm', (x + px, 3.885, pz), (0.09, 0.01, 0.025), C['ink']).rotation_euler = (0, ang, 0)
    for sx in (-0.12, 0.12): box('peye', (x + sx, 3.885, 2.2), (0.04, 0.01, 0.06), C['ink'])
# the rule, embroidered
box('rframe', (0, 3.92, 2.25), (2.0, 0.05, 1.0), WOOD, 0.03); box('rcloth', (0, 3.89, 2.25), (1.8, 0.01, 0.82), mat('rcl', (1, 0.97, 0.88)))
text('NEVER STOP', (0, 3.88, 2.4), 0.2, C['red'], rot=FACE_NY, extrude=0.003)
text('SMILING', (0, 3.88, 2.12), 0.24, C['red'], rot=FACE_NY, extrude=0.003)
box('rheart', (0.72, 3.88, 2.05), (0.1, 0.01, 0.1), C['red']).rotation_euler = (0, 0.78, 0)
# kitchen corner: stove
box('stove', (3.6, -2.5, 0.48), (1.2, 0.9, 0.96), C['white'], 0.03)
for sx in (-0.25, 0.25):
    cyl('burner', (3.6 + sx, -2.5, 0.97), 0.16, 0.02, C['ink']); cyl('hot', (3.6 + sx, -2.5, 0.985), 0.12, 0.01, C['red'])
cyl('pot', (3.35, -2.5, 1.1), 0.18, 0.22, C['steel'])
# window with rain
box('winL', (-4.44, 1.5, 1.7), (0.02, 1.6, 1.2), mat('winrain', (0.55, 0.62, 0.75))); box('winLf', (-4.43, 1.5, 1.7), (0.04, 1.75, 1.35), C['white'])
rain = []
for k in range(26):
    d = box('drop', (-4.41, random.uniform(0.8, 2.2), 2.25), (0.01, 0.015, 0.12), mat('dropc', (0.85, 0.92, 1.0)))
    per = random.randint(10, 18); ph = random.randint(0, per)
    d.location.z = 2.25; d.keyframe_insert('location', index=2, frame=ph)
    d.location.z = 1.15; d.keyframe_insert('location', index=2, frame=ph + per)
    for fc in all_fcurves(d):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
        fc.modifiers.new('CYCLES')
# birthday cake on the table edge (rain-on-birthday cut)
cyl('cake', (-2.8, 1.7, 0.98), 0.25, 0.25, mat('cake', (1, 0.8, 0.85)), parent=None)
for k in range(3): cyl('candle', (-2.9 + k*0.1, 1.7, 1.16), 0.012, 0.12, C['white'], verts=8)
box('ctable', (-2.8, 1.7, 0.42), (0.7, 0.7, 0.84), WOOD, 0.02)
# family at dinner
momL = member('momL', (-0.65, 1.85, 0), 0.0, 'mom', sit=True, tears=True)
dadL = member('dadL', (0.65, 1.85, 0), 0.0, 'dad', sit=True)
box('hchair', (1.6, 1.0, 0.45), (0.6, 0.6, 0.9), WOOD, 0.03)
sisL = member('sisL', (1.6, 1.0, 0.55), -math.pi/2, 'sis', sit=True, scale=0.6)
heroL = member('heroL', (-0.6, 0.2, 0), math.pi, 'hero', sit=True, mode='flat')
for (x, y) in ((-0.65, 1.85), (0.65, 1.85), (-0.6, 0.2)):
    box('chair', (x, y + (0.0), 0.45), (0.55, 0.55, 0.08), WOOD, 0.02)

# ================================================================= SET U: upstairs hallway (x=60)
UX = 60.0
box('floorU', (UX, 0, -0.05), (2.6, 10, 0.1), mat('carpU', (0.55, 0.2, 0.25)))
for sx in (-1, 1): box('wallU', (UX + sx*1.3, 0, 1.6), (0.1, 10, 3.2), WALL)
box('ceilU', (UX, 0, 3.25), (2.6, 10, 0.1), C['ceil'])
for sx, y in ((-1, -2.5), (1, -1.0), (-1, 1.5)):
    box('sdoor', (UX + sx*1.24, y, 1.05), (0.06, 0.95, 2.1), WOOD, 0.02)
box('endU', (UX, 5.0, 1.6), (2.6, 0.1, 3.2), WALL)
LD = Vector((UX, 4.93, 1.05))
ldh = empty('ldh', (UX - 0.5, 4.93, 0))
box('ldoor', (0.5, 0, 1.05), (1.0, 0.08, 2.1), mat('ldoorc', (0.35, 0.2, 0.12)), 0.02, ldh)
chains = empty('chains', (0, 0, 0))
for s in (-1, 1):
    ch = box('chain', (UX, 4.86, 1.1), (1.35, 0.04, 0.06), C['grey'], 0.01, chains); ch.rotation_euler = (0, s*0.75, 0)
lock = box('padlock', (UX, 4.83, 1.1), (0.2, 0.08, 0.22), C['gold'], 0.03, chains)
box('keepout', (UX, 4.87, 1.85), (0.7, 0.02, 0.24), C['white'], 0.01)
text('KEEP OUT', (UX, 4.855, 1.85), 0.1, C['red'], rot=FACE_NY)
for k in range(4): box('lightstrip', (UX, -3.6 + k*2.4, 3.18), (0.4, 0.4, 0.04), C['lamp'])

# ================================================================= SET R: the mask room (x=120)
RX = 120.0
DARKW = mat('darkw', (0.62, 0.55, 0.62))
box('floorR', (RX, 0, -0.05), (4.4, 4.4, 0.1), mat('floorR', (0.4, 0.3, 0.25)))
for sx in (-1, 1): box('wallR', (RX + sx*2.2, 0, 1.6), (0.1, 4.4, 3.2), DARKW)
box('wallRB', (RX, 2.2, 1.6), (4.4, 0.1, 3.2), DARKW)
for sx in (-1, 1): box('wallRF', (RX + sx*1.45, -2.2, 1.6), (1.5, 0.1, 3.2), DARKW)
box('wallRFt', (RX, -2.2, 2.65), (1.4, 0.1, 1.1), DARKW)
box('ceilR', (RX, 0, 3.25), (4.4, 4.4, 0.1), DARKW)
MASK = mat('mask', (0.97, 0.95, 0.9))
def mask(loc, rot):
    m = empty('maskroot', loc); m.rotation_euler = rot
    box('mface', (0, 0, 0), (0.3, 0.04, 0.36), MASK, 0.08, m)
    for sx in (-0.07, 0.07): box('meye', (sx, -0.025, 0.05), (0.05, 0.01, 0.06), C['ink'], 0, m)
    for (x, z, ang) in ((-0.07, -0.06, 0.7), (-0.035, -0.09, 0.3), (0.0, -0.1, 0), (0.035, -0.09, -0.3), (0.07, -0.06, -0.7)):
        box('mmouth', (x, -0.025, z), (0.045, 0.01, 0.025), C['red'], 0, m).rotation_euler = (0, ang, 0)
for iz in range(6):
    for k in range(12):
        z = 0.5 + iz*0.45
        mask((RX - 1.9 + k*0.345, 2.13, z), (0, random.uniform(-0.1, 0.1), math.pi))
        mask((RX - 2.13, -1.9 + k*0.345, z), (0, random.uniform(-0.1, 0.1), -math.pi/2))
        mask((RX + 2.13, -1.9 + k*0.345, z), (0, random.uniform(-0.1, 0.1), math.pi/2))
cyl('bulb', (RX, 0, 2.9), 0.08, 0.15, C['flower']); cyl('cord', (RX, 0, 3.1), 0.01, 0.3, C['ink'], verts=6)
realMom = member('realMom', (RX - 0.55, 0.3, -0.45), 0.25, 'mom', sit=True, mode='frown', tears=True)
realDad = member('realDad', (RX + 0.55, 0.4, -0.45), -0.25, 'dad', sit=True, mode='frown', tears=True)
realSis = member('realSis', (RX, 0.9, -0.3), 0.0, 'sis', sit=True, mode='frown', tears=True, scale=0.6)
# the smiling copies (appear in the doorway)
cpMom = member('cpMom', (RX - 0.3, -2.75, 0), math.pi, 'mom', wide=True)
cpDad = member('cpDad', (RX + 0.35, -2.85, 0), math.pi, 'dad', wide=True)
box('hallR', (RX, -4.5, -0.05), (2.6, 4.4, 0.1), mat('carpU', (0.55, 0.2, 0.25)))
heroR = member('heroR', (RX, -1.2, 0), math.pi, 'hero', mode='flat')

# ================================================================= SET B: bathroom + mirror world (x=180)
BX = 180.0; MY = 2.0
TILE = mat('tile', (0.85, 0.93, 0.97)); TILE2 = mat('tile2', (0.7, 0.85, 0.92))
def bathroom(y0, y1, mirror_side):
    box('bfloor', (BX, (y0 + y1)/2, -0.05), (3.2, abs(y1 - y0), 0.1), mat('bfl', (0.92, 0.9, 0.85)))
    for sx in (-1, 1): box('bwall', (BX + sx*1.6, (y0 + y1)/2, 1.6), (0.1, abs(y1 - y0), 3.2), TILE)
    box('bceil', (BX, (y0 + y1)/2, 3.25), (3.2, abs(y1 - y0), 0.1), C['ceil'])
    for k in range(6): box('btile', (BX - 1.54, y0 + (y1 - y0)*(k + 0.5)/6, 0.6), (0.01, 0.3, 1.2), TILE2)
bathroom(-2.0, MY, 1)
bathroom(MY, MY + 4.0, -1)                 # the reflected room
box('bwallFar', (BX, MY + 4.0, 1.6), (3.2, 0.1, 3.2), TILE)
box('bdoor', (BX + 0.6, -1.96, 1.05), (0.9, 0.06, 2.1), WOOD, 0.02)
box('bdoorR', (BX + 0.6, MY + 3.96, 1.05), (0.9, 0.06, 2.1), WOOD, 0.02)
# mirror wall with an opening
for sx in (-1, 1): box('mwall', (BX + sx*1.15, MY, 1.6), (0.9, 0.12, 3.2), TILE)
box('mwallB', (BX, MY, 0.55), (1.4, 0.12, 1.1), TILE); box('mwallT', (BX, MY, 2.75), (1.4, 0.12, 0.9), TILE)
for sx in (-1, 1):
    box('mfs', (BX + sx*0.72, MY, 1.7), (0.06, 0.16, 1.3), C['gold'])
for sz in (1.07, 2.33): box('mft', (BX, MY, sz), (1.5, 0.16, 0.06), C['gold'])
# sinks on both sides
for yy, s in ((MY - 0.35, 1), (MY + 0.35, -1)):
    box('sink', (BX, yy, 0.85), (0.8, 0.5, 0.18), C['white'], 0.05); box('sinkp', (BX, yy, 0.42), (0.25, 0.25, 0.76), C['white'])
    cyl('tap', (BX, MY - 0.07*s, 1.0), 0.03, 0.15, C['steel'], verts=8)
# mom & reflection
momB = member('momB', (BX, MY - 0.9, 0), math.pi, 'mom')
momRef = member('momRef', (BX, MY + 0.9, 0), 0.0, 'mom', mode='frown', tears=True)
heroB = member('heroB', (BX, MY - 0.85, 0), math.pi, 'hero', mode='flat')
heroRef = member('heroRef', (BX, MY + 0.85, 0), 0.0, 'hero', mode='smile', wide=True)
for h_ in (momB, momRef): vis_tree(h_.root, sh('mirrors')[0], sh('momirror')[1])
for h_ in (heroB, heroRef): vis_tree(h_.root, sh('run')[0], NF + 10)

w = bpy.data.worlds.new('w'); S.world = w; w.color = (0.55, 0.62, 0.78)

# ================================================================= SHOTS
def lin(o):
    for fc in all_fcurves(o):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
def talk(h, line, every=5, amp=0.05):
    for i, f in enumerate(range(vf(line), vf(line, 1.0), every)):
        K(h.head, 'rotation_euler', f, (amp*(1 if i % 2 else 0), 0, 0.03*math.sin(i)))

# 1 HOOK — dinner: everyone smiling, Mom crying while she smiles
a, b = sh('hook'); c = cam('c_hook', 26)
campath(c, a, b, (2.6, -2.6, 2.4), (0, 1.0, 1.0), (1.8, -1.6, 2.1), (-0.3, 1.0, 1.1), n=4)
CAM_SWITCH.append(('c_hook', a))
# 2 FAMILY — Mom, Dad, sister (asleep, smiling)
a, b = sh('family'); f1 = vf('2', 0.28); f2 = vf('2', 0.52)
c = cam('c_mom', 40); campath(c, a, f1, (-0.65, 0.45, 1.3), (-0.65, 1.85, 1.25), (-0.65, 0.6, 1.3), (-0.65, 1.85, 1.25), n=2)
c = cam('c_dad', 40); campath(c, f1, f2, (0.65, 0.45, 1.3), (0.65, 1.85, 1.25), (0.65, 0.6, 1.3), (0.65, 1.85, 1.25), n=2)
c = cam('c_sis', 40); campath(c, f2, b, (0.35, 0.9, 1.35), (1.6, 1.0, 1.15), (0.5, 0.92, 1.33), (1.6, 1.0, 1.15), n=2)
for e in sisL.eyes: K(e, 'scale', f2 - 1, (0.75, 0.3, 1.25)); K(e, 'scale', f2, (0.9, 0.3, 0.12)); K(e, 'scale', b, (0.9, 0.3, 0.12)); K(e, 'scale', b + 1, (0.75, 0.3, 1.25))
CAM_SWITCH += [('c_mom', a), ('c_dad', f1), ('c_sis', f2)]
# 3 HERO — the only one who can't
a, b = sh('hero'); c = cam('c_hero', 40)
campath(c, a, b, (-0.6, 1.55, 1.3), (-0.6, 0.2, 1.25), (-0.6, 1.4, 1.3), (-0.6, 0.2, 1.25), n=2)
CAM_SWITCH.append(('c_hero', a))
# 4 RULE — wide, the embroidery on the wall
a, b = sh('rule'); c = cam('c_rule', 24)
campath(c, a, b, (0.3, -3.4, 1.9), (0, 3.9, 1.8), (0.2, -2.6, 1.9), (0, 3.9, 1.9), n=2)
CAM_SWITCH.append(('c_rule', a))
# 5 SIGN
a, b = sh('sign'); c = cam('c_sign', 40)
campath(c, a, b, (0, 2.4, 2.25), (0, 3.9, 2.25), (0, 2.75, 2.25), (0, 3.9, 2.25), n=2)
CAM_SWITCH.append(('c_sign', a))
# 6 DOOR — the locked door upstairs
a, b = sh('door'); c = cam('c_door', 26)
campath(c, a, b, (UX + 0.3, -3.8, 1.6), LD + Vector((0, 0, 0.2)), (UX + 0.15, 1.6, 1.5), LD + Vector((0, 0, 0.1)), n=3)
CAM_SWITCH.append(('c_door', a))
# 7 BURN — Dad at the stove; Mom and the rain on the birthday
a, b = sh('burn'); f7 = vf('7', 0.5)
dadK = member('dadK', (3.0, -2.0, 0), -0.8, 'dad'); vis_tree(dadK.root, a, f7)
K(dadK.armL, 'rotation_euler', a, (-1.4, 0, 0.4))
box('burnt', (0, -0.02, -0.52), (0.28, 0.3, 0.28), C['red'], 0.05, dadK.armL)
c = cam('c_burn', 32); campath(c, a, f7, (1.6, -3.4, 1.8), (3.0, -2.0, 1.4), (1.8, -3.2, 1.75), (3.0, -2.0, 1.45), n=2)
momW = member('momW', (-3.4, 0.8, 0), 0.6, 'mom'); vis_tree(momW.root, f7, b)
c2 = cam('c_bday', 28); campath(c2, f7, b, (-1.5, -1.9, 1.8), (-3.6, 1.1, 1.4), (-1.7, -1.5, 1.78), (-3.6, 1.1, 1.4), n=2)
CAM_SWITCH += [('c_burn', a), ('c_bday', f7)]
# 8 MIRRORS — Mom walks to the bathroom mirror
a, b = sh('mirrors'); c = cam('c_mirrors', 26)
campath(c, a, b, (BX + 1.1, -1.6, 1.9), (BX, MY, 1.6), (BX + 0.9, -1.2, 1.85), (BX, MY, 1.6), n=2)
CAM_SWITCH.append(('c_mirrors', a))
# 9 MOM IN THE MIRROR — she smiles; her reflection weeps
a, b = sh('momirror'); c = cam('c_momirror', 32)
campath(c, a, b, (BX + 0.95, MY - 2.0, 1.85), (BX, MY + 0.9, 1.75), (BX + 0.8, MY - 1.6, 1.82), (BX, MY + 0.9, 1.75), n=3)
CAM_SWITCH.append(('c_momirror', a))
# 10 NIGHT — 3 a.m., the hallway, crying behind the door
a, b = sh('night'); c = cam('c_night', 26)
heroN = member('heroN', (UX - 0.5, -2.3, 0), math.pi, 'hero', mode='flat'); vis_tree(heroN.root, a, b)
K(heroN.root, 'rotation_euler', a, (0, 0, math.pi*0.85))
campath(c, a, b, (UX + 0.5, -4.4, 1.9), LD, (UX + 0.4, -3.6, 1.85), LD, n=3)
CAM_SWITCH.append(('c_night', a))
# 11 KEYS — the padlock, the chains fall
a, b = sh('keys'); c = cam('c_keys', 45)
keys = empty('keys', (UX + 0.3, 4.6, 1.05))
cyl('kring', (0, 0, 0), 0.05, 0.01, C['gold'], rot=(math.pi/2, 0, 0), parent=keys)
box('key1', (0, 0, -0.09), (0.02, 0.01, 0.12), C['gold'], 0, keys)
K(keys, 'location', a, Vector((UX + 0.35, 4.55, 1.0))); K(keys, 'location', a + 25, Vector((UX + 0.02, 4.79, 1.08)))
fk = vf('11', 1.0)
K(chains, 'location', fk, Vector((0, 0, 0))); K(chains, 'location', fk + 8, Vector((0, -0.2, -0.9)))
K(chains, 'rotation_euler', fk, (0, 0, 0)); K(chains, 'rotation_euler', fk + 8, (0.4, 0, 0.2))
vis_tree(keys, a, b)
campath(c, a, b, (UX + 0.55, 3.9, 1.3), (UX, 4.85, 1.1), (UX + 0.5, 4.05, 1.28), (UX, 4.85, 1.1), n=2)
CAM_SWITCH.append(('c_keys', a))
K(ldh, 'rotation_euler', 0, (0, 0, 0))
# 12 MASKS — the door opens: smiles everywhere
a, b = sh('masks'); c = cam('c_masks', 22)
for i in range(8):
    u = i/7; f = round(lerp(a, b, u))
    ang = lerp(-0.9, 0.9, ease(u))
    camkey(c, f, (RX + 0.0, -2.9 + 1.0*ease(u), 1.75), (RX + 3*math.sin(ang), -2.9 + 1.0*ease(u) + 3*math.cos(ang), 1.9))
CAM_SWITCH.append(('c_masks', a))
vis_tree(heroR.root, sh('real')[0], sh('copymom')[1])
# 13 REAL — the real family, crying
a, b = sh('real'); c = cam('c_real', 28)
campath(c, a, b, (RX + 1.0, -1.7, 2.6), (RX, 0.5, 0.7), (RX + 0.85, -1.3, 2.45), (RX, 0.5, 0.7), n=3)
K(realMom.head, 'rotation_euler', a, (0.35, 0, 0)); K(realMom.head, 'rotation_euler', vf('13', 0.85), (0.35, 0, 0)); K(realMom.head, 'rotation_euler', vf('13', 0.95), (-0.15, 0, 0))
CAM_SWITCH.append(('c_real', a))
# 14 REAL MOM speaks
a, b = sh('realmom'); c = cam('c_realmom', 38)
talk(realMom, '14', every=6, amp=0.04)
campath(c, a, b, (RX - 0.35, -0.65, 1.2), (RX - 0.55, 0.3, 0.95), (RX - 0.38, -0.5, 1.18), (RX - 0.55, 0.3, 0.97), n=2)
CAM_SWITCH.append(('c_realmom', a))
# 15 THEM?
a, b = sh('them'); c = cam('c_them', 40)
K(heroR.head, 'rotation_euler', a, (0.2, 0, 0)); K(heroR.head, 'rotation_euler', a + 12, (0.2, 0.25, 0))
campath(c, a, b, (RX, 0.2, 1.75), (RX, -1.2, 1.72), (RX, 0.05, 1.74), (RX, -1.2, 1.72), n=2)
CAM_SWITCH.append(('c_them', a))
# 16 DOORWAY — he turns: the smiling family in the doorway
a, b = sh('doorway'); c = cam('c_doorway', 26)
for h_ in (cpMom, cpDad): vis_tree(h_.root, a, sh('copymom')[1])
K(heroR.root, 'rotation_euler', a, (0, 0, math.pi)); K(heroR.root, 'rotation_euler', a + 14, (0, 0, 0))
campath(c, a, b, (RX + 1.0, 0.5, 1.65), (RX - 0.1, -2.8, 1.6), (RX + 0.9, 0.1, 1.63), (RX - 0.1, -2.8, 1.6), n=3)
CAM_SWITCH.append(('c_doorway', a))
# 17 COPY MOM — "don't forget to smile"
a, b = sh('copymom'); c = cam('c_copymom', 40)
K(cpMom.head, 'rotation_euler', a, (0, 0, 0)); K(cpMom.head, 'rotation_euler', b, (0, 0.3, 0))
campath(c, a, b, (RX - 0.3, -1.5, 1.78), (RX - 0.3, -2.75, 1.78), (RX - 0.3, -1.75, 1.78), (RX - 0.3, -2.75, 1.78), n=2)
CAM_SWITCH.append(('c_copymom', a))
# 18 RUN — into the bathroom, door locked, to the mirror
a, b = sh('run'); c = cam('c_run', 24)
heroB.walk(a, a + 40, (BX + 0.6, -1.6, 0), (BX, MY - 0.85, 0), step=5, swing=0.8)
K(heroB.root, 'rotation_euler', a, (0, 0, math.pi*0.85)); K(heroB.root, 'rotation_euler', a + 40, (0, 0, math.pi))
campath(c, a, b, (BX - 1.0, MY - 0.5, 2.2), (BX + 0.4, -1.3, 1.2), (BX - 0.95, MY - 0.45, 2.15), (BX, MY - 0.9, 1.3), n=3)
CAM_SWITCH.append(('c_run', a))
# 19 REFLECT — over his shoulder: his reflection is smiling
a, b = sh('reflect'); c = cam('c_reflect', 34)
campath(c, a, b, (BX + 0.95, MY - 2.0, 1.85), (BX, MY + 0.85, 1.75), (BX + 0.8, MY - 1.65, 1.83), (BX, MY + 0.85, 1.75), n=2)
CAM_SWITCH.append(('c_reflect', a))
# 20 I WASN'T — from inside the mirror, his real face
a, b = sh('wasnt'); c = cam('c_wasnt', 40)
campath(c, a, b, (BX, MY + 0.35, 1.72), (BX, MY - 0.85, 1.72), (BX, MY + 0.25, 1.72), (BX, MY - 0.85, 1.72), n=2)
CAM_SWITCH.append(('c_wasnt', a))
# 21 WINK — the reflection winks
a, b = sh('wink'); c = cam('c_wink', 45)
campath(c, a, b, (BX, MY - 0.55, 1.73), (BX, MY + 0.85, 1.73), (BX, MY - 0.3, 1.73), (BX, MY + 0.85, 1.73), n=2)
wink(heroRef, vf('21', 1.0) + 4)
CAM_SWITCH.append(('c_wink', a))


# ================================================================= LIFE PASS: blinks, breathing, idle heads, handheld cameras, punch-ins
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
for cname, f in (('c_sign', vf('5', 0.65)), ('c_momirror', sh('momirror')[0] + 12), ('c_masks', sh('masks')[0] + 25),
                 ('c_doorway', sh('doorway')[0] + 16), ('c_copymom', vf('17', 0.8)), ('c_reflect', sh('reflect')[0] + 10),
                 ('c_wink', vf('21', 1.0) + 2)):
    punch(cname, f)
for name, f in CAM_SWITCH:
    m = S.timeline_markers.new(name, frame=f); m.camera = CAMS[name]
S.camera = CAMS['c_hook']
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.render.resolution_percentage = int(RES*100)
S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 92
S.render.filepath = OUT
S.view_settings.view_transform = 'Standard'; S.view_settings.exposure = 0.75
S.render.engine = 'BLENDER_WORKBENCH'
shd = S.display.shading
shd.light = 'STUDIO'; shd.color_type = 'MATERIAL'; shd.studio_light = 'paint.sl'
shd.show_shadows = True; shd.shadow_intensity = 0.2
shd.show_cavity = True; shd.cavity_type = 'WORLD'; shd.show_specular_highlight = True
S.display.render_aa = 'FXAA'
if STILLS:
    for f in STILLS:
        S.frame_set(f); S.render.filepath = OUT + '%04d' % f; bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
