"""CASE FILE #060 THE ISHANGO BONE. Render: TIMELINE=timeline.json python3 scene.py -- RES OUT FS FE [stills]"""
import os, math, random
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'core.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'cinema.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'identity.py')).read())
random.seed(60)
FACE_NY = (math.pi/2, 0, 0)

BONE = mat('ib_bone', (0.42, 0.3, 0.19)); BONED = mat('ib_boned', (0.3, 0.2, 0.12))
NOTCH = mat('ib_notch', (0.07, 0.045, 0.03)); QUARTZ = mat('ib_qz', (0.85, 0.88, 0.9), 0.75)
AMBER = mat('ib_amber', (1.0, 0.72, 0.25)); AMBERH = mat('ib_amberh', (1.0, 0.7, 0.3), 0.25)
VEL = mat('ib_velvet', (0.22, 0.05, 0.06)); BRASS = mat('ib_brass', (0.6, 0.48, 0.22))
STONE = mat('ib_stone', (0.2, 0.19, 0.2)); INK = mat('ib_ink', (0.08, 0.07, 0.07))
FIRE = mat('ib_fire', (1.0, 0.55, 0.15)); FIREH = mat('ib_fireh', (1.0, 0.5, 0.15), 0.1); FIREC = mat('ib_firec', (1.0, 0.9, 0.5))

G = [11, 13, 17, 19]; M = [3, 6, 4, 8, 10, 5, 5, 7]; D = [11, 21, 19, 9]
def make_bone(name, loc, L=0.62, r=0.042, rot=(0, 0, 0), parent=None, notches=True, labels=False):
    """the Ishango bone: a slightly curved shaft along x, quartz chip at +x, three rows of notches on the -y face"""
    B = empty(name, loc, parent); B.rotation_euler = rot
    n = 14
    for k in range(n):
        u = k/(n - 1); x = (u - 0.5)*L; z = 0.035*math.sin(u*math.pi)
        rr = r*(1.0 + 0.25*abs(u - 0.5)*2)
        sphere('bseg', (x, 0, z), rr, BONE if k % 3 else BONED, scale=(1.4, 1.0, 1.0), parent=B)
    sphere('bknob', (-L/2 - 0.03, 0, 0), r*1.45, BONED, scale=(1.0, 1.0, 1.1), parent=B)
    q = empty('qz', (L/2 + 0.045, 0, 0.01), B)
    for k, (dx, dz, s) in enumerate([(0, 0, 0.05), (0.03, 0.02, 0.035), (0.01, -0.025, 0.03)]):
        o = box('quartz', (dx, 0, dz), (s, s*0.8, s*1.2), QUARTZ, 0.004, q); o.rotation_euler = (0.4*k, 0.6 + 0.5*k, 0.3*k)
    groups = {}
    if notches:
        for row, (zz, cols) in enumerate([(0.026, G), (0.0, M), (-0.026, D)]):
            tot = sum(cols); gap = 0.016; span = L*0.82
            sp = (span - gap*(len(cols) - 1))/tot
            x = -span/2; gl = []
            for g in cols:
                x0 = x
                for i in range(g):
                    zc = zz + 0.035*math.sin(((x + L/2)/L)*math.pi)
                    yy = -math.sqrt(max(r*r - zz*zz, 0.0001))*1.08
                    box('notch', (x + sp*0.5, yy, zc), (sp*0.45, 0.01, 0.014), NOTCH, 0, B)
                    x += sp
                gl.append(((x0 + x)/2, zz + 0.035*math.sin((((x0 + x)/2 + L/2)/L)*math.pi), g))
                x += gap
            groups[row] = gl
    return B, groups

# ======================================================== MUSEUM VAULT (x=0): the bone on a velvet stand
box('mv_floor', (0, 0, -0.05), (14, 14, 0.1), mat('mv_fl', (0.09, 0.085, 0.09)))
box('mv_back', (0, 3.0, 2.0), (14, 0.2, 4), mat('mv_wall', (0.12, 0.12, 0.14)))
box('mv_left', (-3.5, 0, 2.0), (0.2, 14, 4), mat('mv_wall', (0.12, 0.12, 0.14)))
box('plinth', (0, 0.3, 0.45), (0.9, 0.7, 0.9), STONE, 0.02)
box('vel', (0, 0.3, 0.915), (0.86, 0.66, 0.03), VEL, 0.01)
box('stand', (0, 0.32, 0.96), (0.5, 0.06, 0.06), BRASS, 0.01)
BX = Vector((0, 0.3, 1.03))
HERO, HG = make_bone('hero', BX, rot=(math.radians(-22), 0, 0))
box('plaque', (0, -0.06, 0.82), (0.5, 0.02, 0.1), BRASS, 0.005)
text('ISHANGO · c. 20,000 YRS', (0, -0.075, 0.82), 0.03, INK, rot=FACE_NY, extrude=0.001)
# glowing group counts (pairs on M, primes on G)
def count_label(txt, x, z, f0, big=0.032, col=AMBER):
    t = text(txt, (x, -0.07, z), big, col, rot=FACE_NY, parent=HERO, extrude=0.001)
    K(t, 'scale', 0, (0.001,)*3); K(t, 'scale', f0 - 1, (0.001,)*3); K(t, 'scale', f0 + 6, (1,)*3)
    return t
for k, (x, z, g) in enumerate(HG[1]):
    if k < 6: count_label(str(g), x, z - 0.012, vf('e2', 0.18 + 0.12*k), 0.022)
for k, (x, z, g) in enumerate(HG[0]):
    count_label(str(g), x, z + 0.06, vf('p1', 0.08 + 0.1*k), 0.034)
    hl = box('hl', (x, -0.052, z), (0.1, 0.004, 0.02), AMBERH, 0, HERO)
    K(hl, 'scale', 0, (0.001,)*3); K(hl, 'scale', vf('p1', 0.08 + 0.1*k), (0.001,)*3); K(hl, 'scale', vf('p1', 0.08 + 0.1*k) + 6, (1,)*3)
# shelves of drawers + a spotlight
for i in range(4):
    for j in range(5):
        box('drawer', (-2.2 + i*0.62, 2.82, 0.4 + j*0.45), (0.56, 0.2, 0.4), mat('mv_dr', (0.2, 0.17, 0.14)), 0.01)
        box('dlabel', (-2.2 + i*0.62, 2.71, 0.45 + j*0.45), (0.14, 0.01, 0.06), mat('mv_lab', (0.75, 0.72, 0.62)))
box('spot', (0, 0.3, 2.4), (0.2, 0.2, 0.15), mat('mv_dark', (0.06, 0.06, 0.07)), 0.02)
sphere('spotb', (0, 0.3, 2.32), 0.06, mat('mv_warm', (1.0, 0.88, 0.62)))
beam((0, 0.45, 2.3), (0, 0.45, 0.95), r0=0.05, r1=0.3, col=(1.0, 0.88, 0.62), alpha=0.035)
glow_window((1.6, 2.88, 2.4), (1.2, 0.7), col=(0.3, 0.38, 0.7))
particles('dust', (0, 0.9, 1.5), (3, 1.2, 2), n=50, seed=11)
fog_cards((0, 2.3, 0), 9, 0.8, height=3.5, n=4, col=(0.15, 0.17, 0.25), alpha=0.07)
# evidence table: map + document (x=+3)
box('mt', (3.2, 0.2, 0.74), (1.4, 1.0, 0.05), mat('mv_desk', (0.3, 0.27, 0.24)), 0.01)
for sx in (-1, 1): box('mtleg', (3.2 + sx*0.6, 0.2, 0.37), (0.05, 0.9, 0.74), mat('mv_metal', (0.3, 0.3, 0.32)))
MP = map_card((2.95, 0.2, 0.775), 'ISHANGO · LAKE EDWARD, CONGO', marker=(0.04, 0.02), rot=(0, 0, 0.04), size=(0.6, 0.44))
DK = Vector((3.55, 0.15, 0.775))
case_doc((DK.x, DK.y, DK.z), ['OBJECT: BONE TOOL, 10 CM', 'NOTCHES: 168', 'LEFT:  11 13 17 19 = 60', 'MIDDLE: 3 6 4 8 10 5 5 7 = 48', 'RIGHT: 11 21 19 9 = 60', 'FOUND: 1950, ISHANGO', 'PURPOSE: UNKNOWN'],
         title='CATALOGUE CARD', rot=(0, 0, -0.06), stamp='UNEXPLAINED', size=(0.5, 0.56))
box('mt_lamp', (3.2, 0.25, 1.7), (0.25, 0.12, 0.06), mat('mv_dark', (0.06, 0.06, 0.07)), 0.02)
box('mt_bulb', (3.2, 0.25, 1.66), (0.2, 0.08, 0.02), mat('mv_warm', (1.0, 0.88, 0.62)))
beam((3.2, 0.25, 1.65), (3.2, 0.2, 0.78), r0=0.1, r1=0.6, col=(1.0, 0.85, 0.6), alpha=0.08)

# ======================================================== THE 1950 DIG (x=40): lakeshore trench, tent, lantern
SX = 40.0
ground((SX, 0), (30, 20), col=(0.16, 0.13, 0.1))
sea((SX, 16), (60, 14), col=(0.04, 0.07, 0.1), waves=60, seed=7)
hills((SX, 30), (40, 6), n=10, col=(0.1, 0.12, 0.14), h=(3, 9), seed=4)
for k in range(4): box('trench', (SX - 0.4 + k*0.02, 1.2, -0.02 - k*0.05), (2.6 - k*0.3, 1.4 - k*0.2, 0.02), mat(f'soil{k}', (0.2 - k*0.03, 0.15 - k*0.025, 0.1 - k*0.015)))
for k in range(6): box('peg', (SX - 1.6 + k*0.65, 0.48, 0.12), (0.03, 0.03, 0.25), mat('peg', (0.5, 0.4, 0.25)))
box('string', (SX, 0.48, 0.22), (3.3, 0.006, 0.006), mat('strw', (0.8, 0.78, 0.7)))
tent = empty('tent', (SX + 2.6, 2.5, 0))
for sx in (-1, 1):
    o = box('tentw', (sx*0.55, 0, 0.6), (0.06, 1.8, 1.4), mat('tentc', (0.42, 0.4, 0.3)), 0.01, tent); o.rotation_euler = (0, sx*0.6, 0)
sphere('tentglow', (SX + 2.6, 1.6, 0.5), 0.6, mat('tentg', (1.0, 0.75, 0.4), 0.12))
geo = person('geologist', (SX - 0.3, 0.1, 0), face=0.2, top='coat_cream', legs='pants_brown', hair='hair_brown', skin=0, hat='fedora', mood='calm')
for a in geo.arms: K(a, 'rotation_euler', 0, (-1.1, 0, 0))
K(geo.head, 'rotation_euler', 0, (0.35, 0, 0)); K(geo.head, 'rotation_euler', vf('r1', 0.2), (0.35, 0, 0)); K(geo.head, 'rotation_euler', vf('r1', 0.6), (0.15, 0, 0.1))
set_brows(geo, vf('r1', 0.3), 'alert')
make_bone('dig_bone', (SX - 0.3 + 0.05, -0.38, 1.02), L=0.16, r=0.012, rot=(0, 0, 0.3), notches=False)
lan = Vector((SX + 0.6, -0.2, 0.05))
cyl('lantern', (lan.x, lan.y, 0.15), 0.06, 0.2, mat('lanm', (0.2, 0.18, 0.15)))
sphere('lanb', (lan.x, lan.y, 0.16), 0.045, mat('mv_warm', (1.0, 0.88, 0.62)))
sphere('lanh', (lan.x, lan.y, 0.2), 0.45, mat('lanh', (1.0, 0.75, 0.4), 0.12))
sphere('moon', (SX - 10, 40, 14), 1.4, mat('moonc', (0.95, 0.95, 0.88)))
rocks((SX - 2, 4), (8, 3), n=14, seed=5)
low_fog((SX, 8, 0), (30, 20), col=(0.3, 0.34, 0.42), alpha=0.05)
fog_cards((SX, 12, 0), 30, 4, height=4, n=4, col=(0.2, 0.24, 0.32), alpha=0.07)
particles('fireflies', (SX, 1, 1), (6, 4, 1.5), n=40, seed=13)

# ======================================================== LAKE EDWARD, ~20,000 YEARS AGO (x=90): a carver by a fire
LX = 90.0
ground((LX, 0), (40, 20), col=(0.12, 0.12, 0.1))
sea((LX, 18), (70, 20), col=(0.03, 0.06, 0.1), waves=80, seed=9)
hills((LX, 34), (50, 6), n=12, col=(0.09, 0.11, 0.13), h=(4, 11), seed=8)
forest((LX - 8, 6), (8, 6), n=26, seed=3, avoid=None)
rocks((LX + 3, 3), (8, 4), n=18, seed=7)
moon2 = sphere('moon2', (LX + 6, 45, 15), 1.8, mat('moonc', (0.95, 0.95, 0.88)))
sphere('moonh2', (LX + 6, 45.5, 15), 4.5, mat('moonh', (0.6, 0.7, 0.9), 0.08))
box('moonpath', (LX + 4, 25, 0.02), (1.6, 20, 0.01), mat('moonp', (0.55, 0.62, 0.75), 0.22)).rotation_euler = (0, 0, -0.12)
FP = Vector((LX + 0.5, -0.3, 0))
for k in range(8):
    a = k/8*2*math.pi; sphere('fstone', (FP.x + 0.28*math.cos(a), FP.y + 0.28*math.sin(a), 0.05), 0.07, STONE)
for k in range(5):
    lg = cyl('flog', (FP.x, FP.y, 0.08), 0.03, 0.4, mat('flogm', (0.25, 0.15, 0.08)), rot=(math.pi/2, 0, k*0.6))
flames = []
for k in range(5):
    f = sphere('flame', (FP.x + 0.05*math.cos(k*1.3), FP.y + 0.05*math.sin(k*1.3), 0.17 + 0.04*k), 0.09 - 0.012*k, FIRE if k % 2 else FIREC, scale=(1, 1, 1.6))
    flames.append(f)
FH = sphere('fhalo', (FP.x, FP.y, 0.3), 0.9, FIREH)
for fr in range(0, 1800, 7):
    s = 1.0 + 0.12*math.sin(fr*0.9) + 0.06*math.sin(fr*2.3)
    K(FH, 'scale', fr, (s, s, s))
    for i, f in enumerate(flames): K(f, 'scale', fr, (1, 1, 1.5 + 0.25*math.sin(fr*0.7 + i)))
particles('embers', (FP.x, FP.y, 0.9), (0.8, 0.8, 1.6), n=40, seed=21)
carver = person('carver', (LX - 0.15, 0.55, 0), face=0.0, top=(0.3, 0.2, 0.12), legs=(0.26, 0.18, 0.11), hair='hair_black', skin=3, sit=True, mood='calm')
for a in carver.arms: K(a, 'rotation_euler', 0, (-0.6, 0, 0))
K(carver.head, 'rotation_euler', 0, (0.35, 0, 0))
K(carver.head, 'rotation_euler', vf('p2', 0.5), (0.35, 0, 0)); K(carver.head, 'rotation_euler', vf('p2', 0.85), (0.05, 0, -0.3))
set_brows(carver, vf('p2', 0.6), 'worried')
box('seatstone', (LX - 0.15, 0.6, 0.15), (0.5, 0.4, 0.3), STONE, 0.05)
cb, _ = make_bone('carve_bone', (LX - 0.15, 0.12, 0.6), L=0.14, r=0.012, rot=(0, 0.2, 0.2), notches=False)
low_fog((LX, 8, 0), (40, 24), col=(0.3, 0.35, 0.45), alpha=0.05)
fog_cards((LX, 14, 0), 40, 6, height=5, n=4, col=(0.2, 0.25, 0.35), alpha=0.07)
particles('fireflies', (LX, 3, 1), (10, 6, 2), n=50, seed=23)

# ======================================================== CASE ROOM (x=-80)
R = case_room(-80)
X0 = R['x0']
inv = investigator('inv', (X0 + 1.75, 1.7, 0), face=-0.5, mood='alert')
K(inv.armL, 'rotation_euler', 0, (-1.5, 0, -0.2)); K(inv.head, 'rotation_euler', 0, (0, 0, 0.35))
c1, p1 = pin(R, '168 NOTCHES\n3 COLUMNS', (-0.62, 0.38), 'FACT')
c2, p2 = pin(R, '60 · 60 · 48', (0.62, 0.4), 'FACT')
c3, p3 = pin(R, 'LUNAR\nCALENDAR?\n(MARSHACK)', (-0.45, -0.42), 'THEORY', size=(0.46, 0.34))
c4, p4 = pin(R, 'COUNTING\nTOOL?', (0.45, -0.42), 'THEORY', size=(0.46, 0.34))
c5, p5 = pin(R, 'ISHANGO\nBONE', (0.0, 0.0), '?', size=(0.36, 0.22))
for p in (p1, p2, p3, p4): red_string(p5, p)
pass  # sphere('bmoon', (X0 - 0.45 + 0.0, R['board'].y - 0.03, R['board'].z - 0.12), 0.07, mat('moonc', (0.95, 0.95, 0.88)))
inv2 = investigator('inv2', (X0 + 0.95, 0.25, 0), face=0.0, mood='calm')
dkr = R['desk']
make_bone('desk_bone', (dkr.x + 0.35, dkr.y - 0.2, dkr.z + 0.05), L=0.22, r=0.016, rot=(0, 0, 0.3), notches=True)
a_, b_ = sh('board1'); vis_tree(inv.root, a_, sh('board2')[1])
a_, b_ = sh('desk'); vis_tree(inv2.root, a_, b_)
K(inv2.head, 'rotation_euler', a_, (0, 0, 0.7)); K(inv2.head, 'rotation_euler', vf('f2', 0.0) + 4, (0, 0, 0.7))
K(inv2.head, 'rotation_euler', vf('f2', 0.0) + 20, (0, 0, 0.0))
set_brows(inv2, vf('f2', 0.4), 'worried')

# ======================================================== SHOTS
CT = BX + Vector((0, 0, 0.0))
diorama_cam('c_open', *sh('open'), (0.0, -1.25, 1.22), CT, (0.0, -1.05, 1.18), CT, lens=40, focus=CT, fstop=2.2)
diorama_cam('c_map', *sh('map'), (2.95, 0.1, 1.75), (2.95, 0.2, 0.77), (2.97, 0.12, 1.6), (2.97, 0.2, 0.77), lens=30, focus=(2.95, 0.2, 0.78), fstop=2.6)
diorama_cam('c_macro', *sh('macro'), (-0.2, -0.55, 1.12), (-0.08, 0.3, 1.02), (0.18, -0.5, 1.1), (0.3, 0.3, 1.02), lens=45, focus=CT + Vector((0.1, -0.05, 0)), fstop=2.0)
diorama_cam('c_dig', *sh('dig'), (SX + 0.9, -2.6, 1.6), (SX - 0.3, 0.1, 1.3), (SX + 0.7, -2.2, 1.55), (SX - 0.3, 0.1, 1.35), lens=40, focus=geo.head, fstop=1.8)
diorama_cam('c_pairs', *sh('pairs'), (-0.12, -0.6, 1.05), (-0.12, 0.3, 1.02), (0.02, -0.56, 1.05), (0.02, 0.3, 1.02), lens=40, focus=CT + Vector((0, -0.05, 0)), fstop=2.2)
diorama_cam('c_doc', *sh('doc'), (DK.x, DK.y - 0.12, DK.z + 1.0), (DK.x, DK.y - 0.04, DK.z), (DK.x - 0.02, DK.y - 0.1, DK.z + 0.86), (DK.x, DK.y - 0.03, DK.z), lens=30, focus=(DK.x, DK.y, DK.z), fstop=2.6)
diorama_cam('c_primes', *sh('primes'), (0.0, -0.75, 1.2), (0.0, 0.3, 1.06), (0.0, -0.62, 1.16), (0.0, 0.3, 1.06), lens=38, focus=CT + Vector((0, -0.05, 0.02)), fstop=2.4)
diorama_cam('c_carver', *sh('carver'), (LX - 1.2, -3.4, 1.5), (LX - 0.1, 0.5, 0.8), (LX - 1.0, -3.0, 1.45), (LX - 0.1, 0.5, 0.82), lens=35, focus=carver.head, fstop=2.0)
diorama_cam('c_board1', *sh('board1'), (X0 - 0.1, -0.2, 1.75), (X0 - 0.1, 2.4, 1.65), (X0 + 0.05, 0.1, 1.72), (X0 - 0.1, 2.4, 1.6), lens=34, focus=c3, fstop=2.4)
diorama_cam('c_board2', *sh('board2'), (X0 + 0.63, 1.0, 1.42), (X0 + 0.63, 2.4, 1.42), (X0 + 0.63, 1.2, 1.42), (X0 + 0.63, 2.4, 1.42), lens=30, focus=c4, fstop=2.8)
diorama_cam('c_lake', *sh('lake'), (LX - 3.5, -6.5, 2.2), (LX + 2.5, 20, 2.5), (LX - 3.0, -5.5, 2.8), (LX + 2.5, 20, 3.0), lens=28, focus=FP, fstop=2.8)
diorama_cam('c_desk', *sh('desk'), (X0 + 0.75, -1.9, 1.5), (X0 + 0.9, 0.3, 1.72), (X0 + 0.8, -1.5, 1.5), (X0 + 0.92, 0.3, 1.76), lens=28, focus=inv2.head, fstop=2.0)
diorama_cam('c_end', *sh('end'), (0.0, -1.1, 1.19), CT, (0.0, -1.25, 1.22), CT, lens=40, focus=CT, fstop=2.2)
life_pass(punches=[('primes', 0)] if False else ())
id_finish()
