import sys, json, math, random
SRC = open('/home/claude/ep/episode.py').read()
exec(SRC[:SRC.index('# ================================================================= SET A')])
random.seed(77)
TL = json.load(open('/home/claude/hum/timeline.json'))
SH = {s['name']: (s['a'], s['b']) for s in TL['shots']}
VO = {v['line']: v for v in TL['vo']}
S.frame_start, S.frame_end = FS, (FE if FE is not None else TL['frames']-1)
NF = TL['frames']
def sh(n): return SH[n]
def vf(line, frac=0.0): v = VO[line]; return round((v['start'] + frac*v['dur'])*30)
def lin(o):
    for fc in all_fcurves(o):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
CAM_SWITCH = []

SKIN_G = mat('gskin', (0.96, 0.74, 0.55)); MOSS = mat('moss', (0.4, 0.75, 0.32)); ROAD = mat('road', (0.72, 0.66, 0.58))
STONE = mat('stone', (0.68, 0.66, 0.62)); FIELD = mat('field', (0.45, 0.8, 0.35))
HOUSE_COLS = [mat(f'h{i}', c) for i, c in enumerate([(0.98, 0.82, 0.5), (0.6, 0.8, 0.98), (0.98, 0.6, 0.6), (0.7, 0.92, 0.7), (0.95, 0.95, 0.9), (0.85, 0.7, 0.95)])]
ROOF_COLS = [mat(f'r{i}', c) for i, c in enumerate([(0.75, 0.2, 0.15), (0.25, 0.3, 0.55), (0.45, 0.28, 0.2), (0.2, 0.5, 0.35)])]

# ================================================================= THE GIANT (town = its back, top at z=0)
box('g_torso', (0, -10, -15.2), (44, 120, 30), SKIN_G, 1.5)
box('g_moss', (0, -10, -0.2), (44.6, 120.6, 0.45), MOSS, 0.2)
box('g_head', (0, 66, -9), (36, 34, 46), SKIN_G, 3.0)
box('g_hair', (0, 68, 14.3), (37, 35, 1.2), mat('ghair', (0.35, 0.22, 0.12)), 0.5)
box('g_mosshead', (0, 74, 13.5), (36.6, 20, 1.0), MOSS, 0.4)
for sx in (-1, 1):
    box('g_arm', (sx*27, 15, -24), (10, 60, 12), SKIN_G, 2.0)
    box('g_hand', (sx*27, 50, -25), (12, 12, 10), SKIN_G, 2.0)
    box('g_leg', (sx*11, -105, -18), (18, 70, 24), SKIN_G, 2.0)
    box('g_foot', (sx*11, -143, -14), (18, 8, 30), SKIN_G, 2.0)
    box('g_ear', (sx*18.5, 64, -2), (2, 8, 10), SKIN_G, 1.0)
box('g_shorts', (0, -72, -17), (45, 16, 29), mat('shorts', (0.3, 0.45, 0.85)), 1.5)
box('field', (0, -50, -30.1), (2000, 2000, 0.2), FIELD)
for k in range(220):
    a = random.uniform(0, 2*math.pi); r = random.uniform(70, 600)
    x, y = r*math.cos(a), r*math.sin(a) - 30
    if math.hypot(x - 260, y + 60) < 110: continue
    th = random.uniform(6, 12)
    cyl('ftrunk', (x, y, -30 + th/2), 0.7, th, C['trunk'], verts=8)
    box('fleaf', (x, y, -30 + th + 3), (7, 7, 6), random.choice((C['leaf'], C['leaf2'])), 1.0)
# the eye on the hill (faces the town, -Y)
EYE = Vector((0, 48.9, 4.0))
sphere('eye_white', EYE, 1.0, C['white'], (6.5, 0.6, 3.6))
pupil = empty('pupil', EYE + Vector((0, -0.55, 0)))
sphere('eye_iris', (0, 0, 0), 1.0, mat('iris', (0.45, 0.28, 0.12)), (2.5, 0.35, 2.5), pupil)
sphere('eye_pup', (0, -0.08, 0), 1.0, C['ink'], (1.25, 0.32, 1.25), pupil)
sphere('eye_shine', (0.8, -0.4, 0.8), 0.3, C['white'], parent=pupil)
lidU = empty('lidU', EYE + Vector((0, -0.2, 0)))
box('lid_u', (0, -0.6, 0), (14.5, 1.0, 7.8), MOSS, 0.6, lidU)
box('lash', (0, -1.15, -3.85), (13.5, 0.3, 0.35), C['ink'], 0, lidU)
box('g_mossfront', (0, 48.85, -10), (36.4, 0.3, 46), MOSS, 0.2)
sphere('g_dome', (0, 64, 12), 1.0, MOSS, (19.5, 17.5, 10))
for k in range(9): sphere('g_bump', (random.uniform(-15, 15), random.uniform(50, 58), random.uniform(6, 13)), random.uniform(2.5, 4.5), random.choice((MOSS, C['grass2'])), (1.3, 1, 1))
for k in range(10):
    x_, y_ = random.uniform(-14, 14), random.uniform(56, 76)
    cyl('htrunk', (x_, y_, 21), 0.35, 4, C['trunk'], verts=8); box('hleaf', (x_, y_, 24), (3.2, 3.2, 2.8), random.choice((C['leaf'], C['leaf2'])), 0.4)
for k in range(14): box('htuft', (random.uniform(-16, 16), random.uniform(55, 80), 14.2), (1.2, 1.2, 0.8), random.choice((C['leaf'], C['leaf2'], C['grass2'])), 0.2)
# lid closed: lidU at offset; opened: raised
def lid(f, open_amt):
    lidU.location = EYE + Vector((0, -0.2, 6.8*open_amt)); lidU.keyframe_insert('location', frame=f)
lid(0, 0.0)

# the second eye: in the ground of the field
GE = Vector((260, -60, -30.0))
sphere('ge_white', GE, 1.0, C['white'], (90, 45, 1.2))
sphere('ge_iris', GE + Vector((0, 0, 1.0)), 1.0, mat('iris', (0.45, 0.28, 0.12)), (36, 36, 0.6))
sphere('ge_pupil', GE + Vector((0, 0, 1.25)), 1.0, C['ink'], (17, 17, 0.6))
sphere('ge_shine', GE + Vector((12, 9, 1.7)), 5, C['white'], (1, 1, 0.15))
gelid = empty('gelid', GE + Vector((0, 0, 1.6)))
box('ge_lid', (0, 0, 0), (200, 100, 0.8), FIELD, 0, gelid)
box('ge_lash', (0, -46, 0.5), (180, 3, 0.6), C['ink'], 0, gelid)
K(gelid, 'location', 0, GE + Vector((0, 0, 1.6)))

# ================================================================= THE TOWN
box('road', (0, -8, 0.04), (6, 104, 0.08), ROAD)
for k in range(52): box('cobble', (random.uniform(-2.6, 2.6), random.uniform(-58, 42), 0.085), (0.5, 0.35, 0.03), mat('cob', (0.6, 0.55, 0.48)))
def house(x, y, side, col, roof, w=7.0, d=7.0, h=4.5, label=None):
    box('house', (x, y, h/2), (w, d, h), col, 0.08)
    for s in (-1, 1):
        r = box('roof', (x + s*w/4, y, h + 0.9), (w/2*1.17, d + 0.4, 0.35), roof, 0.05)
        r.rotation_euler = (0, -s*0.47, 0)
    fx = x - side*(w/2 + 0.02)
    door = box('hdoor', (fx, y - 1.2, 1.0), (0.06, 1.1, 2.0), mat('hdoorc', (0.45, 0.27, 0.15)))
    for dy in (1.2, 2.6):
        box('hwin', (fx, y + dy - 1.2, 2.6), (0.06, 1.0, 1.0), C['win'])
        box('hwinf', (fx - side*0.01, y + dy - 1.2, 2.6), (0.04, 1.15, 1.15), C['white'])
    box('hwin2', (fx, y - 1.2, 3.4 if h > 4 else 3.0), (0.06, 0.8, 0.7), C['win'])
    if label:
        box('hsign', (fx - side*0.08, y + 1.5, 3.7), (0.08, 3.2, 0.7), C['sign'], 0.03)
        text(label, (fx - side*0.13, y + 1.5, 3.7), 0.42, C['ink'], rot=(math.pi/2, 0, -side*math.pi/2))
LABELS = {(1, -16): 'BAKERY', (-1, -34): 'SCHOOL', (1, 20): 'TOWN HALL'}
for side in (-1, 1):
    for i, y in enumerate(range(-52, 44, 9)):
        if -2 < y < 16: continue
        house(side*8.5, y, side, HOUSE_COLS[(i*2 + (side > 0)) % 6], ROOF_COLS[(i + (side > 0)) % 4], label=LABELS.get((side, y)))
# square
box('square', (0, 7, 0.05), (16, 16, 0.1), mat('sq', (0.78, 0.72, 0.62)))
box('tower', (-9, 9, 6), (3.2, 3.2, 12), mat('towerc', (0.9, 0.85, 0.75)), 0.1)
box('tower_roof', (-9, 9, 12.6), (3.6, 3.6, 1.2), ROOF_COLS[0], 0.1)
cyl('clock', (-7.38, 9, 9.5), 1.2, 0.08, C['white'], rot=(0, math.pi/2, 0))
box('ch1', (-7.32, 9, 9.85), (0.03, 0.1, 0.75), C['ink']); box('ch2', (-7.32, 9.3, 9.5), (0.03, 0.6, 0.1), C['ink'])
# law sign
box('lawsign', (4.5, 11, 3.0), (5.2, 0.2, 2.6), C['white'], 0.06)
box('lawtop', (4.5, 10.88, 3.95), (5.2, 0.05, 0.6), C['red'])
for sx in (-1, 1): box('lawpost', (4.5 + sx*2.3, 11, 1.0), (0.2, 0.2, 2.0), C['trunk'])
text('RULE #1', (4.5, 10.85, 3.95), 0.42, C['white'], rot=FACE_NY)
text('NEVER STOP', (4.5, 10.87, 3.15), 0.55, C['ink'], rot=FACE_NY)
text('HUMMING', (4.5, 10.87, 2.35), 0.62, C['red'], rot=FACE_NY)
# podium + mic
box('podium', (0, 13, 0.6), (2.0, 1.2, 1.2), C['red'], 0.06)
cyl('micstand', (0, 12.2, 0.9), 0.03, 1.8, C['ink'], verts=8)
sphere('mic', (0, 12.2, 1.85), 0.08, C['grey'])
# walls (north wall faces the hill)
for yw in (46.5, -59):
    box('wall', (0, yw, 1.8), (40, 1.2, 3.6), STONE, 0.08)
    for k in range(20): box('crenel', (-19 + k*2, yw, 3.85), (1.0, 1.2, 0.5), STONE)
for sx in (-1, 1): box('wallside', (sx*20, -6, 1.8), (1.2, 105, 3.6), STONE, 0.08)
box('wallwalk', (0, 45.6, 3.0), (40, 1.0, 0.15), STONE)
# lamps + trees in town
for y in range(-50, 44, 12):
    for sx in (-1, 1):
        if -2 < y < 16: continue
        cyl('lamp', (sx*3.6, y, 1.6), 0.07, 3.2, C['ink'], verts=8); sphere('lampg', (sx*3.6, y, 3.3), 0.25, C['flower'])
for k in range(30):
    x = random.choice((-1, 1))*random.uniform(14, 19); y = random.uniform(-55, 43)
    cyl('ttrunk', (x, y, 1.2), 0.2, 2.4, C['trunk'], verts=8); box('tleaf', (x, y, 3.1), (2.2, 2.2, 2.0), random.choice((C['leaf'], C['leaf2'])), 0.3)

# ================================================================= PEOPLE
HAIRS = [C['ink'], C['trunk'], C['grey'], mat('blond', (0.95, 0.8, 0.35)), None]
people = []   # (root, head, phase)
spots = [(-2.0, -46), (1.8, -44), (-1.2, -38), (2.3, -33), (-2.4, -27), (1.0, -24), (-1.6, -16), (2.2, -10),
         (-2.6, -4), (5.0, 2), (-5.5, 4), (3.5, 6), (-3.0, 9), (6.5, 8), (-6.0, 14), (2.5, 18), (-2.0, 24), (1.5, 31), (-1.8, 37), (2.4, 40)]
for i, (x, y) in enumerate(spots):
    rt, hd = npc(Vector((x, y, 0)), random.choice(NPC_COLS + [C['navy'], C['purple']]), face=random.uniform(-2.5, 2.5), hair=random.choice(HAIRS))
    people.append((rt, hd, random.uniform(0, 6.28)))
# baker
bk, bkh = npc(Vector((4.3, -17.5, 0)), C['white'], face=-math.pi/2)
box('chefhat', (0, 0, 0.66), (0.42, 0.42, 0.45), C['white'], 0.08, bkh)
box('bread', (0, -0.35, 1.0), (0.6, 0.25, 0.22), mat('bread', (0.85, 0.55, 0.25)), 0.1, bk)
people.append((bk, bkh, 1.0))
# teacher + kids + board
tc, tch = npc(Vector((-4.3, -32.8, 0)), C['npc3'], face=math.pi/2 + 0.5, hair=C['ink'])
people.append((tc, tch, 2.0))
box('tboard', (-4.9, -34.4, 1.5), (0.1, 2.6, 1.5), C['board'], 0.02)
text('HUMMING 101', (-4.83, -34.4, 1.8), 0.28, C['chalk'], rot=(math.pi/2, 0, math.pi/2), extrude=0.002)
text('mmm mmm mmm', (-4.83, -34.4, 1.3), 0.22, C['chalk'], rot=(math.pi/2, 0, math.pi/2), extrude=0.002)
for k in range(3):
    kr, kh = npc(Vector((-2.4, -35.4 + k*1.0, 0)), random.choice(NPC_COLS), sit=True, face=-math.pi/2, scale=0.75)
    people.append((kr, kh, k*1.3))
# dog
dog = empty('dog', (2.2, -12, 0)); dog.rotation_euler = (0, 0, 0.6)
DOGC = mat('dogc', (0.85, 0.6, 0.3))
box('dbody', (0, 0, 0.5), (0.45, 0.9, 0.4), DOGC, 0.06, dog)
dhead = empty('dhead', (0, -0.55, 0.75), dog)
box('dh', (0, 0, 0), (0.4, 0.4, 0.38), DOGC, 0.06, dhead)
box('dsnout', (0, -0.27, -0.06), (0.22, 0.18, 0.16), mat('snout', (0.95, 0.85, 0.7)), 0.03, dhead)
box('dnose', (0, -0.37, -0.02), (0.08, 0.04, 0.06), C['ink'], 0.01, dhead)
for sx in (-1, 1):
    box('dear', (sx*0.17, 0.03, 0.25), (0.1, 0.12, 0.22), mat('dear', (0.6, 0.38, 0.18)), 0.02, dhead)
    box('deye', (sx*0.09, -0.205, 0.07), (0.06, 0.02, 0.07), C['ink'], 0.01, dhead)
    for sy in (-0.3, 0.3): box('dleg', (sx*0.14, sy, 0.15), (0.12, 0.12, 0.35), DOGC, 0.02, dog)
box('dtail', (0, 0.5, 0.75), (0.08, 0.3, 0.08), DOGC, 0.02, dog).rotation_euler = (0.8, 0, 0)
people.append((dog, dhead, 0.5))
# mom
mm, mmh = npc(Vector((-4.4, -41, 0)), C['npc4'], face=math.pi/2, hair=C['trunk'])
box('momhair', (0, 0.18, 0.15), (0.5, 0.15, 0.55), C['trunk'], 0.04, mmh)
people.append((mm, mmh, 3.0))
# mayor
my, myh = npc(Vector((0, 13.9, 0.0)), C['navy'], face=0.0, hair=C['grey'], scale=1.05)
box('tophat', (0, 0, 0.78), (0.36, 0.36, 0.5), C['ink'], 0.02, myh); box('brim', (0, 0, 0.55), (0.55, 0.55, 0.05), C['ink'], 0, myh)
box('sash', (0, -0.17, 1.05), (0.12, 0.02, 0.66), C['red'], 0, my).rotation_euler = (0, 0.6, 0)
box('stache', (0, -0.245, 0.22), (0.26, 0.03, 0.06), C['grey'], 0.01, myh)
my.location.z = 0.0
MAYOR = (my, myh, 0.2)

# ---- humming / tiring / sleeping / cheering behaviour over time
T_QUIET = sh('quiet')[0]; T_TIRED = sh('tired')[0]; T_MAYOR = sh('mayor')[0]
T_CHEER = sh('cheer')[0] + 6
def behave(rt, hd, ph, is_mayor=False):
    asleep_at = T_MAYOR if not is_mayor else vf('12', 0.4)
    base_rot = tuple(rt.rotation_euler)
    for f in range(0, NF + 1, 6):
        if f < T_QUIET or f >= sh('cheer')[0]:
            amp = 0.09
            hd.rotation_euler = (amp*math.sin(f*0.18 + ph), 0, 0.06*math.sin(f*0.07 + ph))
        elif f < asleep_at:
            u = (f - T_QUIET)/max(1, asleep_at - T_QUIET)
            hd.rotation_euler = (0.1 + 0.4*u + 0.04*math.sin(f*0.12 + ph), 0, 0)
        else:
            hd.rotation_euler = (0.65, 0, 0.1)
        hd.keyframe_insert('rotation_euler', frame=f)
    # sway / lean when asleep, jump when cheering
    rt.rotation_euler = base_rot; rt.keyframe_insert('rotation_euler', frame=0); rt.keyframe_insert('rotation_euler', frame=T_TIRED)
    lean = (random.uniform(-0.18, 0.18), random.uniform(-0.18, 0.18), base_rot[2])
    if not is_mayor:
        rt.rotation_euler = lean; rt.keyframe_insert('rotation_euler', frame=T_MAYOR)
        rt.keyframe_insert('rotation_euler', frame=sh('cheer')[0] - 1)
        rt.rotation_euler = base_rot; rt.keyframe_insert('rotation_euler', frame=sh('cheer')[0])
    z0 = rt.location.z
    rt.keyframe_insert('location', index=2, frame=T_CHEER - 1)
    for i, f in enumerate(range(T_CHEER, sh('cheer')[1], 7 + int(ph) % 3)):
        rt.location.z = z0 + (0.45 if i % 2 == 0 else 0); rt.keyframe_insert('location', index=2, frame=f)
    rt.location.z = z0; rt.keyframe_insert('location', index=2, frame=sh('cheer')[1])
for rt, hd, ph in people: behave(rt, hd, ph)
behave(*MAYOR, is_mayor=True)

# ================================================================= SHOTS
def hero_at(name, loc, face, a, b):
    h = Hero(name, loc, face=face); vis_tree(h.root, a, b); return h

# 1 HOOK — the humming street
a, b = sh('hook'); c = cam('c_hook', 24)
campath(c, a, b, (1.2, -56, 2.6), (0, -20, 1.6), (0.8, -48, 2.3), (0, -10, 1.6), n=4)
hh = hero_at('h_hook', (-0.6, -41.5, 0), math.pi, a, b)
CAM_SWITCH.append(('c_hook', a))
# 2 HERO — the only one not humming
a, b = sh('hero'); c = cam('c_hero', 34)
h2 = hero_at('h_hero', (0.2, -36.0, 0), 0.0, a, b)
for i, f in enumerate(range(a, b, 20)): K(h2.head, 'rotation_euler', f, (0, 0, 0.35 if i % 2 else -0.35))
campath(c, a, b, (0.3, -38.4, 1.75), (0.2, -36, 1.72), (0.3, -38.0, 1.75), (0.2, -36, 1.74), n=2)
CAM_SWITCH.append(('c_hero', a))
# 3 TRIO — baker, teacher, dog
a, b = sh('trio'); f1 = vf('3', 0.33); f2 = vf('3', 0.62)
c = cam('c_baker', 34); campath(c, a, f1, (1.8, -19.5, 1.8), (4.3, -17.5, 1.6), (2.1, -19.2, 1.8), (4.3, -17.5, 1.6), n=2)
c = cam('c_teach', 28); campath(c, f1, f2, (-0.2, -31.0, 1.9), (-4.4, -34.0, 1.4), (-0.5, -31.4, 1.85), (-4.4, -34.0, 1.4), n=2)
c = cam('c_dog', 40); campath(c, f2, b, (1.2, -13.9, 0.7), (2.2, -12, 0.7), (1.35, -13.6, 0.7), (2.2, -12, 0.7), n=2)
CAM_SWITCH += [('c_baker', a), ('c_teach', f1), ('c_dog', f2)]
# 4 LAW — the square
a, b = sh('law'); c = cam('c_law', 24)
campath(c, a, b, (1.5, -6.0, 3.2), (0, 12, 2.5), (1.2, -3.5, 3.0), (0, 12, 2.5), n=2)
CAM_SWITCH.append(('c_law', a))
# 5 SIGN
a, b = sh('sign'); c = cam('c_sign', 30)
campath(c, a, b, (4.6, 5.0, 3.0), (4.5, 11, 3.1), (4.55, 6.5, 3.05), (4.5, 11, 3.1), n=3)
CAM_SWITCH.append(('c_sign', a))
# 6 MOM
a, b = sh('mom'); c = cam('c_mom', 28)
h6 = hero_at('h_mom', (-2.7, -41.3, 0), -math.pi/2, a, b)
K(mmh, 'rotation_euler', vf('6', 0.6), (0.05, 0.25, 0)); K(mmh, 'rotation_euler', vf('6', 0.75), (0.05, -0.25, 0))
campath(c, a, b, (-1.6, -44.2, 2.0), (-4.0, -41, 1.6), (-1.9, -43.8, 1.95), (-4.0, -41, 1.6), n=2)
CAM_SWITCH.append(('c_mom', a))
# 7 NIGHT — the street asleep, looking toward the wall and the hill
a, b = sh('night'); c = cam('c_night', 24)
campath(c, a, b, (0.5, 10, 2.0), (0, 60, 6), (0.3, 18, 2.2), (0, 60, 7), n=3)
CAM_SWITCH.append(('c_night', a))
# 8 BREATH — the hill over the wall
a, b = sh('breath'); c = cam('c_breath', 30)
campath(c, a, b, (1.0, 30, 2.0), (0, 60, 9), (0.8, 34, 2.1), (0, 60, 9.5), n=2)
CAM_SWITCH.append(('c_breath', a))
# 9 QUIET — morning, voices failing
a, b = sh('quiet'); c = cam('c_quiet', 24)
campath(c, a, b, (-1.5, -20, 2.4), (1, 5, 1.4), (-1.0, -15, 2.3), (1, 8, 1.4), n=2)
CAM_SWITCH.append(('c_quiet', a))
# 10 TIRED — asleep on their feet
a, b = sh('tired'); c = cam('c_tired', 26)
campath(c, a, b, (5.0, -1.5, 1.8), (-2, 9, 1.4), (4.0, 0.0, 1.8), (-2, 9, 1.4), n=2)
CAM_SWITCH.append(('c_tired', a))
# 11 MAYOR — the last one humming
a, b = sh('mayor'); c = cam('c_mayor', 28)
campath(c, a, b, (0.4, 6.5, 2.2), (0, 13.9, 2.0), (0.3, 8.5, 2.1), (0, 13.9, 2.0), n=2)
CAM_SWITCH.append(('c_mayor', a))
# 12 STOP — he stops
a, b = sh('stop'); c = cam('c_stop', 40)
campath(c, a, b, (0.1, 11.6, 2.2), (0, 13.9, 2.15), (0.1, 11.9, 2.2), (0, 13.9, 2.1), n=2)
CAM_SWITCH.append(('c_stop', a))
# 13 SILENT — high, still, the hero alone in the street
a, b = sh('silent'); c = cam('c_silent', 30)
h13 = hero_at('h_silent', (0, -14, 0), math.pi, a, b)
campath(c, a, b, (6, -30, 22), (0, -10, 0), (5, -26, 19), (0, -12, 0), n=3)
CAM_SWITCH.append(('c_silent', a))
# 14 OUTSIDE — from the wall: the hill, silent
a, b = sh('outside'); c = cam('c_outside', 28)
h14 = hero_at('h_out', (-0.5, 45.6, 3.08), math.pi, a, sh('close')[1])
campath(c, a, b, (1.2, 42.5, 4.4), (0, 60, 8), (1.0, 43.5, 4.3), (0, 60, 8.5), n=2)
CAM_SWITCH.append(('c_outside', a))
# 15 QUAKE
a, b = sh('quake'); c = cam('c_quake', 24)
camshake(c, a, b, (0.6, 36, 2.2), (0, 60, 7), amp=0.25, decay=25, every=2)
CAM_SWITCH.append(('c_quake', a))
# 16 EYE — the hill opens its eye
a, b = sh('eye'); c = cam('c_eye', 30)
fo = vf('16', 0.55)
lid(fo, 0.0); lid(fo + 24, 1.0)
for f, px in ((fo + 30, 0.0), (fo + 45, -1.2), (fo + 60, 0.0)):
    pupil.location = EYE + Vector((px, -0.55, -0.2)); pupil.keyframe_insert('location', frame=f)
campath(c, a, b, (2.0, 31, 14.5), EYE, (1.5, 35, 12.5), EYE, n=3)
h14.shock(fo + 10, 4)
CAM_SWITCH.append(('c_eye', a))
# 17 REVEAL — the crane: the town on the back of a sleeping giant
a, b = sh('reveal'); c = cam('c_reveal', 24)
campath(c, a, b, (8, 20, 12), (0, 30, 0), (150, -210, 150), (0, -10, -15), n=8)
CAM_SWITCH.append(('c_reveal', a))
# 18 LULLABY — hero on the wall facing the eye
a, b = sh('lullaby'); c = cam('c_lullaby', 26)
campath(c, a, b, (-2.4, 43.4, 5.6), EYE, (-2.1, 44.0, 5.5), EYE, n=2)
CAM_SWITCH.append(('c_lullaby', a))
# 19 WHISTLE — he whistles; the eye listens
a, b = sh('whistle'); w1 = round(lerp(a, b, 0.55))
K(h14.root, 'rotation_euler', a, (0, 0, math.pi))
K(h14.mouthO, 'scale', a, (0.001, 0.001, 0.001)); K(h14.mouthO, 'scale', vf('19', 0.95), (0.001, 0.001, 0.001))
K(h14.mouthO, 'scale', vf('19', 1.0) + 3, (0.45, 0.35, 0.55)); K(h14.mouthO, 'scale', sh('close')[1], (0.45, 0.35, 0.55))
c = cam('c_whistle', 38); campath(c, a, w1, (-0.5, 47.4, 4.8), (-0.5, 45.6, 4.8), (-0.5, 47.1, 4.8), (-0.5, 45.6, 4.8), n=2)
c = cam('c_whistle2', 30); campath(c, w1, b, (-2.5, 32.0, 14.0), EYE, (-2.0, 35.0, 12.5), EYE, n=2)
lid(w1, 1.0); lid(b, 0.75)
CAM_SWITCH += [('c_whistle', a), ('c_whistle2', w1)]
# 20 CLOSE — the eye closes
a, b = sh('close'); c = cam('c_close', 34)
lid(a + 10, 0.65); lid(b - 10, 0.0)
campath(c, a, b, (2.0, 33.0, 13.5), EYE, (1.5, 36.0, 12.0), EYE, n=2)
CAM_SWITCH.append(('c_close', a))
# 21 CHEER — the town wakes up cheering
a, b = sh('cheer'); c = cam('c_cheer', 24)
h21 = hero_at('h_cheer', (0, 2, 0), math.pi, a, b)
for i, f in enumerate(range(a + 6, b, 7)): K(h21.root, 'location', f, Vector((0, 2, 0.45 if i % 2 == 0 else 0)))
for arm in h21.arms: K(arm, 'rotation_euler', a + 6, (0, 0, 0)); K(arm, 'rotation_euler', a + 12, (0, 0, 0))
K(h21.armL, 'rotation_euler', a + 14, (0, 2.6, 0)); K(h21.armR, 'rotation_euler', a + 14, (0, -2.6, 0))
campath(c, a, b, (1.5, -5.5, 2.6), (0, 8, 1.6), (1.2, -3.5, 2.8), (0, 8, 1.6), n=2)
CAM_SWITCH.append(('c_cheer', a))
# 22 OFFICIAL — dusk, the town whistler on the wall
a, b = sh('official'); c = cam('c_official', 30)
h22 = hero_at('h_off', (0.3, 45.6, 3.08), math.pi, a, sh('bother')[1])
badge = empty('badge', (0.18, -0.18, 1.2), h22.root)
cyl('badgec', (0, 0, 0), 0.11, 0.02, C['gold'], rot=(math.pi/2, 0, 0), parent=badge)
text('WHISTLER', (0, -0.014, 0), 0.035, C['ink'], rot=FACE_NY, parent=badge)
vis_tree(badge, a, sh('bother')[1])
K(h22.mouthO, 'scale', a, (0.45, 0.35, 0.55))
campath(c, a, b, (1.7, 42.9, 4.9), (0.3, 47.5, 5.0), (1.5, 43.3, 4.9), (0.3, 47.5, 5.0), n=2)
CAM_SWITCH.append(('c_official', a))
# 23 BOTHER — close-up, thinking
a, b = sh('bother'); c = cam('c_bother', 40)
K(h22.root, 'rotation_euler', a, (0, 0, 0)); K(h22.mouthO, 'scale', a, (0.001, 0.001, 0.001))
K(h22.head, 'rotation_euler', a, (0, 0.18, 0))
campath(c, a, b, (0.3, 43.9, 4.82), (0.3, 45.6, 4.82), (0.3, 44.1, 4.82), (0.3, 45.6, 4.82), n=2)
CAM_SWITCH.append(('c_bother', a))
# 24 FINAL — very high: the giant in the field... and the ground opens an eye
a, b = sh('final'); c = cam('c_final', 24)
campath(c, a, b, (120, -260, 180), (40, -60, -30), (230, -330, 300), (250, -60, -30), n=6)
ge_open = vf('24', 1.0) + 10
K(gelid, 'scale', 0, (1, 1, 1)); K(gelid, 'scale', ge_open, (1, 1, 1)); K(gelid, 'scale', ge_open + 26, (1, 0.01, 1))
vis_tree(gelid, 0, ge_open + 27)
CAM_SWITCH.append(('c_final', a))

for name, f in CAM_SWITCH:
    m = S.timeline_markers.new(name, frame=f); m.camera = CAMS[name]
S.camera = CAMS['c_hook']
w = bpy.data.worlds.new('w'); S.world = w; w.color = (0.55, 0.78, 1.0)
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
for cc in CAMS.values(): cc.data.clip_end = 3000
if STILLS:
    for f in STILLS:
        S.frame_set(f); S.render.filepath = OUT + '%04d' % f; bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
