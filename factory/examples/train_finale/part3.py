import sys, json, math, random
SRC = open('/home/claude/ep/episode.py').read()
exec(SRC[:SRC.index('# ================================================================= SET A')])
random.seed(33)
TL = json.load(open('/home/claude/ep3/timeline.json'))
SH = {s['name']: (s['a'], s['b']) for s in TL['shots']}
VO = {v['line']: v for v in TL['vo']}
S.frame_start, S.frame_end = FS, (FE if FE is not None else TL['frames']-1)
def sh(n): return SH[n]
def lin(o):
    for fc in all_fcurves(o):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'

EX = 40.0; ye = -L
mover = empty('mover', (0, 0, 0))   # everything outside our train (moves when we roll backwards)

# ---------------------------------------------------------------- our last carriage + door
carriage(0, None, x=EX, npcs=0, poles=False, endframe=True)
hinge = empty('hinge', (EX-0.5, ye, 0))
box('door', (0.5, 0, 1.05), (1.0, 0.12, 2.1), C['steel'], 0.03, hinge)
for k in range(5):
    box('haz', (0.5, 0.065, 0.15 + k*0.42), (1.0, 0.01, 0.12), C['hazard'], 0, hinge)
    box('haz2', (0.5, -0.065, 0.15 + k*0.42), (1.0, 0.01, 0.12), C['hazard'], 0, hinge)
owheel = empty('owheel', (0.5, -0.11, 1.3), hinge); owheel.rotation_euler = (math.pi/2, 0, 0)
bpy.ops.mesh.primitive_torus_add(major_radius=0.22, minor_radius=0.035, location=(0, 0, 0))
t_ = bpy.context.object; t_.data.materials.append(C['red']); t_.parent = owheel
for k in range(3):
    box('spoke', (0, 0, 0), (0.44, 0.03, 0.03), C['red'], 0, owheel).rotation_euler = (0, k*math.pi/3, 0)
cyl('hub', (0, 0, 0), 0.05, 0.06, C['red'], rot=(math.pi/2, 0, 0), parent=owheel)
box('endwall', (EX-1.2, ye, H/2), (0.9, 0.2, H), C['steel'])
box('endwall2', (EX+1.2, ye, H/2), (0.9, 0.2, H), C['steel'])

def train_shell(x, y_back, direction, ncar=6, par=None):
    for i in range(ncar):
        y0 = y_back + direction*(i*L*1.02); yc = y0 + direction*L/2
        for sx in (-1, 1):
            box('shell', (x + sx*1.75, yc, 1.3), (0.06, L, 3.0), C['shell'], 0, par)
            box('stripe', (x + sx*1.785, yc, 1.0), (0.02, L, 0.25), C['shell2'], 0, par)
            for k in range(4):
                box('swin', (x + sx*1.785, y0 + direction*(1.6 + k*2.9), 1.55), (0.02, 1.9, 0.9), C['win'], 0, par)
        box('roof', (x, yc, 2.85), (3.6, L, 0.2), C['shell2'], 0.05, par)
        box('under', (x, yc, -0.45), (3.0, L-0.6, 0.8), C['ink'], 0, par)
        for wy in (y0 + direction*2, y0 + direction*(L-2)):
            for sx in (-1, 1):
                cyl('wheel', (x + sx*0.75, wy, -0.55), 0.36, 0.12, C['steel'], rot=(0, math.pi/2, 0), parent=par)
    s = -direction
    box('backtop', (x, y_back + s*0.02, 2.85), (3.6, 0.1, 0.4), C['shell2'], 0, par)
    for sx in (-1, 1):
        box('backside', (x + sx*1.68, y_back + s*0.02, 1.3), (0.18, 0.12, 3.0), C['shell'], 0, par)
    PY = y_back + s*1.2
    box('platform', (x, PY, -0.05), (3.0, 2.2, 0.12), C['steel'], 0.02, par)
    for sx in (-1, 1):
        box('railS', (x + sx*1.45, PY, 0.95), (0.06, 2.2, 0.06), C['ink'], 0, par)
        for py in (y_back + s*0.2, PY, y_back + s*2.25):
            box('postS', (x + sx*1.45, py, 0.48), (0.06, 0.06, 0.96), C['ink'], 0, par)
    box('railB', (x, y_back + s*2.25, 0.95), (2.96, 0.06, 0.06), C['ink'], 0, par)
    for px in (-0.9, -0.3, 0.3, 0.9):
        box('postB', (x+px, y_back + s*2.25, 0.48), (0.05, 0.05, 0.96), C['ink'], 0, par)
    if direction < 0:   # the other trains' back wall + door + sign
        box('door2', (x, y_back+0.02, 1.05), (1.0, 0.14, 2.1), C['steel'], 0.03, par)
        for k in range(5): box('haz3', (x, y_back+0.1, 0.15 + k*0.42), (1.0, 0.01, 0.12), C['hazard'], 0, par)
        for sx in (-1, 1): box('frame2', (x + sx*1.05, y_back, H/2), (1.1, 0.25, H), C['trim'], 0, par)
        box('frametop2', (x, y_back, H-0.25), (1.0, 0.25, 0.5), C['trim'], 0, par)
        box('dsign2', (x, y_back+0.15, 2.42), (1.7, 0.03, 0.46), C['white'], 0.02, par)
        text('DO NOT OPEN', (x, y_back+0.175, 2.5), 0.2, C['red'], parent=par)
    return PY

train_shell(EX, ye, +1)
spk = box('speaker', (EX+0.95, ye-0.14, 2.35), (0.5, 0.12, 0.34), C['grey'], 0.03)
for k in range(5): box('grille', (0, -0.065, -0.12 + k*0.06), (0.4, 0.01, 0.025), C['ink'], 0, spk)

# ---------------------------------------------------------------- the endless line of trains (+ doubles)
GAP = 44.0
Y2 = ye - 38.0
TRAINS_Y = [Y2 - k*GAP for k in range(9)]
for yb in TRAINS_Y: train_shell(EX, yb, -1, ncar=2, par=mover)

SCRATCH = mat('scratch', (0.15, 0.1, 0.08))
def add_scratch(hero):
    box('scr', (0.0, -0.2, -0.64), (0.2, 0.012, 0.025), SCRATCH, 0, hero.legs[0]).rotation_euler = (0, 0.5, 0)

doubles = []
for k, yb in enumerate(TRAINS_Y):
    if k == 0: continue
    d = Hero(f'dbl{k}', (EX + random.uniform(-0.3, 0.3), yb + 1.4, 0), face=random.uniform(-2.6, 2.6))
    for ob in list(d.root.children_recursive):
        if ob.name.startswith('shine'): bpy.data.objects.remove(ob, do_unlink=True)
    d.root.parent = mover
    doubles.append(d)

# ground / track / trees
box('ground', (EX, -200, -1.05), (500, 900, 0.1), C['grass'])
for sx in (-1, 1): box('rail', (EX + sx*0.72, -200, -0.88), (0.08, 900, 0.12), C['rail'])
box('ballast', (EX, -200, -0.99), (2.6, 900, 0.06), C['dirt'])
for k in range(560): box('sl', (EX, 60 - k*0.8, -0.95), (2.0, 0.22, 0.08), C['sleeper'], 0, mover)
for k in range(160):
    side = random.choice((-1, 1)); dx = side*random.uniform(4.0, 34.0)
    ty = random.uniform(-440, 60); th = random.uniform(1.6, 3.2)
    cyl('trunk', (EX+dx, ty, -1.0 + th/2), 0.18, th, C['trunk'], parent=mover, verts=8)
    box('leaves', (EX+dx, ty, -1.0 + th + 0.7), (1.6, 1.6, 1.5), random.choice((C['leaf'], C['leaf2'])), 0.25, mover)
for k in range(14):
    sphere('hill', (EX + random.uniform(-200, 200), -560 - random.uniform(0, 80), -10), random.uniform(30, 55), C['hill'], (1.6, 1, 0.55))

w = bpy.data.worlds.new('w'); S.world = w; w.color = (0.58, 0.63, 0.72)

# ---------------------------------------------------------------- characters
HY = ye - 1.4
hero = Hero('hero', (EX-0.15, HY, 0), face=0.0)
add_scratch(hero)
near = Hero('near', (EX+0.1, Y2+1.4, 0), face=math.pi)    # the double who climbs down
K(near.mouth, 'scale', 0, (1, 1, 1))
add_scratch(near)
for ob in list(near.root.children_recursive):
    if ob.name.startswith('shine'): bpy.data.objects.remove(ob, do_unlink=True)

# ---------------------------------------------------------------- SHOTS
CAM_SWITCH = []
def mk(name, lens):
    c = cam(name, lens); return c

# 1 HOOK — hero face, then the double's face, same framing
a, b = sh('hook'); cutH = round(VO['1']['start']*30 + 0.55*VO['1']['dur']*30)
c = mk('c_hook', 45)
campath(c, a, cutH, (EX-0.15, HY-1.35, 1.75), (EX-0.15, HY, 1.75), (EX-0.15, HY-1.15, 1.75), (EX-0.15, HY, 1.75), n=3)
K(hero.head, 'rotation_euler', a, (0, 0, 0))
c2 = mk('c_hook2', 45)
# the double stands on the ground below our platform in this flash-forward
NEAR_END = Vector((EX+0.05, ye - 4.2, -0.91))
campath(c2, cutH, b, NEAR_END + Vector((0.25, 1.35, 1.75)), NEAR_END + Vector((0, 0, 1.72)),
        NEAR_END + Vector((0.2, 1.1, 1.75)), NEAR_END + Vector((0, 0, 1.74)), n=3)
CAM_SWITCH += [('c_hook', a), ('c_hook2', cutH)]
# near-double position over time
K(near.root, 'location', 0, NEAR_END); K(near.root, 'location', b, NEAR_END)
K(near.root, 'rotation_euler', 0, (0, 0, math.pi)); K(near.root, 'rotation_euler', b, (0, 0, math.pi))
K(near.head, 'rotation_euler', cutH, (0, 0.0, 0)); K(near.head, 'rotation_euler', b, (0, 0.25, 0))

# 2 RECAP — frames come from Part 2 (no render needed)
ra, rb = sh('recap')
CAM_SWITCH += [('c_hook2', ra)]

# 3 WHEEL — outer wheel turns by itself, the hero backs away
a, b = sh('wheel'); c = mk('c_wheel', 30)
f0 = round((VO['3']['start'] + 0.62*VO['3']['dur'])*30)
K(owheel, 'rotation_euler', a, (math.pi/2, 0, 0)); K(owheel, 'rotation_euler', f0, (math.pi/2, 0, 0))
K(owheel, 'rotation_euler', b, (math.pi/2, -math.pi*0.9, 0))
K(hero.root, 'location', a, Vector((EX-0.15, HY, 0)))
hero.shock(f0 + 4, 4)
campath(c, a, b, (EX+0.75, ye-0.95, 1.5), (EX-0.02, ye-0.1, 1.3), (EX+0.6, ye-0.8, 1.45), (EX-0.02, ye-0.1, 1.3), n=4)
CAM_SWITCH += [('c_wheel', a)]

# 4 CLIMB — over the shoulder: the double climbs down onto the tracks
a, b = sh('climb'); c = mk('c_climb', 85)
K(hero.root, 'location', a, Vector((EX-0.15, HY, 0)))
P0 = Vector((EX+0.1, Y2+1.4, 0)); P1 = Vector((EX+0.1, Y2+2.3, 0.45)); P2 = Vector((EX+0.1, Y2+2.9, -0.91))
K(near.root, 'location', a, P0); K(near.root, 'location', a+18, P0)
K(near.root, 'location', a+30, P1); K(near.root, 'location', a+40, P2); K(near.root, 'location', b, P2)
K(near.root, 'rotation_euler', a, (0, 0, math.pi))
campath(c, a, b, (EX+0.7, ye-0.4, 2.05), (EX+0.1, Y2+2, 0.6), (EX+0.62, ye-0.7, 2.0), (EX+0.1, Y2+2, 0.5), n=4)
CAM_SWITCH += [('c_climb', a)]

# 5 WALK — he walks all the way to us, never blinking
a, b = sh('walk'); c = mk('c_walk', 30)
near.walk(a, b-10, P2, NEAR_END, step=10, swing=0.3)
K(near.root, 'location', b, NEAR_END)
campath(c, a, b, (EX+0.9, ye-3.6, 0.5), (EX+0.1, Y2+8, 0.6), (EX+0.85, ye-3.9, 0.5), (EX+0.1, ye-14, 0.6), n=4)
CAM_SWITCH += [('c_walk', a)]

# 6 SAME — hoodie, beanie, the scratch on the shoe
a, b = sh('same')
v6 = VO['6']; fA = round((v6['start'] + 0.38*v6['dur'])*30); fB = round((v6['start'] + 0.56*v6['dur'])*30); fC = round((v6['start'] + 0.74*v6['dur'])*30)
c = mk('c_same', 40); campath(c, a, fA, NEAR_END + Vector((0.45, 1.6, 1.95)), NEAR_END + Vector((0, 0, 1.3)), NEAR_END + Vector((0.4, 1.4, 1.9)), NEAR_END + Vector((0, 0, 1.6)), n=3)
c = mk('c_same_h', 45); campath(c, fA, fB, NEAR_END + Vector((0.45, 0.95, 1.05)), NEAR_END + Vector((0, 0, 1.0)), NEAR_END + Vector((0.4, 0.85, 1.05)), NEAR_END + Vector((0, 0, 1.0)), n=2)
c = mk('c_same_b', 45); campath(c, fB, fC, NEAR_END + Vector((-0.4, 0.9, 2.2)), NEAR_END + Vector((0, 0, 1.95)), NEAR_END + Vector((-0.35, 0.8, 2.15)), NEAR_END + Vector((0, 0, 1.95)), n=2)
c = mk('c_same_s', 40); campath(c, fC, b, NEAR_END + Vector((0.9, 0.45, 0.3)), NEAR_END + Vector((0.16, -0.05, 0.06)), NEAR_END + Vector((0.8, 0.4, 0.28)), NEAR_END + Vector((-0.16, -0.1, 0.05)), n=2)
CAM_SWITCH += [('c_same', a), ('c_same_h', fA), ('c_same_b', fB), ('c_same_s', fC)]

# 7/8 WHISPER — from the hero's eyes, looking down at the double; he whispers
a, b = sh('whisper'); c = mk('c_whisper', 38)
K(near.head, 'rotation_euler', a, (-0.35, 0, 0))   # looking up at us
campath(c, a, b, (EX-0.1, HY-0.6, 1.95), NEAR_END + Vector((0, 0, 1.6)), (EX-0.05, HY-0.8, 1.85), NEAR_END + Vector((0, 0, 1.6)), n=4)
v8 = VO['8']
for i, f in enumerate(range(round(v8['start']*30), round((v8['start']+v8['dur'])*30), 4)):
    K(near.mouth, 'scale', f, (0.7, 1, 2.2) if i % 2 == 0 else (1, 1, 1))
K(near.mouth, 'scale', round((v8['start']+v8['dur'])*30) + 2, (1, 1, 1))
CAM_SWITCH += [('c_whisper', a)]

# 9 HERO Q — confused close-up
a, b = sh('heroq'); c = mk('c_heroq', 40)
K(hero.head, 'rotation_euler', a, (0.15, 0, 0)); K(hero.head, 'rotation_euler', a+20, (0.15, 0.22, 0)); K(hero.head, 'rotation_euler', b, (0.15, 0.22, 0))
campath(c, a, b, (EX-0.15, HY-1.4, 1.65), (EX-0.15, HY, 1.8), (EX-0.15, HY-1.15, 1.67), (EX-0.15, HY, 1.8), n=3)
CAM_SWITCH += [('c_heroq', a)]

# 10 POINT — the double points down the tracks
a, b = sh('point'); c = mk('c_point', 26)
K(near.root, 'rotation_euler', a, (0, 0, math.pi)); K(near.root, 'rotation_euler', a+10, (0, 0, math.pi*0.9))
K(near.armR, 'rotation_euler', a, (0, 0, 0)); K(near.armR, 'rotation_euler', a+10, (1.45, 0, 0.2))
K(near.head, 'rotation_euler', a, (-0.35, 0, 0)); K(near.head, 'rotation_euler', a+12, (0, 0, 0.0))
campath(c, a, b, NEAR_END + Vector((1.2, 1.5, 1.3)), NEAR_END + Vector((-0.3, -4, 1.0)), NEAR_END + Vector((1.1, 1.2, 1.3)), NEAR_END + Vector((-0.3, -6, 1.0)), n=3)
CAM_SWITCH += [('c_point', a)]

# 11 TRAINS — crane up: trains forever
a, b = sh('trains'); c = mk('c_trains', 24)
campath(c, a, b, (EX+1.6, ye-0.5, 3.6), (EX, Y2-30, 0.5), (EX+3.0, ye+6, 22.0), (EX, Y2-150, -6.0), n=6)
CAM_SWITCH += [('c_trains', a)]

# 12 EVERY — long lens, sliding along the platforms
a, b = sh('every')
cuts = [a, a + (b-a)//3, a + 2*(b-a)//3, b]
for j in range(3):
    d = doubles[j]; dp = d.root.location.copy()
    cc = mk(f'c_every{j}', 45)
    campath(cc, cuts[j], cuts[j+1], dp + Vector((0.9, 3.4, 2.2)), dp + Vector((0, 0, 1.4)), dp + Vector((0.7, 2.9, 2.1)), dp + Vector((0, 0, 1.45)), n=2)
    CAM_SWITCH.append((f'c_every{j}', cuts[j]))

# 13 TURN — every double snaps to face the front, in unison
a, b = sh('turn'); c = mk('c_turn', 50)
fT = round((VO['13']['start'] + 0.62*VO['13']['dur'])*30)
for d in doubles:
    K(d.root, 'rotation_euler', a, tuple(d.root.rotation_euler)); K(d.root, 'rotation_euler', fT, tuple(d.root.rotation_euler))
    K(d.root, 'rotation_euler', fT+4, (0, 0, math.pi))
    K(d.head, 'rotation_euler', fT, (0, 0, 0)); K(d.head, 'rotation_euler', fT+4, (-0.3, 0, 0))
K(near.root, 'rotation_euler', fT, (0, 0, math.pi*0.9)); K(near.root, 'rotation_euler', fT+4, (0, 0, math.pi))
K(near.armR, 'rotation_euler', fT, (1.45, 0, 0.2)); K(near.armR, 'rotation_euler', fT+4, (0, 0, 0))
K(near.head, 'rotation_euler', fT, (0, 0, 0)); K(near.head, 'rotation_euler', fT+4, (-0.45, 0, 0))
dp = doubles[3].root.location.copy()
campath(c, a, b, dp + Vector((0.2, 4.2, 1.9)), dp + Vector((0, 0, 1.5)), dp + Vector((0.15, 3.2, 1.85)), dp + Vector((0, 0, 1.55)), n=4)
CAM_SWITCH += [('c_turn', a)]

# 14 MOVING — jolt, the double is gone
a, b = sh('moving'); c = mk('c_moving', 30)
vis_tree(near.root, 0, a)
fj = a + 9
camshake(c, a, b, (EX+0.4, HY-1.45, 1.8), (EX-0.15, HY, 1.75), amp=0.07, decay=12, every=2)
K(hero.body, 'rotation_euler', fj, (0, 0, 0)); K(hero.body, 'rotation_euler', fj+5, (0.25, 0, 0)); K(hero.body, 'rotation_euler', fj+15, (0, 0, 0))
for arm in hero.arms: K(arm, 'rotation_euler', fj, (0, 0, 0)); K(arm, 'rotation_euler', fj+5, (-1.5, 0, 0))
K(hero.head, 'rotation_euler', a, (0.15, 0.22, 0)); K(hero.head, 'rotation_euler', fj+6, (0, 0, 0))
hero.shock(fj, 3)
CAM_SWITCH += [('c_moving', a)]

# 15 BACK — rolling backwards toward the line of trains
a, b = sh('back'); c = mk('c_back', 22)
K(mover, 'location', 0, Vector((0, 0, 0))); K(mover, 'location', fj, Vector((0, 0, 0)))
pts = []
for f in range(fj, b+1, 3):
    tt = (f - fj)/30.0
    y = 0.5*1.6*tt*tt if tt < 3 else 0.5*1.6*9 + 4.8*(tt-3)
    pts.append((f, y))
for f, y in pts: K(mover, 'location', f, Vector((0, y*3.2, 0)))
lin(mover)
campath(c, a, b, (EX+0.75, ye-0.4, 2.0), (EX-0.3, Y2, 0.9), (EX+0.7, ye-0.5, 1.95), (EX-0.3, Y2, 1.0), n=4)
for arm in hero.arms: K(arm, 'rotation_euler', a, (-1.5, 0, 0))
CAM_SWITCH += [('c_back', a)]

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
