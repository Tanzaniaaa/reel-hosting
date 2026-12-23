"""CASE FILE #062 THE BARISAL GUNS. Render: TIMELINE=timeline.json python3 scene.py -- RES OUT FS FE [stills]"""
import os, math, random
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'core.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'cinema.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'identity.py')).read())
random.seed(62)

WOOD = mat('bg_wood', (0.3, 0.19, 0.1)); WOODD = mat('bg_woodd', (0.18, 0.11, 0.06)); BRASS = mat('bg_brass', (0.66, 0.5, 0.22))
GLASS = mat('bg_glass', (0.1, 0.13, 0.17)); WARM = mat('bg_warm', (1.0, 0.8, 0.45)); WARMH = mat('bg_warmh', (1.0, 0.72, 0.38), 0.12)
WHITE = mat('bg_white', (0.78, 0.76, 0.68)); THATCH = mat('bg_thatch', (0.36, 0.28, 0.14)); MUD = mat('bg_mud', (0.3, 0.22, 0.15))
PALM = mat('bg_palm', (0.06, 0.15, 0.09)); PALMT = mat('bg_palmt', (0.2, 0.14, 0.08)); MOONC = mat('bg_moon', (0.95, 0.95, 0.88))
RING = mat('bg_ring', (0.7, 0.8, 0.95), 0.6); RIVER = (0.03, 0.06, 0.09); GREEN = (0.08, 0.13, 0.09)

def telescope(name, loc, rot=0.0, parent=None):
    """brass telescope on a wooden tripod, aimed out to sea (-> +Y)"""
    t = empty(name, loc, parent); t.rotation_euler = (0, 0, rot)
    for k in range(3):
        a = k/3*2*math.pi + 0.5
        o = box('leg', (0.18*math.cos(a), 0.18*math.sin(a), 0.42), (0.03, 0.03, 0.9), WOODD, 0.005, t); o.rotation_euler = (-0.22*math.sin(a), 0.22*math.cos(a), 0)
    box('head', (0, 0, 0.88), (0.08, 0.08, 0.06), BRASS, 0.01, t)
    tube = empty('tube', (0, 0, 0.95), t); tube.rotation_euler = (0.12, 0, 0)
    cyl('t1', (0, 0.05, 0), 0.045, 0.5, BRASS, rot=(math.pi/2, 0, 0), parent=tube)
    cyl('t2', (0, 0.38, 0), 0.06, 0.2, BRASS, rot=(math.pi/2, 0, 0), parent=tube)
    cyl('t3', (0, -0.27, 0), 0.032, 0.18, WOODD, rot=(math.pi/2, 0, 0), parent=tube)
    cyl('lens', (0, 0.485, 0), 0.05, 0.01, GLASS, rot=(math.pi/2, 0, 0), parent=tube)
    return t

def lantern(loc, parent=None, s=1.0):
    l = empty('lant', loc, parent); l.scale = (s,)*3
    box('lbase', (0, 0, 0.02), (0.1, 0.1, 0.03), BRASS, 0.005, l); box('ltop', (0, 0, 0.19), (0.1, 0.1, 0.03), BRASS, 0.005, l)
    sphere('lflame', (0, 0, 0.1), 0.035, WARM, parent=l); sphere('lhalo', (0, 0, 0.1), 0.16, WARMH, parent=l)
    cyl('lglass', (0, 0, 0.1), 0.045, 0.14, mat('bg_lglass', (1.0, 0.85, 0.6), 0.3), parent=l)
    return l

def palm(x, y, s=1.0, seed=0):
    rnd = random.Random(seed); lean = rnd.uniform(-0.15, 0.15)
    o = cyl('ptrunk', (x, y, 2.0*s), 0.09*s, 4.0*s, PALMT, verts=8); o.rotation_euler = (lean, rnd.uniform(-0.1, 0.1), 0)
    top = (x, y - lean*2*s, 4.0*s)
    for k in range(7):
        a = k/7*2*math.pi + rnd.uniform(0, 0.4)
        f = box('frond', (top[0] + 0.7*s*math.cos(a), top[1] + 0.7*s*math.sin(a), top[2] - 0.15*s), (1.5*s, 0.28*s, 0.03), PALM, 0.01)
        f.rotation_euler = (0, 0.35, a)

def hut(x, y, rot=0.0, lit=True):
    h = empty('hut', (x, y, 0)); h.rotation_euler = (0, 0, rot)
    box('hwall', (0, 0, 0.45), (1.6, 1.1, 0.9), MUD, 0.03, h)
    for sx in (-1, 1):
        r = box('hroof', (0, sx*0.38, 1.1), (1.9, 0.9, 0.08), THATCH, 0.03, h); r.rotation_euler = (sx*0.6, 0, 0)
    box('hdoor', (0.3, -0.56, 0.35), (0.3, 0.02, 0.6), WARM if lit else WOODD, 0, h)
    return h

def boat(name, loc, rot=0.0, parent=None):
    """Bengali country boat (nouka) with a curved hull and a hooped canopy"""
    b = empty(name, loc, parent); b.rotation_euler = (0, 0, rot)
    box('bhull', (0, 0, 0.12), (2.2, 0.55, 0.22), WOODD, 0.08, b)
    for sx in (-1, 1): o = box('bprow', (sx*1.15, 0, 0.3), (0.35, 0.35, 0.12), WOODD, 0.05, b); o.rotation_euler = (0, -sx*0.6, 0)
    box('bcanopy', (-0.1, 0, 0.45), (0.9, 0.6, 0.3), THATCH, 0.12, b)
    return b

def ring(loc, a, b, r0=0.3, r1=6.0, name='ring'):
    """an expanding pressure ring on the water: the sound, made visible"""
    o = cyl(name, loc, 1.0, 0.01, RING, verts=48)
    inner = cyl(name + 'i', (loc[0], loc[1], loc[2] + 0.004), 0.88, 0.012, mat('bg_seaw', (0.03, 0.05, 0.08)), verts=48, parent=None)
    for ob in (o, inner):
        ob.scale = (r0, r0, 1); ob.keyframe_insert('scale', frame=a); ob.scale = (r1, r1, 1); ob.keyframe_insert('scale', frame=b)
    return o

def topee(p):
    """white colonial sun helmet on a person's head"""
    sphere('topee', (0, 0, 0.6), 0.33, WHITE, scale=(1.05, 1.15, 0.62), parent=p.head)
    cyl('brim', (0, 0, 0.52), 0.42, 0.02, WHITE, parent=p.head)
    for o in p.beanie_hair: o.hide_render = True

# ======================================================== COAST (x=0): verandah, telescope, empty sea, jetty
ground((0, -4), (60, 12), col=(0.1, 0.1, 0.08))
sea((0, 30), (120, 56), col=(0.03, 0.05, 0.08), waves=90, seed=7)
box('beach', (0, 2.2, -0.04), (60, 3.0, 0.08), mat('bg_sand', (0.22, 0.2, 0.15)))
# verandah deck + rail
box('deck', (0, -0.6, 0.35), (5, 3.2, 0.1), WOOD, 0.01)
for k in range(11):
    cyl('baluster', (-2.4 + k*0.48, 0.9, 0.62), 0.025, 0.45, WOODD)
box('rail', (0, 0.9, 0.86), (5, 0.08, 0.05), WOODD, 0.01)
for sx in (-2.4, 2.4): box('post', (sx, 0.9, 1.6), (0.12, 0.12, 2.5), WOODD, 0.01)
box('eave', (0, 0.2, 2.85), (5.6, 2.2, 0.08), WOODD, 0.02)
HX = Vector((0.25, 0.45, 0.4))
TEL = telescope('hero_tel', HX, rot=0.08)
lantern((HX.x - 0.7, 0.9, 0.885))
box('stool', (-1.3, 0.1, 0.62), (0.4, 0.4, 0.04), WOOD, 0.01)
for dx in (-0.16, 0.16):
    for dy in (-0.16, 0.16): box('stleg', (-1.3 + dx, 0.1 + dy, 0.5), (0.03, 0.03, 0.26), WOODD, 0)
# empty chair (pushed back) + notebook on rail
ch = empty('chair', (1.4, -0.3, 0.4)); ch.rotation_euler = (0, 0, 0.5)
box('cseat', (0, 0, 0.42), (0.45, 0.45, 0.04), WOOD, 0.01, ch); box('cback', (0, 0.22, 0.75), (0.45, 0.04, 0.6), WOOD, 0.01, ch)
for dx in (-0.2, 0.2):
    for dy in (-0.2, 0.2): box('cleg', (dx, dy, 0.2), (0.04, 0.04, 0.4), WOODD, 0, ch)
box('notebook', (0.9, 0.9, 0.9), (0.2, 0.14, 0.02), mat('bg_note', (0.3, 0.18, 0.1)), 0.004).rotation_euler = (0, 0, 0.2)
# moon, moonpath
sphere('moon', (-10, 70, 16), 2.2, MOONC); sphere('moonh', (-10, 70.5, 16), 6.0, mat('bg_moonh', (0.6, 0.7, 0.9), 0.08))
box('moonpath', (-6, 34, 0.03), (2.2, 34, 0.01), mat('bg_moonp', (0.5, 0.58, 0.72), 0.18)).rotation_euler = (0, 0, -0.12)
for k in range(10): palm(random.choice([-1, 1])*random.uniform(3.2, 9), random.uniform(-3, 1.6), random.uniform(0.7, 1.0), seed=k)
# the sound on the water: rings far out at sea (open + end)
for nm in ('open', 'end'):
    a_, b_ = sh(nm)
    for k in range(2):
        rr = ring((0.9, 9, 0.05), a_ + k*45, b_ + 60, r0=0.2, r1=4.0 + k*1.5, name=f'ring{nm}{k}')
        vis_tree(rr, a_, b_)
# jetty with two British officials (jetty shot)
JX = Vector((10, 1.2, 0))
box('jetty', (JX.x, JX.y + 3.5, 0.3), (1.4, 8, 0.1), WOOD, 0.01)
for k in range(8):
    for sx in (-0.6, 0.6): cyl('pile', (JX.x + sx, JX.y + k*1.0, 0.0), 0.06, 0.8, WOODD, verts=8)
off = []
for k, (dx, dy, fc) in enumerate([(-0.3, 5.5, math.pi + 0.25), (0.35, 5.0, math.pi - 0.3)]):
    p = person(f'off{k}', (JX.x + dx, JX.y + dy, 0.35), face=fc, top=(0.76, 0.74, 0.66), legs=(0.72, 0.7, 0.62), hair='hair_brown', skin=4, mood='alert' if k else 'worried', beard=(k == 1))
    topee(p); off.append(p)
T2 = telescope('jetty_tel', (JX.x - 0.3, JX.y + 6.1, 0.35), rot=0.05)
lantern((JX.x + 0.55, JX.y + 6.4, 0.36))
a_, b_ = sh('jetty')
for p in off: vis_tree(p.root, a_, b_)
vis_tree(T2, a_, b_)
K(off[1].head, 'rotation_euler', a_, (0, 0, 0.0)); K(off[1].head, 'rotation_euler', a_ + 70, (0, 0, -0.5))
particles('dust', (0, 3, 1), (16, 10, 3), n=120, seed=31)
low_fog((0, 10, 0), (60, 30), col=(0.35, 0.42, 0.55), alpha=0.05)
fog_cards((0, 16, 0), 60, 8, height=5, n=4, col=(0.25, 0.3, 0.42), alpha=0.07)

# ======================================================== DELTA (x=60): aerial of rivers, palms, huts, boats + river night close
DX = 60.0
ground((DX, 6), (70, 50), col=GREEN)
for k, (x0, y0, w, l, r) in enumerate([(-4, 0, 3.0, 60, 0.15), (8, 6, 2.0, 50, -0.4), (-14, 10, 1.6, 40, 0.6), (2, 18, 1.2, 40, 1.2)]):
    box('river', (DX + x0, y0, 0.01), (w, l, 0.02), mat('bg_river', RIVER)).rotation_euler = (0, 0, r)
box('riversheen', (DX - 4, 0, 0.025), (1.2, 60, 0.005), mat('bg_sheen', (0.4, 0.5, 0.65), 0.12)).rotation_euler = (0, 0, 0.15)
rnd = random.Random(5)
for k in range(70):
    x = DX + rnd.uniform(-30, 30); y = rnd.uniform(-14, 30)
    if abs((x - DX + 4) - (y)*math.tan(-0.15)) < 2.5: continue
    palm(x, y, rnd.uniform(0.5, 0.9), seed=100 + k)
for k in range(9):
    x = DX + rnd.uniform(-12, 14); y = rnd.uniform(-6, 16)
    if abs((x - DX + 4) - y*math.tan(-0.15)) < 2.5: continue
    hut(x, y, rot=rnd.uniform(0, 3), lit=(k % 2 == 0))
for k in range(4): boat(f'dboat{k}', (DX - 4 + (k*7 - 6)*math.sin(0.15)*-1, k*7 - 6, 0.0), rot=math.pi/2 + 0.15)
sphere('moon2', (DX + 12, 80, 26), 2.4, MOONC); sphere('moonh2', (DX + 12, 80.5, 26), 6.5, mat('bg_moonh', (0.6, 0.7, 0.9), 0.08))
# river at night: boatman with lantern on still water (river shot)
RB = Vector((DX - 4.3, -9, 0))
BT = boat('hero_boat', (RB.x, RB.y, 0.0), rot=math.pi/2 + 0.15)
bm = person('boatman', (RB.x + 0.05, RB.y - 0.7, 0.2), face=0.3, top=(0.75, 0.72, 0.62), legs=(0.7, 0.68, 0.6), hair='hair_black', skin=2, coat=False, mood='alert')
box('lungi', (0, 0, 0.35), (0.6, 0.36, 0.6), mat('bg_lungi', (0.2, 0.3, 0.42)), 0.04, bm.body)
lantern((RB.x - 0.25, RB.y - 1.0, 0.24), s=1.2)
box('oar', (RB.x + 0.45, RB.y - 0.9, 0.5), (0.05, 0.05, 1.6), WOODD, 0).rotation_euler = (0.5, 0.4, 0)
box('lanrefl', (RB.x - 0.25, RB.y - 1.3, 0.03), (0.25, 1.4, 0.005), mat('bg_lref', (1.0, 0.75, 0.4), 0.25))
a_, b_ = sh('river'); vis_tree(bm.root, a_, b_)
K(bm.head, 'rotation_euler', a_, (0, 0, 0.0)); K(bm.head, 'rotation_euler', a_ + 60, (0, 0, -0.45))
particles('dust', (DX, 0, 1), (30, 30, 6), n=150, seed=41)
low_fog((DX, 4, 0), (60, 40), col=(0.35, 0.42, 0.55), alpha=0.06)
fog_cards((DX, 20, 0), 60, 8, height=6, n=4, col=(0.25, 0.3, 0.42), alpha=0.08)

# ======================================================== STUDY (x=-40): witness writing by lamplight + evidence inserts on the desk
EX = -40.0
box('st_floor', (EX, 0, -0.05), (10, 10, 0.1), mat('st_fl', (0.08, 0.07, 0.06)))
box('st_wall', (EX, 2.0, 2.0), (10, 0.1, 4), mat('st_wall', (0.13, 0.11, 0.09)))
glow_window((EX - 1.6, 1.94, 1.8), (0.9, 1.2), col=(0.4, 0.5, 0.75))
box('st_desk', (EX, 0.4, 0.74), (1.8, 1.1, 0.05), mat('st_wood', (0.24, 0.16, 0.1)), 0.01)
for dx in (-0.8, 0.8):
    for dy in (-0.45, 0.45): box('st_leg', (EX + dx, 0.4 + dy, 0.37), (0.06, 0.06, 0.72), WOODD, 0)
ET = Vector((EX, 0.4, 0.77))
wit = person('witness', (EX - 0.1, 1.2, 0), face=0.0, top=(0.72, 0.7, 0.62), legs='pants_dark', hair='hair_brown', skin=4, sit=True, mood='worried', beard=True)
lantern((EX + 0.3, 0.88, 0.77), s=1.3)
beam((EX + 0.3, 0.88, 1.0), (EX + 0.1, 0.25, 0.78), r0=0.05, r1=0.5, col=(1.0, 0.82, 0.55), alpha=0.07)
box('pen', (EX + 0.1, 0.05, 0.79), (0.012, 0.16, 0.012), INKM := mat('bg_ink', (0.05, 0.05, 0.06)), 0).rotation_euler = (0, 0, 0.5)
case_doc((ET.x - 0.05, ET.y - 0.05, ET.z), ['SOUND: DULL MUFFLED BOOM', 'LIKE HEAVY CANNON', 'ABOUT TEN MILES OFF', '"NEVER NEAR,', 'ALWAYS DISTANT"', 'FROM THE SOUTHWARD,', 'THAT IS SEAWARD'],
         title='NATURE · 2 JAN 1896', rot=(0, 0, 0.03), size=(0.5, 0.46))
map_card((ET.x + 0.62, ET.y + 0.12, ET.z), 'BAY OF BENGAL', marker=(0.06, -0.1), rot=(0, 0, -0.06), size=(0.42, 0.34))
case_doc((ET.x - 0.62, ET.y + 0.1, ET.z), ['BARISAL GUNS', 'FIRST NOTED: c.1870', 'LAST HEARD: c.1950', 'SOURCE: NOT FOUND'], title='CASE 062', rot=(0, 0, 0.06), size=(0.36, 0.34), stamp='UNSOLVED')
a_, b_ = sh('witness'); vis_tree(wit.root, a_, b_)
K(wit.head, 'rotation_euler', a_, (0.25, 0, 0)); K(wit.head, 'rotation_euler', a_ + 50, (0.0, 0, 0.25))
particles('dust', (EX, 0.3, 1.2), (2.5, 1.5, 1.2), n=50, seed=51)
# world table (x=-55): two photo prints (Belgian coast, a lake) + map
WX = -55.0
box('wt_floor', (WX, 0, -0.05), (6, 6, 0.1), mat('st_fl', (0.08, 0.07, 0.06)))
box('wt_desk', (WX, 0.2, 0.74), (1.6, 1.1, 0.05), mat('st_wood', (0.24, 0.16, 0.1)), 0.01)
WT = Vector((WX, 0.2, 0.77))
p1_ = photo_print((WT.x - 0.32, WT.y + 0.12, WT.z), rot=(0, 0, 0.07), size=(0.36, 0.26), tone=(0.4, 0.38, 0.33))
box('ph_sea', (0, 0.03, 0.005), (0.34, 0.1, 0.002), mat('bg_phsea', (0.25, 0.26, 0.25)), 0, p1_)
box('ph_dune', (0, -0.07, 0.005), (0.34, 0.08, 0.002), mat('bg_phdune', (0.52, 0.47, 0.37)), 0, p1_)
text('NORTH SEA COAST', (0, -0.16, 0.004), 0.022, mat('id_type', (0.1, 0.09, 0.08)), rot=(0, 0, 0), parent=p1_, extrude=0.0005)
p2_ = photo_print((WT.x + 0.32, WT.y + 0.1, WT.z), rot=(0, 0, -0.06), size=(0.36, 0.26), tone=(0.42, 0.4, 0.35))
box('ph_lake', (0, -0.02, 0.005), (0.34, 0.12, 0.002), mat('bg_phsea', (0.25, 0.26, 0.25)), 0, p2_)
for k in range(5): sphere('ph_hill', (-0.15 + k*0.075, 0.07, 0.005), 0.05, mat('bg_phhill', (0.33, 0.31, 0.27)), scale=(1, 0.6, 0.02), parent=p2_)
text('SENECA LAKE, NY', (0, -0.16, 0.004), 0.022, mat('id_type', (0.1, 0.09, 0.08)), rot=(0, 0, 0), parent=p2_, extrude=0.0005)
case_doc((WT.x, WT.y - 0.3, WT.z), ['BELGIUM: "MISTPOEFFERS"', 'NEW YORK: "SENECA GUNS"'], title='SIMILAR BOOMS', rot=(0, 0, 0.02), size=(0.5, 0.2))
lantern((WX + 0.65, 0.55, 0.77), s=1.2)
particles('dust', (WX, 0.2, 1.2), (2, 1.5, 1), n=40, seed=52)

# ======================================================== CASE ROOM (x=-80)
R = case_room(-80)
X0 = R['x0']
inv = investigator('inv', (X0 + 1.75, 1.7, 0), face=-0.5, mood='alert')
K(inv.armL, 'rotation_euler', 0, (-1.5, 0, -0.2)); K(inv.head, 'rotation_euler', 0, (0, 0, 0.35))
c1, q1 = pin(R, 'BOOMS LIKE\nCANNON', (-0.62, 0.38), 'FACT')
c2, q2 = pin(R, '"NEVER\nNEAR"', (0.62, 0.4), 'WITNESS')
c3, q3 = pin(R, 'WAVES +\nLANDSCAPE?', (-0.45, -0.42), 'THEORY', size=(0.46, 0.34))
c4, q4 = pin(R, 'SHALLOW\nQUAKES?', (0.45, -0.42), 'THEORY', size=(0.46, 0.34))
c5, q5 = pin(R, 'BARISAL\nc.1870-1950', (0.0, 0.0), '?', size=(0.36, 0.22))
for q in (q1, q2, q3, q4): red_string(q5, q)
inv2 = investigator('inv2', (X0 + 0.95, 0.25, 0), face=0.0, mood='calm')
dkr = R['desk']
telescope('desk_tel', (dkr.x + 1.1, dkr.y - 0.2, 0), rot=0.3)
a_, b_ = sh('board1'); vis_tree(inv.root, a_, sh('board2')[1])
a_, b_ = sh('desk'); vis_tree(inv2.root, a_, b_)
K(inv2.head, 'rotation_euler', a_, (0, 0, 0.7)); K(inv2.head, 'rotation_euler', vf('f2', 0.0) + 4, (0, 0, 0.7))
K(inv2.head, 'rotation_euler', vf('f2', 0.0) + 20, (0, 0, 0.0))
set_brows(inv2, vf('f2', 0.4), 'worried')

# ======================================================== SHOTS
CT = Vector((HX.x + 0.0, HX.y + 0.1, 1.3))
SEA = Vector((1.5, 22, 0.3))
diorama_cam('c_open', *sh('open'), (HX.x + 0.2, HX.y - 1.45, 1.62), Vector((HX.x + 0.05, HX.y + 4, 0.7)), (HX.x + 0.15, HX.y - 1.2, 1.58), Vector((HX.x + 0.05, HX.y + 4, 0.7)), lens=30, focus=CT, fstop=2.4)
diorama_cam('c_delta', *sh('delta'), (DX - 2, -22, 16), (DX - 3, 6, 0), (DX - 3, -20, 14), (DX - 3.5, 6, 0), lens=28, focus=(DX - 4, 0, 0), fstop=2.8)
diorama_cam('c_jetty', *sh('jetty'), (JX.x + 1.3, JX.y + 9.6, 1.7), (JX.x, JX.y + 5.4, 1.3), (JX.x + 1.0, JX.y + 9.1, 1.65), (JX.x, JX.y + 5.4, 1.3), lens=32, focus=off[1].head, fstop=2.2)
diorama_cam('c_river', *sh('river'), (RB.x + 2.6, RB.y - 6.2, 1.6), (RB.x, RB.y - 0.5, 0.6), (RB.x + 2.2, RB.y - 5.6, 1.5), (RB.x, RB.y - 0.5, 0.6), lens=30, focus=bm.head, fstop=2.2)
diorama_cam('c_witness', *sh('witness'), (EX + 0.45, -1.3, 1.55), (EX - 0.1, 1.0, 1.05), (EX + 0.35, -1.0, 1.5), (EX - 0.1, 1.0, 1.05), lens=36, focus=wit.head, fstop=2.0)
diorama_cam('c_letter', *sh('letter'), (ET.x - 0.05, ET.y - 0.1, ET.z + 0.95), (ET.x - 0.05, ET.y - 0.04, ET.z), (ET.x - 0.05, ET.y - 0.08, ET.z + 0.82), (ET.x - 0.05, ET.y - 0.04, ET.z), lens=32, focus=(ET.x - 0.05, ET.y - 0.05, ET.z), fstop=2.8)
diorama_cam('c_mapc', *sh('mapc'), (ET.x + 0.62, ET.y + 0.05, ET.z + 0.8), (ET.x + 0.62, ET.y + 0.11, ET.z), (ET.x + 0.64, ET.y + 0.07, ET.z + 0.68), (ET.x + 0.64, ET.y + 0.11, ET.z), lens=32, focus=(ET.x + 0.62, ET.y + 0.12, ET.z), fstop=2.8)
diorama_cam('c_verandah', *sh('verandah'), (-0.4, -3.6, 1.6), (0.6, 1.0, 0.9), (0.0, -3.2, 1.5), (0.6, 1.0, 0.9), lens=30, focus=(1.0, 0.2, 0.8), fstop=2.4)
diorama_cam('c_world', *sh('world'), (WT.x, WT.y - 0.25, WT.z + 1.75), (WT.x, WT.y - 0.04, WT.z), (WT.x, WT.y - 0.2, WT.z + 1.6), (WT.x, WT.y - 0.02, WT.z), lens=30, focus=(WT.x, WT.y, WT.z), fstop=2.8)
diorama_cam('c_board1', *sh('board1'), (X0 - 0.1, -0.2, 1.75), (X0 - 0.1, 2.4, 1.65), (X0 + 0.05, 0.1, 1.72), (X0 - 0.1, 2.4, 1.6), lens=34, focus=c3, fstop=2.4)
diorama_cam('c_board2', *sh('board2'), (X0 + 0.63, 1.0, 1.42), (X0 + 0.63, 2.4, 1.42), (X0 + 0.63, 1.2, 1.42), (X0 + 0.63, 2.4, 1.42), lens=30, focus=c4, fstop=2.8)
diorama_cam('c_desk', *sh('desk'), (X0 + 0.75, -1.9, 1.5), (X0 + 0.9, 0.3, 1.72), (X0 + 0.8, -1.5, 1.5), (X0 + 0.92, 0.3, 1.76), lens=28, focus=inv2.head, fstop=2.0)
diorama_cam('c_end', *sh('end'), (HX.x + 0.15, HX.y - 1.2, 1.58), Vector((HX.x + 0.05, HX.y + 4, 0.7)), (HX.x + 0.2, HX.y - 1.45, 1.62), Vector((HX.x + 0.05, HX.y + 4, 0.7)), lens=30, focus=CT, fstop=2.4)
life_pass(punches=())
id_finish()
