"""CASE FILE #061 THE ANDREE BALLOON. Render: TIMELINE=timeline.json python3 scene.py -- RES OUT FS FE [stills]"""
import os, math, random
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'core.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'cinema.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'identity.py')).read())
random.seed(61)
FACE_NY = (math.pi/2, 0, 0)

SNOW = mat('ab_snow', (0.5, 0.54, 0.62)); SNOWD = mat('ab_snowd', (0.38, 0.42, 0.5)); ICE = mat('ab_ice', (0.5, 0.6, 0.72))
ROCK = mat('ab_rock', (0.16, 0.15, 0.16)); WOOD = mat('ab_wood', (0.32, 0.2, 0.11)); WOODD = mat('ab_woodd', (0.2, 0.12, 0.07))
BRASS = mat('ab_brass', (0.62, 0.48, 0.22)); GLASS = mat('ab_glass', (0.12, 0.14, 0.18)); FILM = mat('ab_film', (0.1, 0.08, 0.06))
SILK = mat('ab_silk', (0.6, 0.56, 0.46)); SILKD = mat('ab_silkd', (0.45, 0.41, 0.33)); NET = mat('ab_net', (0.2, 0.17, 0.12))
CANV = mat('ab_canvas', (0.5, 0.46, 0.36)); WARM = mat('ab_warm', (1.0, 0.82, 0.5)); WARMH = mat('ab_warmh', (1.0, 0.75, 0.4), 0.12)
HULL = mat('ab_hull', (0.12, 0.1, 0.1)); INK = mat('ab_ink', (0.08, 0.07, 0.07)); MOONC = mat('ab_moon', (0.95, 0.95, 0.88))

def camera_obj(name, loc, rot=0.0, s=1.0, parent=None):
    """1890s box camera: wooden box, brass lens barrel, leather strap"""
    c = empty(name, loc, parent); c.rotation_euler = (0, 0, rot); c.scale = (s,)*3
    box('cbody', (0, 0, 0.09), (0.22, 0.16, 0.17), WOODD, 0.008, c)
    box('cplate', (0, -0.081, 0.09), (0.16, 0.005, 0.13), BRASS, 0.002, c)
    cyl('clens', (0, -0.11, 0.09), 0.04, 0.06, BRASS, rot=(math.pi/2, 0, 0), parent=c)
    cyl('cglass', (0, -0.142, 0.09), 0.03, 0.006, GLASS, rot=(math.pi/2, 0, 0), parent=c)
    box('cstrap', (0, 0, 0.185), (0.16, 0.03, 0.012), mat('ab_leather', (0.25, 0.14, 0.08)), 0.004, c)
    box('cwind', (0.115, 0.02, 0.12), (0.01, 0.04, 0.04), BRASS, 0.003, c)
    return c

def film_roll(loc, rot=(0, 0, 0), parent=None):
    r = empty('roll', loc, parent); r.rotation_euler = rot
    cyl('rcore', (0, 0, 0), 0.028, 0.07, FILM, parent=r)
    for z in (-0.037, 0.037): cyl('rflange', (0, 0, z), 0.032, 0.005, BRASS, parent=r)
    box('rtail', (0.035, -0.02, 0), (0.05, 0.003, 0.055), mat('ab_paper', (0.62, 0.5, 0.32)), 0, r)
    return r

def balloon(name, loc, parent=None, s=1.0):
    """hydrogen balloon: silk envelope with net, basket below"""
    b = empty(name, loc, parent); b.scale = (s,)*3
    sphere('env', (0, 0, 2.2), 1.6, SILK, scale=(1, 1, 1.08), parent=b)
    for zz, rr in ((1.3, 1.25), (2.2, 1.61), (3.1, 1.25)):
        cyl('band', (0, 0, zz), rr, 0.05, SILKD, parent=b, verts=32)
    sphere('valve', (0, 0, 3.95), 0.18, WOODD, parent=b)
    for k in range(8):
        a = k/8*2*math.pi
        p0 = Vector((1.15*math.cos(a), 1.15*math.sin(a), 1.0)); p1 = Vector((0.3*math.cos(a), 0.3*math.sin(a), -0.2))
        d = p1 - p0; o = box('rope', (p0 + p1)/2, (0.015, 0.015, d.length), NET, 0, b); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    box('ring', (0, 0, -0.22), (0.7, 0.7, 0.04), WOODD, 0.01, b)
    box('basket', (0, 0, -0.65), (0.6, 0.6, 0.5), mat('ab_wicker', (0.4, 0.3, 0.17)), 0.04, b)
    for k in range(3):
        o = box('drag', (0.2 - k*0.2, 0.15, -1.6), (0.012, 0.012, 1.6), NET, 0, b); o.rotation_euler = (0.15, 0.1*k, 0)
    return b

def sledge(name, loc, rot=0.0, parent=None, load=True):
    s = empty(name, loc, parent); s.rotation_euler = (0, 0, rot)
    for sx in (-1, 1): box('runner', (sx*0.22, 0, 0.04), (0.04, 1.6, 0.04), WOODD, 0.01, s)
    box('deck', (0, 0, 0.14), (0.52, 1.4, 0.04), WOOD, 0.01, s)
    if load:
        box('load', (0, 0.05, 0.3), (0.46, 1.1, 0.28), CANV, 0.05, s)
        box('boat', (0, 0.05, 0.5), (0.36, 1.0, 0.14), mat('ab_boat', (0.3, 0.32, 0.3)), 0.05, s)
    return s

def snow_rock(loc, r, seed):
    rnd = random.Random(seed)
    sphere('srock', loc, r, ROCK, scale=(1.3, 1.0, 0.7))
    sphere('scap', (loc[0], loc[1], loc[2] + r*0.45), r*0.9, SNOW, scale=(1.3, 1.0, 0.35))

# ======================================================== KVITOYA (x=0): the camp, the camera on a rock, the 1930 ship
ground((0, 4), (60, 30), col=(0.36, 0.4, 0.48))
for k in range(30):
    a = random.uniform(-25, 25); b = random.uniform(-2, 14)
    if abs(a) < 3 and b < 3: continue
    sphere('drift', (a, b, -0.15), random.uniform(0.6, 1.8), SNOWD if k % 3 else SNOW, scale=(2.2, 1.4, 0.35))
sea((0, 26), (90, 22), col=(0.03, 0.05, 0.09), waves=70, seed=6)
for k in range(16):
    box('floe', (random.uniform(-30, 30), random.uniform(18, 34), 0.03), (random.uniform(1, 4), random.uniform(0.6, 2), 0.12), ICE, 0.05).rotation_euler = (0, 0, random.uniform(0, 3))
hills((0, 10), (30, 3), n=7, col=(0.42, 0.46, 0.55), h=(2, 4), seed=12)
# hero: camera + film rolls on a flat rock (frame 1)
box('hrock', (0, 0.3, 0.32), (0.9, 0.7, 0.64), ROCK, 0.08)
sphere('hrocks', (0, 0.3, 0.66), 0.48, SNOW, scale=(1.0, 0.8, 0.12))
HX = Vector((0, 0.3, 0.68))
CAM = camera_obj('hero_cam', (HX.x - 0.08, HX.y, HX.z), rot=0.35)
film_roll((HX.x + 0.2, HX.y - 0.12, HX.z + 0.035), rot=(math.pi/2, 0, 0.4))
film_roll((HX.x + 0.27, HX.y + 0.05, HX.z + 0.035), rot=(math.pi/2, 0, 1.3))
film_roll((HX.x + 0.12, HX.y + 0.14, HX.z + 0.03), rot=(0, 0, 0))
for k in range(14): sphere('snowcrumb', (HX.x + random.uniform(-0.4, 0.4), HX.y + random.uniform(-0.3, 0.3), HX.z), random.uniform(0.01, 0.03), SNOW)
snow_rock((-1.4, 1.2, 0.2), 0.5, 1); snow_rock((1.6, 1.8, 0.2), 0.7, 2); snow_rock((-0.6, -1.4, 0.05), 0.3, 3)
# camp behind: tent (empty), sledge, rocks wall
TP = Vector((-3.2, 4.2, 0))
tent = empty('tent', TP)
for sx in (-1, 1):
    o = box('tentw', (sx*0.5, 0, 0.55), (0.06, 1.9, 1.3), CANV, 0.01, tent); o.rotation_euler = (0, sx*0.62, 0)
box('tentend', (0, -0.95, 0.4), (0.8, 0.03, 0.75), mat('ab_canvasd', (0.4, 0.36, 0.28)), 0, tent)
sphere('tentglow', (TP.x, TP.y - 0.6, 0.5), 0.7, WARMH)
sledge('camp_sledge', (TP.x + 1.7, TP.y - 0.6, 0), rot=0.6)
for k in range(9): box('wallstone', (TP.x - 1.2 + k*0.35, TP.y + 1.3, 0.15), (0.32, 0.3, 0.3), ROCK, 0.06)
cyl('primus', (TP.x + 0.9, TP.y - 1.3, 0.1), 0.08, 0.18, BRASS)
# moon + sky
sphere('moon', (-8, 60, 18), 2.0, MOONC); sphere('moonh', (-8, 60.5, 18), 5.0, mat('ab_moonh', (0.6, 0.7, 0.9), 0.08))
box('moonpath', (-5, 30, 0.04), (2.0, 16, 0.01), mat('ab_moonp', (0.55, 0.62, 0.75), 0.2)).rotation_euler = (0, 0, -0.15)
# 1930 ship offshore + two searchers with a lantern (visible only in 'found')
SH_ = Vector((1.5, 15, 0))
ship = empty('ship', SH_)
box('hull', (0, 0, 0.5), (6, 1.4, 1.0), HULL, 0.2, ship); box('deckh', (0.6, 0, 1.3), (1.6, 1.0, 0.7), mat('ab_cabin', (0.35, 0.3, 0.25)), 0.04, ship)
for k in range(3): box('swin', (0.1 + k*0.45, -0.52, 1.35), (0.22, 0.02, 0.18), WARM, 0, ship)
for mx in (-1.8, 1.9): cyl('mast', (mx, 0, 3.0), 0.06, 4.2, WOODD, parent=ship)
cyl('funnel', (0.6, 0, 2.0), 0.18, 0.8, mat('ab_funnel', (0.15, 0.13, 0.12)), parent=ship)
searchers = []
for k, (px, py, fc) in enumerate([(TP.x + 1.6, TP.y - 1.9, 0.5), (TP.x + 2.5, TP.y - 1.4, 0.2)]):
    p = person(f'srch{k}', (px, py, 0), face=fc, top=(0.22, 0.2, 0.18), legs='pants_dark', hair='hair_brown', skin=0, hat='cap' if k else 'woolhat', mood='worried')
    searchers.append(p)
sl = empty('slantern', (TP.x + 2.0 + 0.45, TP.y - 0.9 + 0.0, 1.0), searchers[0].body)
sl.location = (0.45, -0.2, 0.75)
sphere('slb', (0, 0, 0), 0.06, WARM, parent=sl); sphere('slh', (0, 0, 0), 0.16, WARMH, parent=sl)
a_, b_ = sh('found')
for p in searchers: vis_tree(p.root, a_, b_)
vis_tree(ship, a_, b_)
# the find report + a closed diary next to the camera (insert)
DR = Vector((0.9, -0.55, 0.02))
box('dslab', (DR.x, DR.y, 0.01), (0.9, 0.8, 0.02), SNOW)
case_doc((DR.x + 0.1, DR.y, 0.03), ['PLACE: KVITOYA (WHITE ISLAND)', 'FOUND: 6 AUGUST 1930', 'BY: BRATVAAG EXPEDITION', 'DIARIES: WATER-DAMAGED', 'FILM: 5 ROLLS', 'CAUSE OF DEATH: UNKNOWN'],
         title='FIND REPORT', rot=(0, 0, 0.05), stamp='UNSOLVED', size=(0.48, 0.42))
bk = empty('diary', (DR.x - 0.3, DR.y + 0.12, 0.03)); bk.rotation_euler = (0, 0, -0.3)
box('dcover', (0, 0, 0.02), (0.16, 0.22, 0.04), mat('ab_cover', (0.22, 0.12, 0.08)), 0.008, bk)
box('dpages', (0.005, 0, 0.02), (0.15, 0.21, 0.03), mat('ab_pages', (0.7, 0.64, 0.5)), 0, bk)
film_roll((DR.x - 0.28, DR.y - 0.12, 0.065), rot=(math.pi/2, 0, 0.9))
particles('snow', (0, 2, 0), (12, 10, 4), n=160, seed=31)
low_fog((0, 8, 0), (50, 24), col=(0.42, 0.48, 0.6), alpha=0.05)
fog_cards((0, 12, 0), 40, 6, height=5, n=4, col=(0.3, 0.36, 0.48), alpha=0.07)
# arrival: three tiny men + sledge walking onto the island (island shot only)
arr = []
for k in range(3):
    p = person(f'arr{k}', (-7 + k*0.9, 9 - k*0.4, 0), face=0.4, top=(0.28, 0.25, 0.22), legs='pants_dark', hair='hair_brown', hat='woolhat', mood='calm')
    arr.append(p)
a_, b_ = sh('island')
for k, p in enumerate(arr):
    p.walk(a_, b_, (-7 + k*0.9, 9.5 - k*0.4, 0), (-5.8 + k*0.9, 7.6 - k*0.4, 0))
    vis_tree(p.root, a_, b_)
s_arr = sledge('arr_sledge', (-6.5, 10.6, 0), rot=0.5); K(s_arr, 'location', a_, (-6.5, 10.6, 0)); K(s_arr, 'location', b_, (-5.4, 8.9, 0)); vis_tree(s_arr, a_, b_)

# ======================================================== PACK ICE (x=60): flight, crash, march
IX = 60.0
ground((IX, 6), (80, 50), col=(0.36, 0.41, 0.5))
for k in range(40):
    box('ridge', (IX + random.uniform(-30, 30), random.uniform(-10, 30), 0.0), (random.uniform(1.5, 5), random.uniform(0.3, 0.8), random.uniform(0.3, 0.8)), SNOWD if k % 2 else ICE, 0.1).rotation_euler = (0.2, 0.1, random.uniform(0, 3))
for k in range(10):
    box('lead', (IX + random.uniform(-30, 30), random.uniform(5, 30), 0.01), (random.uniform(3, 9), random.uniform(0.3, 1.0), 0.02), mat('ab_lead', (0.03, 0.05, 0.09)), 0).rotation_euler = (0, 0, random.uniform(0, 3))
sphere('moon3', (IX + 10, 70, 22), 2.2, MOONC); sphere('moonh3', (IX + 10, 70.5, 22), 6.0, mat('ab_moonh', (0.6, 0.7, 0.9), 0.08))
# flying balloon
FB = balloon('fly', (IX - 4, 6, 7.0))
a_, b_ = sh('flight')
K(FB, 'location', a_, (IX - 4.6, 6, 7.0)); K(FB, 'location', b_, (IX - 3.2, 6.4, 6.6)); vis_tree(FB, a_, b_)
fog_cards((IX - 4, 14, 3), 30, 6, height=6, n=5, col=(0.45, 0.5, 0.62), alpha=0.06)
# crashed balloon: flattened envelope on the ice, tipped basket, three men
CX = Vector((IX + 6, 2, 0))
cb = empty('crash', CX)
sphere('cenv', (0.9, 1.2, 0.3), 1.5, SILK, scale=(1.4, 1.0, 0.25), parent=cb)
for k in range(5): box('cfold', (0.9 + random.uniform(-1.2, 1.2), 1.2 + random.uniform(-0.8, 0.8), 0.6), (0.05, 1.6, 0.12), SILKD, 0.02, cb).rotation_euler = (0, 0, random.uniform(0, 3))
o = box('cbasket', (-0.9, 0.2, 0.25), (0.6, 0.6, 0.5), mat('ab_wicker', (0.4, 0.3, 0.17)), 0.04, cb); o.rotation_euler = (0.5, 0, 0.3)
box('cring', (-0.4, 0.5, 0.15), (0.7, 0.7, 0.04), WOODD, 0.01, cb).rotation_euler = (0.3, 0.2, 0.2)
sledge('crash_sledge', (CX.x - 1.6, CX.y - 0.6, 0), rot=0.3, load=False)
for k in range(6): box('crate', (CX.x - 2.2 + k*0.25, CX.y - 1.3 + (k % 2)*0.2, 0.12), (0.22, 0.18, 0.22), WOOD, 0.01)
crew = []
for k, (dx, dy, fc, hat) in enumerate([(-0.4, -1.2, 0.3, 'woolhat'), (0.5, -1.0, -0.2, 'cap'), (1.4, -1.3, -0.6, 'woolhat')]):
    p = person(f'crew{k}', (CX.x + dx, CX.y + dy, 0), face=fc, top=[(0.45, 0.2, 0.15), (0.22, 0.3, 0.45), (0.38, 0.3, 0.18)][k], legs='pants_dark', hair='hair_brown', skin=0, hat=hat, mood='worried', beard=(k == 0))
    crew.append(p)
a_, b_ = sh('crash')
for p in crew: vis_tree(p.root, a_, b_)
K(crew[1].head, 'rotation_euler', a_, (0.1, 0, 0.5)); K(crew[1].head, 'rotation_euler', a_ + 60, (0.1, 0, 0.0))
vis_tree(cb, a_, sh('photos')[0] if False else b_)
# march: three men hauling sledges across ridges
MX = Vector((IX - 6, -2, 0))
march = []
a_, b_ = sh('march')
for k in range(3):
    p0 = (MX.x - 2 + k*1.7, MX.y + k*0.4, 0); p1 = (MX.x - 1.2 + k*1.7, MX.y + k*0.4, 0)
    p = person(f'mar{k}', p0, face=-math.pi/2, top=[(0.45, 0.2, 0.15), (0.22, 0.3, 0.45), (0.38, 0.3, 0.18)][k], legs='pants_dark', hair='hair_brown', hat='woolhat', mood='worried')
    p.walk(a_, b_, p0, p1, step=10, swing=0.4)
    vis_tree(p.root, a_, b_)
    s = sledge(f'msl{k}', (p0[0] - 1.1, p0[1], 0), rot=math.pi/2)
    K(s, 'location', a_, (p0[0] - 1.1, p0[1], 0)); K(s, 'location', b_, (p1[0] - 1.1, p1[1], 0)); vis_tree(s, a_, b_)
particles('snow', (IX, 2, 0), (30, 20, 8), n=180, seed=41)
low_fog((IX, 6, 0), (60, 40), col=(0.42, 0.48, 0.6), alpha=0.05)
fog_cards((IX, 16, 0), 60, 8, height=6, n=4, col=(0.3, 0.36, 0.48), alpha=0.07)

# ======================================================== EVIDENCE TABLE (x=-40): three photo prints + map
EX = -40.0
box('et_floor', (EX, 0, -0.05), (10, 10, 0.1), mat('et_fl', (0.08, 0.07, 0.07)))
box('et_desk', (EX, 0.2, 0.74), (1.6, 1.1, 0.05), mat('et_wood', (0.24, 0.16, 0.1)), 0.01)
ET = Vector((EX, 0.2, 0.77))
def tiny_scene(ph, kind):
    if kind == 'wreck':
        sphere('pt_env', (0.03, 0.02, 0.012), 0.06, mat('ab_silkp', (0.75, 0.66, 0.5)), scale=(1.5, 1.0, 0.25), parent=ph)
        box('pt_bas', (-0.07, -0.02, 0.014), (0.03, 0.03, 0.025), mat('ab_pdk', (0.2, 0.15, 0.1)), 0, ph)
        for k in range(3): box('pt_man', (-0.02 + k*0.03, -0.06, 0.016), (0.008, 0.008, 0.028), mat('ab_pdk', (0.2, 0.15, 0.1)), 0, ph)
    elif kind == 'camp':
        o = box('pt_tent', (0, 0.01, 0.014), (0.07, 0.05, 0.03), mat('ab_ppale', (0.7, 0.6, 0.45)), 0.004, ph)
        for k in range(2): box('pt_man', (-0.07 + k*0.11, -0.04, 0.016), (0.008, 0.008, 0.028), mat('ab_pdk', (0.2, 0.15, 0.1)), 0, ph)
    else:
        for k in range(3):
            box('pt_sl', (-0.08 + k*0.06, -0.01, 0.01), (0.04, 0.012, 0.01), mat('ab_pdk', (0.2, 0.15, 0.1)), 0, ph)
            box('pt_man', (-0.05 + k*0.06, -0.01, 0.016), (0.008, 0.008, 0.028), mat('ab_pdk', (0.2, 0.15, 0.1)), 0, ph)
for k, (dx, dy, r, kind) in enumerate([(-0.45, 0.18, 0.08, 'wreck'), (-0.05, 0.22, -0.05, 'camp'), (0.35, 0.12, 0.06, 'march')]):
    ph = photo_print((ET.x + dx, ET.y + dy, ET.z), rot=(0, 0, r), size=(0.3, 0.22), tone=(0.42, 0.36, 0.27))
    tiny_scene(ph, kind)
map_card((ET.x - 0.2, ET.y - 0.25, ET.z), 'KVITOYA (WHITE ISLAND)', marker=(0.12, 0.06), rot=(0, 0, 0.04), size=(0.55, 0.36))
case_doc((ET.x + 0.42, ET.y - 0.27, ET.z), ['LAUNCH: 11 JULY 1897', 'BALLOON: ORNEN (EAGLE)', 'DOWN ON ICE: 14 JULY', 'CREW: 3'], title='EXPEDITION', rot=(0, 0, -0.05), size=(0.42, 0.34))
camera_obj('et_cam', (ET.x + 0.6, ET.y + 0.3, ET.z), rot=-0.5, s=0.8)
box('et_lamp', (EX + 1.2, 0.25, 1.7), (0.25, 0.12, 0.06), mat('et_dark', (0.06, 0.06, 0.07)), 0.02)
box('et_bulb', (EX + 1.2, 0.25, 1.66), (0.2, 0.08, 0.02), WARM)
beam((EX + 1.2, 0.25, 1.65), (EX + 0.3, 0.2, 0.78), r0=0.1, r1=0.7, col=(1.0, 0.85, 0.6), alpha=0.08)
particles('dust', (EX, 0.2, 1.2), (2, 1.5, 1), n=40, seed=51)

# ======================================================== CASE ROOM (x=-80)
R = case_room(-80)
X0 = R['x0']
inv = investigator('inv', (X0 + 1.75, 1.7, 0), face=-0.5, mood='alert')
K(inv.armL, 'rotation_euler', 0, (-1.5, 0, -0.2)); K(inv.head, 'rotation_euler', 0, (0, 0, 0.35))
c1, p1 = pin(R, '65 HOURS\nIN THE AIR', (-0.62, 0.38), 'FACT')
c2, p2 = pin(R, 'WHITE ISLAND\nOCT 1897', (0.62, 0.4), 'FACT')
c3, p3 = pin(R, 'COLD AND\nEXHAUSTION?', (-0.45, -0.42), 'THEORY', size=(0.46, 0.34))
c4, p4 = pin(R, 'PARASITE IN\nBEAR MEAT?', (0.45, -0.42), 'THEORY', size=(0.46, 0.34))
c5, p5 = pin(R, 'ANDREE\n1897', (0.0, 0.0), '?', size=(0.36, 0.22))
for p in (p1, p2, p3, p4): red_string(p5, p)
inv2 = investigator('inv2', (X0 + 0.95, 0.25, 0), face=0.0, mood='calm')
dkr = R['desk']
camera_obj('desk_cam', (dkr.x + 0.35, dkr.y - 0.2, dkr.z + 0.01), rot=0.4, s=0.9)
film_roll((dkr.x + 0.6, dkr.y - 0.25, dkr.z + 0.04), rot=(math.pi/2, 0, 0.3))
a_, b_ = sh('board1'); vis_tree(inv.root, a_, sh('board2')[1])
a_, b_ = sh('desk'); vis_tree(inv2.root, a_, b_)
K(inv2.head, 'rotation_euler', a_, (0, 0, 0.7)); K(inv2.head, 'rotation_euler', vf('f2', 0.0) + 4, (0, 0, 0.7))
K(inv2.head, 'rotation_euler', vf('f2', 0.0) + 20, (0, 0, 0.0))
set_brows(inv2, vf('f2', 0.4), 'worried')

# ======================================================== SHOTS
CT = HX + Vector((0.05, 0, 0.06))
diorama_cam('c_open', *sh('open'), (0.15, -1.05, 1.05), CT, (0.1, -0.85, 0.98), CT, lens=40, focus=CT, fstop=2.2)
diorama_cam('c_flight', *sh('flight'), (IX - 7, -3.5, 4.5), (IX - 4, 6, 7.0), (IX - 6.2, -3.0, 4.8), (IX - 3.4, 6.4, 6.8), lens=26, focus=FB, fstop=2.8)
diorama_cam('c_crash', *sh('crash'), (CX.x - 1.0, CX.y - 8.0, 2.6), (CX.x + 0.3, CX.y + 0.3, 0.9), (CX.x - 0.6, CX.y - 7.2, 2.4), (CX.x + 0.4, CX.y + 0.3, 0.9), lens=32, focus=crew[1].head, fstop=2.2)
diorama_cam('c_photos', *sh('photos'), (ET.x - 0.06, ET.y - 0.02, ET.z + 1.55), (ET.x - 0.06, ET.y + 0.06, ET.z), (ET.x + 0.04, ET.y - 0.0, ET.z + 1.4), (ET.x + 0.04, ET.y + 0.06, ET.z), lens=30, focus=(ET.x, ET.y + 0.15, ET.z), fstop=2.8)
diorama_cam('c_march', *sh('march'), (MX.x + 0.2, MX.y - 11, 1.6), (MX.x + 0.6, MX.y + 1, 1.0), (MX.x + 0.8, MX.y - 10, 1.6), (MX.x + 1.0, MX.y + 1, 1.0), lens=35, focus=(MX.x + 0.5, MX.y + 0.4, 1.0), fstop=2.4)
diorama_cam('c_island', *sh('island'), (-2, -14, 9), (-4, 6, 0.5), (-2.5, -12, 8), (-4.5, 6, 0.5), lens=30, focus=(-5, 8, 0.5), fstop=2.8)
diorama_cam('c_diary', *sh('diary'), (DR.x - 0.05, DR.y - 0.15, 1.05), (DR.x - 0.05, DR.y - 0.03, 0.03), (DR.x, DR.y - 0.12, 0.92), (DR.x, DR.y - 0.02, 0.03), lens=30, focus=(DR.x, DR.y, 0.03), fstop=2.6)
diorama_cam('c_found', *sh('found'), (TP.x - 0.8, TP.y - 7.0, 1.8), (TP.x + 3.0, TP.y + 3, 1.3), (TP.x - 0.4, TP.y - 6.4, 1.8), (TP.x + 3.0, TP.y + 3, 1.3), lens=30, focus=searchers[0].head, fstop=2.2)
diorama_cam('c_board1', *sh('board1'), (X0 - 0.1, -0.2, 1.75), (X0 - 0.1, 2.4, 1.65), (X0 + 0.05, 0.1, 1.72), (X0 - 0.1, 2.4, 1.6), lens=34, focus=c3, fstop=2.4)
diorama_cam('c_board2', *sh('board2'), (X0 + 0.63, 1.0, 1.42), (X0 + 0.63, 2.4, 1.42), (X0 + 0.63, 1.2, 1.42), (X0 + 0.63, 2.4, 1.42), lens=30, focus=c4, fstop=2.8)
diorama_cam('c_camp', *sh('camp'), (TP.x + 0.2, TP.y - 7.0, 1.7), (TP.x + 0.6, TP.y, 0.4), (TP.x + 0.4, TP.y - 6.2, 1.6), (TP.x + 0.6, TP.y, 0.4), lens=32, focus=(TP.x, TP.y - 0.9, 0.5), fstop=2.2)
diorama_cam('c_desk', *sh('desk'), (X0 + 0.75, -1.9, 1.5), (X0 + 0.9, 0.3, 1.72), (X0 + 0.8, -1.5, 1.5), (X0 + 0.92, 0.3, 1.76), lens=28, focus=inv2.head, fstop=2.0)
diorama_cam('c_end', *sh('end'), (0.1, -0.9, 1.0), CT, (0.15, -1.05, 1.05), CT, lens=40, focus=CT, fstop=2.2)
life_pass(punches=())
id_finish()
