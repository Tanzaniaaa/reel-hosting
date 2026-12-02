import sys, json, math, random
P4 = open('/home/claude/ep4/part4.py').read().replace("/home/claude/ep4/timeline.json", "/home/claude/ep5f/timeline.json")
exec(P4[:P4.index('# ================================================================= SHOTS (Set B: outside)')])
random.seed(505)
def vf(line, frac=0.0): v = VO[line]; return round((v['start'] + frac*v['dur'])*30)
CAM_SWITCH = []
S.world.color = (0.55, 0.78, 1.0)          # Part 1 sky

# ---------------------------------------------------------------- cab: no tracks ahead, a little door 501
for o in list(bpy.data.objects):
    if o.name.startswith(('railI', 'ballastI', 'slI')): bpy.data.objects.remove(o, do_unlink=True)
if moverI.animation_data: moverI.animation_data_clear()
for f in range(0, TL['frames'] + 1, 15):
    K(moverI, 'location', f, Vector((0, -((f/30.0)*6.0 % 150), 0)))
lin(moverI)
vis_tree(old.root, 99998, 99999)
oldm = make_old('oldm', (0.95, 88.9, 0), -0.5, False)
hs = Hero('h_seat', (0, 0.05, 0), face=math.pi, sit=True); hs.root.parent = swivel
WOOD = mat('wood', (0.62, 0.4, 0.22))
dh = empty('d501h', (-1.53, 86.15, 0))
box('d501', (0, 0.42, 0.78), (0.05, 0.84, 1.56), WOOD, 0.02, dh)
sphere('d501k', (0.04, 0.72, 0.78), 0.035, C['gold'], parent=dh)
for yy in (86.1, 87.0): box('d501f', (-1.52, yy, 0.82), (0.07, 0.08, 1.64), C['trim'])
box('d501t', (-1.52, 86.55, 1.64), (0.07, 0.98, 0.08), C['trim'])
box('d501s', (-1.5, 86.55, 1.86), (0.02, 0.5, 0.26), C['sign'], 0.01)
text('501', (-1.488, 86.55, 1.86), 0.17, C['ink'], rot=(math.pi/2, 0, math.pi/2))

# ---------------------------------------------------------------- Grandma's room (x=500)
GX = 500.0
PAPER = mat('paper', (0.98, 0.85, 0.78)); PAPER2 = mat('paper2', (0.95, 0.72, 0.65))
box('gfloor', (GX, 0.5, -0.05), (5, 5, 0.1), WOOD)
for k in range(9): box('plank', (GX - 2.0 + k*0.5, 0.5, 0.002), (0.02, 5, 0.004), mat('plk', (0.5, 0.32, 0.18)))
box('gwallB', (GX, 3.0, 1.5), (5, 0.1, 3), PAPER)
for sx in (-1, 1): box('gwallS', (GX + sx*2.5, 0.5, 1.5), (0.1, 5, 3), PAPER)
for k in range(10):
    box('stripe', (GX - 2.25 + k*0.5, 2.94, 1.5), (0.18, 0.01, 3), PAPER2)
box('gceil', (GX, 0.5, 3.05), (5, 5, 0.1), C['ceil'])
box('rug', (GX, 0.4, 0.01), (2.6, 2.0, 0.02), mat('rug', (0.75, 0.18, 0.2)), 0.05)
box('gwin', (GX + 1.1, 2.93, 1.65), (1.2, 0.02, 1.0), C['win'])
box('gwinf', (GX + 1.1, 2.92, 1.65), (1.34, 0.03, 1.14), WOOD)
box('gsill', (GX + 1.1, 2.82, 1.08), (1.4, 0.2, 0.06), WOOD)
for sx in (-1, 1): box('curtain', (GX + 1.1 + sx*0.78, 2.85, 1.7), (0.28, 0.06, 1.3), mat('curt', (0.4, 0.6, 0.85)), 0.03)
box('frame', (GX - 1.2, 2.93, 1.9), (0.7, 0.03, 0.55), C['gold'], 0.02); box('photo', (GX - 1.2, 2.91, 1.9), (0.56, 0.01, 0.42), C['hood'])
cyl('lamp', (GX - 1.8, 1.8, 0.8), 0.03, 1.6, C['ink']); cyl('shade', (GX - 1.8, 1.8, 1.65), 0.25, 0.3, C['sign'])
box('basket', (GX + 0.9, 0.2, 0.15), (0.5, 0.4, 0.3), WOOD, 0.04)
for k in range(4): sphere('yarn', (GX + 0.8 + (k % 2)*0.2, 0.15 + (k//2)*0.18, 0.36), 0.12, C['red'] if k % 2 else C['white'])
# rocking chair
rock = empty('rock', (GX, 0.6, 0))
RC = mat('rockc', (0.55, 0.3, 0.16))
box('rseat', (0, 0, 0.47), (0.7, 0.6, 0.08), RC, 0.02, rock)
box('rback', (0, 0.32, 1.05), (0.7, 0.08, 1.1), RC, 0.02, rock)
for sx in (-1, 1):
    box('rleg', (sx*0.3, 0, 0.23), (0.05, 0.05, 0.46), RC, 0, rock)
    box('rbase', (sx*0.3, 0, 0.03), (0.05, 0.95, 0.06), RC, 0.02, rock)
for i, f in enumerate(range(0, TL['frames'], 22)):
    K(rock, 'rotation_euler', f, (0.06 if i % 2 else -0.06, 0, 0))
# Grandma knitting in the chair
g_root, g_head = npc(Vector((GX, 0.6, 0)), C['purple'], sit=True, face=0.0, hair=C['grey'])
box('bun', (0, 0.12, 0.6), (0.22, 0.22, 0.16), C['grey'], 0.06, g_head)
for sx in (-1, 1): box('glass', (sx*0.1, -0.236, 0.33), (0.14, 0.01, 0.11), mat('lens', (0.82, 0.92, 1.0)), 0.01, g_head)
box('gbridge', (0, -0.246, 0.35), (0.08, 0.01, 0.015), C['ink'], 0, g_head)
gneed = empty('gneed', (GX, 0.05, 1.05))
cyl('gn1', (0, 0, 0), 0.012, 0.5, C['gold'], rot=(0.6, 0, 0.5), parent=gneed, verts=8)
cyl('gn2', (0, 0, 0), 0.012, 0.5, C['gold'], rot=(-0.6, 0, -0.5), parent=gneed, verts=8)
g_root.parent = rock; g_root.location = (0, 0, 0)
gneed_rest = gneed.location.copy()
# her scarf: lap -> floor -> up the wall -> out the window
pts = [Vector((GX, 0.0, 0.95)), Vector((GX + 0.1, -0.3, 0.55)), Vector((GX + 0.2, -0.4, 0.05)), Vector((GX + 0.6, 0.6, 0.04)),
       Vector((GX + 1.0, 2.2, 0.04)), Vector((GX + 1.1, 2.78, 0.3)), Vector((GX + 1.1, 2.8, 1.12)), Vector((GX + 1.1, 3.1, 1.12))]
seg = 0
for i in range(len(pts) - 1):
    p0, p1 = pts[i], pts[i+1]; n = max(2, int((p1 - p0).length/0.12))
    for k in range(n):
        p = p0.lerp(p1, k/n); seg += 1
        o = box('gscarf', tuple(p), (0.3, 0.12, 0.05), C['red'] if (seg//2) % 2 else C['white'], 0.01)
        d = p1 - p0; o.rotation_euler = (math.atan2(d.z, math.hypot(d.x, d.y)) if d.z else 0, 0, math.atan2(-d.x, d.y))

# ---------------------------------------------------------------- the scarf-track world (x=800)
SX = 800.0
box('sground', (SX, -150, -1.05), (600, 700, 0.1), C['grass'])
moverS = empty('moverS', (0, 0, 0))
STRW = mat('strw', (1, 1, 1)); STRR = mat('strr', (0.88, 0.12, 0.15))
FRONT = 2.2
for k in range(460):
    y = FRONT - k*0.6
    box('band', (SX, y, -0.96), (2.8, 0.6, 0.07), STRR if (k//2) % 2 else STRW, 0.02, moverS)
for sx in (-1, 1):
    cyl('yarnrail', (SX + sx*0.72, -130, -0.86), 0.07, 270, C['red'], rot=(math.pi/2, 0, 0), verts=10)
for k in range(150):
    side = random.choice((-1, 1)); dx = side*random.uniform(5, 60); ty = random.uniform(-330, 80); th = random.uniform(1.6, 3.2)
    cyl('strunk', (SX + dx, ty, -1.0 + th/2), 0.18, th, C['trunk'], parent=moverS, verts=8)
    box('sleaves', (SX + dx, ty, -1.0 + th + 0.7), (1.6, 1.6, 1.5), random.choice((C['leaf'], C['leaf2'])), 0.25, moverS)
for k in range(16):
    sphere('shill', (SX + random.uniform(-260, 260), -420 - random.uniform(0, 80), -10), random.uniform(30, 55), C['hill'], (1.6, 1, 0.55))
# cyclic crawl of the band (2 stripes = 1.2 m) so the train looks like it is running along it
for f in range(0, TL['frames'] + 1, 6):
    K(moverS, 'location', f, Vector((0, -((f/30.0)*6.0 % 1.2), 0)))
lin(moverS)
train_shell(SX, -62.0, +1, ncar=5)
# engine nose
EY = -62.0 + 5*L*1.02
box('engine', (SX, EY + 2.2, 1.2), (3.4, 4.4, 2.9), C['shell'], 0.15)
box('enose', (SX, EY + 4.7, 0.6), (3.2, 1.0, 1.6), C['ink'], 0.12)
box('ewin', (SX, EY + 4.42, 1.95), (2.4, 0.04, 0.8), C['win'])
sphere('elamp', (SX, EY + 5.2, 0.85), 0.25, C['flower'])
cyl('chimney', (SX - 0.8, EY + 3.0, 3.0), 0.25, 0.9, C['ink'])
# giant knitting needles at the front, laying the fresh scarf
kn = empty('kneedles', (SX, EY + 6.2, -0.3))
cyl('kn1', (0, 0, 0), 0.06, 2.6, C['gold'], rot=(0.7, 0, 0.6), parent=kn, verts=10)
cyl('kn2', (0, 0, 0), 0.06, 2.6, C['gold'], rot=(-0.7, 0, -0.6), parent=kn, verts=10)
for i, f in enumerate(range(0, TL['frames'], 4)):
    K(kn, 'rotation_euler', f, (0, 0, 0.2 if i % 2 else -0.2))
for k in range(10):
    box('fresh', (SX, EY + 5.6 + k*0.12, -0.96), (2.8, 0.12, 0.07), STRR if (k//2) % 2 else STRW, 0.01)

# ---------------------------------------------------------------- the last shot set: real tracks, a scarf lying across (Set B, y≈-128)
for k in range(28):
    x_ = EX - 1.6 + k*0.12
    box('xscarf', (x_, -128 + 0.06*math.sin(k*0.7), -0.8 + 0.03*math.sin(k)), (0.12, 0.32, 0.05), C['red'] if (k//2) % 2 else C['white'], 0.01)
for k in range(8):
    box('thread', (EX + 1.75 + k*0.05, -128 - k*0.06, -0.9), (0.06, 0.02, 0.02), C['red'])

# ================================================================= SHOTS
def knit(nd, a, b, every=3, amp=0.35):
    for i, f in enumerate(range(a, b, every)):
        K(nd, 'rotation_euler', f, (0, 0, amp if i % 2 else -amp))
def talk(h_, line, every=5, amp=0.06):
    for i, f in enumerate(range(vf(line), vf(line, 1.0), every)):
        K(h_.head, 'rotation_euler', f, (amp*(1 if i % 2 else 0), 0, 0.04*math.sin(i)))

# 1 OPENER — Grandma knitting, looks up at you
a, b = sh('opener'); c = cam('c_opener', 34)
knit(gneed, a, b, 3)
K(g_head, 'rotation_euler', a, (0.35, 0, 0)); K(g_head, 'rotation_euler', vf('1', 0.7), (0.35, 0, 0)); K(g_head, 'rotation_euler', vf('1', 0.8), (-0.05, 0, 0))
campath(c, a, b, (GX + 0.3, -1.6, 1.4), (GX, 0.5, 1.3), (GX + 0.2, -1.0, 1.38), (GX, 0.55, 1.35), n=4)
CAM_SWITCH.append(('c_opener', a))
# 2 RECAP — frames from Part 4 (linked at assembly)
ra, rb = sh('recap')
# 3 SIT — he sits; looks out the front
a, b = sh('sit'); c = cam('c_sit', 24)
K(swivel, 'rotation_euler', 0, (0, 0, 0))
campath(c, a, b, (0.65, 87.2, 2.4), (0, 92, 1.1), (0.55, 87.8, 2.35), (0, 93, 0.9), n=3)
CAM_SWITCH.append(('c_sit', a))
# 4 NO TRACKS — over the shoulder through the window: just grass
a, b = sh('notracks'); c = cam('c_notracks', 30)
campath(c, a, b, (0.4, 88.7, 2.3), (0, 100, -0.2), (0.35, 89.2, 2.25), (0, 100, -0.4), n=3)
hs.shock(vf('4', 0.2), 3)
CAM_SWITCH.append(('c_notracks', a))
# 5 OLD — "There never are, kid."
a, b = sh('old5'); c = cam('c_old5', 36)
talk(oldm, '5')
campath(c, a, b, (0.3, 88.0, 1.75), (0.95, 88.9, 1.78), (0.4, 88.15, 1.75), (0.95, 88.9, 1.78), n=2)
CAM_SWITCH.append(('c_old5', a))
# 6 HERO asks
a, b = sh('heroq'); c = cam('c_heroq', 36)
K(hs.head, 'rotation_euler', a, (0, 0, 0)); K(hs.head, 'rotation_euler', a+8, (0, 0, -0.6))
campath(c, a, b, (0.5, 90.3, 1.7), (0, 89.35, 1.55), (0.45, 90.2, 1.68), (0, 89.35, 1.56), n=2)
CAM_SWITCH.append(('c_heroq', a))
# 7 OLD points to the little door
a, b = sh('old7'); c = cam('c_old7', 28)
talk(oldm, '7')
K(oldm.armR, 'rotation_euler', a, (0, 0, 0)); K(oldm.armR, 'rotation_euler', vf('7', 0.4), (-1.35, 0, -1.0))
campath(c, a, b, (0.9, 86.6, 1.8), (0.4, 88.6, 1.5), (0.95, 86.9, 1.78), (0.4, 88.6, 1.5), n=3)
CAM_SWITCH.append(('c_old7', a))
# 8 DOOR 501 — it creaks open
a, b = sh('door501'); c = cam('c_door501', 30)
K(dh, 'rotation_euler', 0, (0, 0, 0)); K(dh, 'rotation_euler', vf('8', 0.8), (0, 0, 0)); K(dh, 'rotation_euler', b, (0, 0, -1.4))
campath(c, a, b, (-0.4, 88.3, 1.6), (-1.5, 86.55, 1.3), (-0.6, 87.8, 1.55), (-1.5, 86.55, 1.3), n=3)
CAM_SWITCH.append(('c_door501', a))
# 9 GRANDMA — knitting impossibly fast
a, b = sh('grandma'); c = cam('c_grandma', 26)
knit(gneed, a, b, 2, 0.45)
K(g_head, 'rotation_euler', a, (0.35, 0, 0))
campath(c, a, b, (GX - 0.6, -2.2, 1.7), (GX, 0.6, 1.0), (GX - 0.4, -1.5, 1.6), (GX, 0.6, 1.0), n=3)
CAM_SWITCH.append(('c_grandma', a))
# 10 SCARF — follow it to the window, then outside: it runs under the train and out in front
a, b = sh('scarf'); cut10 = vf('10', 0.45)
c = cam('c_scarf', 26); knit(gneed, a, cut10, 2, 0.45)
campath(c, a, cut10, (GX + 0.2, -0.6, 0.6), (GX + 0.9, 2.0, 0.2), (GX + 0.7, 1.4, 1.0), (GX + 1.1, 3.0, 1.1), n=3)
c2 = cam('c_scarf2', 24)
campath(c2, cut10, b, (SX + 2.6, EY + 9.0, 0.4), (SX, EY + 3.0, -0.6), (SX + 2.2, EY + 8.0, 0.6), (SX, EY + 1.0, -0.6), n=3)
CAM_SWITCH += [('c_scarf', a), ('c_scarf2', cut10)]
# 11 AERIAL — the tracks were her scarf
a, b = sh('aerial'); c = cam('c_aerial', 22)
campath(c, a, b, (SX + 6, EY + 14, 5), (SX, EY - 10, -0.5), (SX + 22, EY + 24, 38), (SX, EY - 120, -2), n=6)
CAM_SWITCH.append(('c_aerial', a))
# 12 GRANDMA talks
a, b = sh('gtalk'); c = cam('c_gtalk', 36)
K(g_head, 'rotation_euler', a, (-0.05, 0, 0))
for i, f in enumerate(range(vf('12'), vf('12', 1.0), 6)): K(g_head, 'rotation_euler', f, (-0.05 + (0.05 if i % 2 else 0), 0, 0.05*math.sin(i)))
K(gneed, 'rotation_euler', a, (0, 0, 0))
campath(c, a, b, (GX + 0.25, -0.9, 1.45), (GX, 0.6, 1.4), (GX + 0.2, -0.6, 1.45), (GX, 0.6, 1.42), n=3)
CAM_SWITCH.append(('c_gtalk', a))
# 13 NEEDLES — held out to him (and to you)
a, b = sh('needles'); c = cam('c_needles', 40)
K(gneed, 'location', a, gneed_rest); K(gneed, 'location', a+12, gneed_rest + Vector((0, -0.45, 0.25)))
K(gneed, 'location', sh('turn')[1], gneed_rest + Vector((0, -0.45, 0.25)))
campath(c, a, b, (GX + 0.1, -1.1, 1.35), (GX, -0.4, 1.25), (GX + 0.08, -0.95, 1.33), (GX, -0.4, 1.25), n=2)
CAM_SWITCH.append(('c_needles', a))
# 14 "Your turn" — the hero in the doorway
a, b = sh('turn'); c = cam('c_turn', 26)
ht = Hero('h_turn', (GX - 0.2, -1.2, 0), face=0.0); vis_tree(ht.root, a, b)
K(ht.root, 'rotation_euler', a, (0, 0, math.pi))
campath(c, a, b, (GX + 1.5, -2.5, 1.85), (GX - 0.1, -0.5, 1.35), (GX + 1.35, -2.2, 1.8), (GX - 0.1, -0.5, 1.35), n=3)
CAM_SWITCH.append(('c_turn', a))
# 15 KNIT — the hero in the rocking chair, Grandma standing; then the train runs on
a, b = sh('knit'); cut15 = vf('15', 0.55)
vis_tree(g_root, 0, a)
hk = Hero('h_knit', (0, 0, 0), face=0.0, sit=True); hk.root.parent = rock
vis_tree(hk.root, a, 99999)
hn = empty('hneed', (0, -0.55, 1.0), hk.root)
cyl('hn1', (0, 0, 0), 0.012, 0.5, C['gold'], rot=(0.6, 0, 0.5), parent=hn, verts=8)
cyl('hn2', (0, 0, 0), 0.012, 0.5, C['gold'], rot=(-0.6, 0, -0.5), parent=hn, verts=8)
for arm, s in ((hk.armL, 1), (hk.armR, -1)): K(arm, 'rotation_euler', a, (-1.1, 0, s*0.35))
knit(hn, a, TL['frames'], 3, 0.35)
gs, gsh = npc(Vector((GX + 0.95, 0.3, 0)), C['purple'], sit=False, face=-0.6, hair=C['grey'])
box('bun2', (0, 0.12, 0.6), (0.22, 0.22, 0.16), C['grey'], 0.06, gsh)
for sx in (-1, 1): box('glass2', (sx*0.1, -0.236, 0.33), (0.14, 0.01, 0.11), mat('lens', (0.82, 0.92, 1.0)), 0.01, gsh)
vis_tree(gs, a, 99999)
for o in [gneed] + list(gneed.children): pass
vis_tree(gneed, 0, a)
c = cam('c_knit', 26)
campath(c, a, cut15, (GX - 0.5, -2.0, 1.6), (GX + 0.2, 0.5, 1.1), (GX - 0.3, -1.4, 1.55), (GX + 0.2, 0.5, 1.1), n=3)
c2 = cam('c_knit2', 24)
campath(c2, cut15, b, (SX - 14, EY + 30, 16), (SX, EY - 20, 0), (SX - 10, EY + 18, 9), (SX, EY - 30, 0), n=3)
CAM_SWITCH += [('c_knit', a), ('c_knit2', cut15)]
# 16 THREAD — real tracks, a scarf lying across them
a, b = sh('thread'); c = cam('c_thread', 30)
campath(c, a, b, (EX + 0.4, -123.0, 0.1), (EX + 0.3, -128.5, -0.85), (EX + 0.9, -126.3, -0.45), (EX + 1.9, -128.2, -0.9), n=3)
CAM_SWITCH.append(('c_thread', a))
# 17 FINAL — he looks right at you
a, b = sh('final'); c = cam('c_final', 40)
K(hk.head, 'rotation_euler', a, (0.3, 0, 0)); K(hk.head, 'rotation_euler', vf('17', 0.1), (0.3, 0, 0)); K(hk.head, 'rotation_euler', vf('17', 0.3), (0.0, 0, 0))
K(hk.mouth, 'scale', a, (1, 1, 1)); K(hk.mouth, 'scale', vf('17', 0.95), (1.4, 1, 1.4))
campath(c, a, b, (GX, -1.5, 1.45), (GX, 0.6, 1.45), (GX, -0.9, 1.45), (GX, 0.6, 1.47), n=3)
CAM_SWITCH.append(('c_final', a))

for name, f in CAM_SWITCH:
    m = S.timeline_markers.new(name, frame=f); m.camera = CAMS[name]
S.camera = CAMS['c_opener']
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.render.resolution_percentage = int(RES*100)
S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 92
S.render.filepath = OUT
S.view_settings.view_transform = 'Standard'; S.view_settings.exposure = 0.55
S.render.engine = 'BLENDER_WORKBENCH'
shd = S.display.shading
shd.light = 'STUDIO'; shd.color_type = 'MATERIAL'; shd.studio_light = 'paint.sl'
shd.show_shadows = True; shd.shadow_intensity = 0.3
shd.show_cavity = True; shd.cavity_type = 'WORLD'; shd.show_specular_highlight = True
S.display.render_aa = 'FXAA'
if STILLS:
    for f in STILLS:
        S.frame_set(f); S.render.filepath = OUT + '%04d' % f; bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
