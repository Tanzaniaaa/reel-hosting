import sys, json, math, random
P3 = open('/home/claude/ep3/part3.py').read()
exec(P3[:P3.index('# ---------------------------------------------------------------- SHOTS')])
P2 = open('/home/claude/ep2/part2.py').read()
exec(P2[P2.index('def snapshot():'):P2.index('BLACK = mat(')])   # localize / darken helpers
random.seed(44)
TL = json.load(open('/home/claude/ep4/timeline.json'))
SH = {s['name']: (s['a'], s['b']) for s in TL['shots']}
VO = {v['line']: v for v in TL['vo']}
S.frame_start, S.frame_end = FS, (FE if FE is not None else TL['frames']-1)
def sh(n): return SH[n]
def vf(line, frac=0.0): v = VO[line]; return round((v['start'] + frac*v['dur'])*30)
CAM_SWITCH = []

# Set B leftovers from part 3: the near double is gone, the doubles all face the front
vis_tree(near.root, 99998, 99999)
for d in doubles:
    d.root.rotation_euler = (0, 0, math.pi); d.head.rotation_euler = (-0.3, 0, 0)

# ================================================================= SET I: carriages toward the front (x=0), +Y = front
NUMS = [247, 200, 150, 100, 50, 2, 1]
CM = []
carriage(0, 248, x=0.0, npcs=0)
for i, n in enumerate(NUMS):
    b4 = snapshot()
    carriage(12*(i+1), n, x=0.0, npcs=0)
    CM.append(localize(snapshot() - b4, f'k{i}'))
# grandma's scarf left on a seat in 247
for k in range(26):
    u = k/25
    box('scarf', (-1.05 + 0.1*math.sin(u*7), 4.2 + u*1.6, 0.56 + 0.02*math.sin(u*13)), (0.3, 0.12, 0.05), C['red'] if (k//2) % 2 else C['white'], 0.01)
for k in range(12):
    box('scarf2', (-0.6 + k*0.03, 5.8 + k*0.05, 0.03 + max(0, 0.5 - k*0.05)), (0.3, 0.12, 0.05), C['red'] if (k//2) % 2 else C['white'], 0.01)
cyl('n1', (-0.95, 4.0, 0.6), 0.012, 0.5, C['gold'], rot=(math.pi/2, 0, 0.3), verts=8)
# engine cab (y 84..92)
CAB = mat('cab', (0.28, 0.3, 0.34)); CABF = mat('cabf', (0.18, 0.18, 0.2))
box('cabfloor', (0, 88, -0.05), (W, 8, 0.1), CABF)
box('cabceil', (0, 88, H+0.05), (W, 8, 0.1), CAB)
for sx in (-1, 1): box('cabwall', (sx*W/2, 88, H/2), (0.1, 8, H), CAB)
for sx in (-1, 1): box('cabrear', (sx*1.05, 84.0, H/2), (1.1, 0.2, H), C['steel'])
box('cabreartop', (0, 84.0, H-0.25), (1.0, 0.2, 0.5), C['steel'])
box('engsign', (0, 83.88, H-0.25), (1.0, 0.03, 0.34), C['sign'], 0.02)
text('ENGINE', (0, 83.86, H-0.25), 0.2, C['ink'], rot=FACE_NY)
cabdoor = empty('cabdoor', (-0.5, 84.0, 0))
box('cdoor', (0.5, 0, 1.05), (1.0, 0.08, 2.1), C['steel'], 0.02, cabdoor)
cabdoor.rotation_euler = (0, 0, math.radians(75))
# front wall with a window
FY = 91.6
box('fw_bot', (0, FY, 0.55), (W, 0.12, 1.1), CAB); box('fw_top', (0, FY, 2.5), (W, 0.12, 0.4), CAB)
for sx in (-1, 1): box('fw_side', (sx*1.42, FY, 1.7), (0.36, 0.12, 1.2), CAB)
box('desk', (0, 90.95, 0.95), (2.7, 0.7, 0.18), mat('desk', (0.12, 0.12, 0.14)), 0.03)
for k, cc in enumerate([C['red'], mat('grn', (0.2, 0.95, 0.35)), C['hazard'], mat('blu', (0.2, 0.6, 1.0)), C['red'], mat('grn', (0.2, 0.95, 0.35))]):
    box('btn', (-1.0 + k*0.4, 90.75, 1.06), (0.1, 0.1, 0.04), cc, 0.01)
for k in range(3):
    cyl('gauge', (-0.7 + k*0.7, 91.2, 1.35), 0.13, 0.04, C['white'], rot=(math.pi/2, 0, 0))
    box('needle', (-0.7 + k*0.7, 91.17, 1.38), (0.012, 0.01, 0.1), C['red']).rotation_euler = (0, 0.6 - k*0.5, 0)
lever = empty('lever', (0.95, 90.7, 1.05))
cyl('lev', (0, 0, 0.22), 0.025, 0.45, C['steel'], parent=lever, verts=10); sphere('levk', (0, 0, 0.46), 0.06, C['red'], parent=lever)
lever.rotation_euler = (0.6, 0, 0)
# swivel chair with the old driver
swivel = empty('swivel', (0, 89.3, 0))
box('seat', (0, 0, 0.45), (0.75, 0.65, 0.12), mat('chair', (0.35, 0.12, 0.1)), 0.03, swivel)
box('chairback', (0, -0.38, 1.07), (0.78, 0.12, 1.15), mat('chair', (0.35, 0.12, 0.1)), 0.04, swivel)
cyl('chairpole', (0, 0, 0.2), 0.05, 0.4, C['steel'], parent=swivel, verts=10)
OLD_M = {'hood': mat('o_hood', (0.75, 0.42, 0.2)), 'beanie': mat('o_beanie', (0.3, 0.52, 0.38)),
         'skin': mat('o_skin', (0.92, 0.7, 0.52)), 'pants': mat('o_pants', (0.2, 0.22, 0.3))}
GREY = mat('o_grey', (0.86, 0.86, 0.88))
def make_old(name, loc, face, sit, parent=None):
    o = Hero(name, loc, face=face, sit=sit)
    for ob in o.root.children_recursive:
        if ob.type == 'MESH' and ob.material_slots and ob.material_slots[0].material and ob.material_slots[0].material.name in OLD_M:
            sl = ob.material_slots[0]; nm = sl.material.name; sl.link = 'OBJECT'; sl.material = OLD_M[nm]
    box('beard', (0, -0.262, 0.1), (0.48, 0.05, 0.24), GREY, 0.03, o.head)
    box('stache', (0, -0.275, 0.2), (0.26, 0.03, 0.06), GREY, 0.012, o.head)
    for sx in (-1, 1):
        box('brow', (sx*0.1, -0.258, 0.44), (0.13, 0.025, 0.04), GREY, 0.008, o.head).rotation_euler = (0, sx*0.15, 0)
        box('wrinkle', (sx*0.19, -0.252, 0.33), (0.05, 0.01, 0.01), mat('wr', (0.6, 0.42, 0.3)), 0, o.head)
    o.mouth.scale = (0.001, 0.001, 0.001)
    if parent: o.root.parent = parent
    return o
old = make_old('old', (0, 0.05, 0), math.pi, True, swivel)
# outside the cab window (the train rolls backwards: the world slides +Y)
moverI = empty('moverI', (0, 0, 0))
box('groundI', (0, 250, -1.05), (300, 520, 0.1), C['grass'])
for sx in (-1, 1): box('railI', (sx*0.72, 300, -0.88), (0.08, 420, 0.12), C['rail'])
box('ballastI', (0, 300, -0.99), (2.6, 420, 0.06), C['dirt'])
for k in range(460): box('slI', (0, -68 + k*0.8, -0.95), (2.0, 0.22, 0.08), C['sleeper'], 0, moverI)
for k in range(60):
    side = random.choice((-1, 1)); dx = side*random.uniform(4, 26); ty = random.uniform(-60, 300); th = random.uniform(1.6, 3.0)
    cyl('trunkI', (dx, ty, -1.0 + th/2), 0.18, th, C['trunk'], parent=moverI, verts=8)
    box('leavesI', (dx, ty, -1.0 + th + 0.7), (1.6, 1.6, 1.5), random.choice((C['leaf'], C['leaf2'])), 0.25, moverI)
for f in range(0, TL['frames'] + 1, 30):
    K(moverI, 'location', f, Vector((0, (f/30.0)*6.0 % 150, 0)))
lin(moverI)

# corridor lighting: 247..100 on dim emergency light, the last three dark until they switch back on
for i in range(4): darken(CM[i], 0, k=0.45, dur=1)
l7 = [vf('7', 0.18), vf('7', 0.5), vf('7', 0.8)]
for j, i in enumerate((4, 5, 6)):
    darken(CM[i], 0, k=0.07, dur=1, back=l7[j])

# ================================================================= SHOTS (Set B: outside)
mover_keys = [(0, 0.0), (sh('front')[1], 22.0)]
for f, y in mover_keys: K(mover, 'location', f, Vector((0, y, 0)))
lin(mover)

a, b = sh('hook'); c = cam('c_hook', 22)
camshake(c, a, b, (EX+0.75, ye-0.4, 2.0), (EX-0.3, Y2, 0.9), amp=0.05, decay=999, every=2)
for arm in hero.arms: K(arm, 'rotation_euler', a, (-1.5, 0, 0))
K(hero.root, 'rotation_euler', a, (0, 0, 0))
CAM_SWITCH.append(('c_hook', a))

a, b = sh('minute'); c = cam('c_minute', 38)
camshake(c, a, b, (EX-0.15, HY-1.35, 1.75), (EX-0.15, HY, 1.75), amp=0.025, decay=999, every=2)
hero.shock(a, 3)
for i, f in enumerate(range(a, b, 3)):
    K(hero.head, 'rotation_euler', f, (0.02*(1 if i % 2 else -1), 0.03*(1 if i % 2 else -1), 0))   # trembling
for arm in hero.arms: K(arm, 'rotation_euler', a+2, (-0.3, 0, 0))
CAM_SWITCH.append(('c_minute', a))

a, b = sh('front'); c = cam('c_front', 26)
fd = vf('3', 0.55)
K(hero.root, 'rotation_euler', a, (0, 0, 0)); K(hero.root, 'rotation_euler', a+12, (0, 0, math.pi))
K(hero.head, 'rotation_euler', a, (0, 0, 0))
K(hinge, 'rotation_euler', 0, (0, 0, 0)); K(hinge, 'rotation_euler', fd, (0, 0, 0)); K(hinge, 'rotation_euler', fd+18, (0, 0, math.radians(-100)))
camshake(c, a, b, (EX+1.1, ye-2.6, 1.6), (EX-0.1, ye+0.5, 1.4), amp=0.02, decay=999, every=2)
CAM_SWITCH.append(('c_front', a))

# ================================================================= SHOTS (Set I: inside, running to the front)
a, b = sh('run1'); c = cam('c_run1', 24)
h = Hero('h_run1', (0, 1.0, 0), face=math.pi); vis_tree(h.root, a, b)
h.walk(a, b, (0, 1.0, 0), (0.05, 10.5, 0), step=5, swing=0.95); h.shock(a, 2)
for i in range(7):
    u = i/6; f = round(lerp(a, b, u)); yy = lerp(1.0, 10.5, u)
    camkey(c, f, (0.25, yy + 3.4, 1.75), (0, yy - 4, 1.45))
CAM_SWITCH.append(('c_run1', a))

a, b = sh('empty'); c = cam('c_empty', 30)
h = Hero('h_empty', (0.3, 3.0, 0), face=-2.52); vis_tree(h.root, a, b)
K(h.head, 'rotation_euler', a, (0.35, 0, 0))
campath(c, a, b, (0.5, 9.8, 1.3), (-0.9, 5.0, 0.6), (0.2, 7.6, 1.0), (-0.95, 4.9, 0.55), n=5)
CAM_SWITCH.append(('c_empty', a))

a, b = sh('run2'); c = cam('c_run2', 22)
h = Hero('h_run2', (0, 11, 0), face=math.pi); vis_tree(h.root, a, b)
h.walk(a, b, (0, 11.0, 0), (0.0, 47.0, 0), step=4, swing=1.0); h.shock(a, 2)
for i in range(9):
    u = i/8; f = round(lerp(a, b, u)); yy = lerp(11.0, 47.0, u)
    camkey(c, f, (0.3, yy + 3.6, 1.8), (0, yy - 5, 1.4))
CAM_SWITCH.append(('c_run2', a))

a, b = sh('lights'); c = cam('c_lights', 22)
h = Hero('h_lights', (0, 49, 0), face=math.pi); vis_tree(h.root, a, b)
h.walk(a, b-20, (0, 49.0, 0), (0, 55.0, 0), step=9, swing=0.4)
campath(c, a, b, (0.45, 45.5, 1.9), (0, 84, 1.4), (0.4, 49.0, 1.85), (0, 84, 1.4), n=4)
CAM_SWITCH.append(('c_lights', a))

a, b = sh('want'); c = cam('c_want', 34)
h = Hero('h_want', (0, 62.0, 0), face=math.pi); vis_tree(h.root, a, b)
h.shock(a, 2)
K(h.head, 'rotation_euler', a, (0, 0, -0.5)); K(h.head, 'rotation_euler', a+30, (0, 0, 0.5)); K(h.head, 'rotation_euler', b, (0, 0, 0))
campath(c, a, b, (0.1, 64.6, 1.72), (0, 62, 1.72), (0.1, 64.2, 1.72), (0, 62, 1.72), n=3)
CAM_SWITCH.append(('c_want', a))

a, b = sh('carriage1'); c = cam('c_c1', 24)
h = Hero('h_c1', (0, 79.5, 0), face=math.pi); vis_tree(h.root, a, b)
h.walk(a, b-10, (0, 79.0, 0), (0, 82.2, 0), step=10, swing=0.3)
campath(c, a, b, (0.5, 76.5, 1.9), (0, 87, 1.4), (0.4, 78.8, 1.85), (0, 87, 1.4), n=4)
CAM_SWITCH.append(('c_c1', a))

a, b = sh('seat'); c = cam('c_seat', 28)
campath(c, a, b, (0.3, 84.6, 1.7), (0, 89.6, 1.3), (0.2, 86.1, 1.65), (0, 89.6, 1.35), n=4)
CAM_SWITCH.append(('c_seat', a))

a, b = sh('beanie'); c = cam('c_beanie', 50)
campath(c, a, b, (0.15, 87.4, 1.75), (0, 89.3, 1.72), (0.1, 87.9, 1.75), (0, 89.3, 1.74), n=3)
CAM_SWITCH.append(('c_beanie', a))

a, b = sh('reveal'); c = cam('c_reveal', 32)
fs = a + 8
K(swivel, 'rotation_euler', 0, (0, 0, 0)); K(swivel, 'rotation_euler', fs, (0, 0, 0)); K(swivel, 'rotation_euler', fs+18, (0, 0, math.pi))
K(old.head, 'rotation_euler', fs+18, (0, 0, 0)); K(old.head, 'rotation_euler', fs+30, (0.12, 0, 0.1))
campath(c, a, b, (0.05, 87.1, 1.5), (0, 89.3, 1.42), (0.05, 87.6, 1.5), (0, 89.3, 1.45), n=3)
for i, f in enumerate(range(vf('12'), vf('12', 1.0), 5)):
    K(old.head, 'rotation_euler', f, (0.12 + (0.04 if i % 2 else 0), 0, 0.1))
CAM_SWITCH.append(('c_reveal', a))

a, b = sh('me'); c = cam('c_me', 38)
h = Hero('h_me', (0, 85.6, 0), face=math.pi); vis_tree(h.root, a, b)
h.shock(a, 3)
for i, f in enumerate(range(a, b, 3)):
    K(h.head, 'rotation_euler', f, (0.02*(1 if i % 2 else -1), 0.03*(1 if i % 2 else -1), 0))
campath(c, a, b, (0.0, 87.0, 1.72), (0, 85.6, 1.72), (0.0, 86.85, 1.73), (0, 85.6, 1.73), n=3)
CAM_SWITCH.append(('c_me', a))

a, b = sh('turn'); c = cam('c_turn', 28)
oldst = make_old('old_st', (0.85, 89.5, 0), math.pi*0.15, False)
vis_tree(oldst.root, a, b); vis_tree(old.root, 0, a)
h = Hero('h_turn', (-0.1, 85.4, 0), face=math.pi); vis_tree(h.root, a, b)
K(oldst.armR, 'rotation_euler', a, (0, 0, 0)); K(oldst.armR, 'rotation_euler', vf('14', 0.4), (-1.2, 0, -0.6))
campath(c, a, b, (0.45, 83.9, 2.0), (0.2, 89.6, 1.2), (0.35, 84.6, 1.95), (0.1, 89.6, 1.15), n=4)
CAM_SWITCH.append(('c_turn', a))

for name, f in CAM_SWITCH:
    m = S.timeline_markers.new(name, frame=f); m.camera = CAMS[name]
S.camera = CAMS['c_hook']
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.render.resolution_percentage = int(RES*100)
S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 92
S.render.filepath = OUT
S.view_settings.view_transform = 'Standard'; S.view_settings.exposure = 0.45
S.render.engine = 'BLENDER_WORKBENCH'
shd = S.display.shading
shd.light = 'STUDIO'; shd.color_type = 'MATERIAL'; shd.studio_light = 'paint.sl'
shd.show_shadows = True; shd.shadow_intensity = 0.45
shd.show_cavity = True; shd.cavity_type = 'WORLD'; shd.show_specular_highlight = True
S.display.render_aa = 'FXAA'
if STILLS:
    for f in STILLS:
        S.frame_set(f); S.render.filepath = OUT + '%04d' % f; bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
