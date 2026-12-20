"""CASE FILE #059 THE BLOOP. Render: TIMELINE=timeline.json python3 scene.py -- RES OUT FS FE [stills]"""
import os, math, random
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'core.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'cinema.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'identity.py')).read())
random.seed(59)
FACE_NY = (math.pi/2, 0, 0)

INK = mat('bl_ink', (0.08, 0.07, 0.07)); RED_INK = mat('bl_red', (0.75, 0.1, 0.06))
PAPER = mat('bl_paper', (0.85, 0.82, 0.72)); GRID = mat('bl_grid', (0.62, 0.7, 0.62))
METAL = mat('bl_metal', (0.32, 0.33, 0.35)); DARK = mat('bl_dark', (0.07, 0.07, 0.08))
BEIGE = mat('bl_beige', (0.62, 0.58, 0.5)); GREENS = mat('bl_scr', (0.2, 0.85, 0.45))

def trace(parent, x0, x1, z0, amp_fn, n=70, w=0.006, m=INK, y=0.0):
    """a pen trace drawn as small bars along x (on the paper plane, local coords)"""
    for k in range(n):
        u = k/(n - 1); x = lerp(x0, x1, u); a = amp_fn(u)
        box('tr', (x, y, z0), (max(w, (x1 - x0)/n*0.9), 0.002, max(0.004, abs(a))), m, 0, parent)

def ring(name, center, r, m, n=48, th=0.03):
    """a flat ring of short dashes on the water; returns its empty (scale it to expand)"""
    e = empty(name, center)
    for k in range(n):
        a = 2*math.pi*k/n
        b = box('rg', (r*math.cos(a), r*math.sin(a), 0), (2*math.pi*r/n*0.75, th, 0.01), m, 0, e)
        b.rotation_euler = (0, 0, a + math.pi/2)
    return e

def expand(e, f0, f1, s0=0.2, s1=1.0):
    K(e, 'scale', f0 - 1, (0.001,)*3); K(e, 'scale', f0, (s0,)*3); K(e, 'scale', f1, (s1,)*3)

# ======================================================== 1997 ACOUSTICS LAB (x=0): the chart recorder
box('lb_floor', (0, 0, -0.05), (14, 14, 0.1), mat('lb_fl', (0.1, 0.1, 0.11)))
box('lb_back', (0, 3.0, 2.0), (14, 0.2, 4), mat('lb_wall', (0.13, 0.14, 0.16)))
box('lb_left', (-3.5, 0, 2.0), (0.2, 14, 4), mat('lb_wall', (0.13, 0.14, 0.16)))
box('lb_desk', (0, 0.5, 0.76), (2.4, 1.0, 0.06), mat('lb_desk', (0.3, 0.29, 0.28)), 0.01)
for sx in (-1, 1): box('lb_dleg', (sx*1.1, 0.5, 0.38), (0.06, 0.9, 0.76), METAL)
# chart recorder (the hero object), centred, paper tilted to the camera
CR = empty('recorder', (0, 0.3, 0.79))
box('cr_body', (0, 0.05, 0.09), (0.78, 0.4, 0.18), BEIGE, 0.02, CR)
pl = empty('cr_plate', (0, -0.05, 0.2), CR); pl.rotation_euler = (math.radians(62), 0, 0)
box('cr_paper', (0, 0, 0), (0.68, 0.34, 0.004), PAPER, 0, pl)
for k in range(9): box('cr_gx', (-0.32 + k*0.08, 0, 0.003), (0.002, 0.34, 0.001), GRID, 0, pl)
for k in range(5): box('cr_gy', (0, -0.14 + k*0.07, 0.003), (0.68, 0.002, 0.001), GRID, 0, pl)
TR = empty('cr_trace', (0, 0, 0.004), pl); TR.rotation_euler = (-math.pi/2, 0, 0)
def amp(u):
    base = 0.006 + 0.004*math.sin(u*55)
    big = math.exp(-((u - 0.62)/0.09)**2)*0.24*(0.75 + 0.25*math.sin(u*90))
    return base + big
trace(TR, -0.31, 0.25, 0, amp, n=80, m=RED_INK)
box('cr_pen', (0.26, 0.01, 0.07), (0.02, 0.3, 0.012), METAL, 0, pl)
box('cr_rail', (0.0, -0.17, 0.02), (0.7, 0.02, 0.03), METAL, 0, pl)
box('cr_label', (0, -0.152, 0.07), (0.5, 0.01, 0.05), mat('bl_lab', (0.8, 0.78, 0.7)), 0, CR)
text('HYDROPHONE ARRAY · 1997', (0, -0.158, 0.065), 0.026, INK, rot=FACE_NY, parent=CR, extrude=0.001)
sphere('cr_rec', (0.33, -0.16, 0.13), 0.018, mat('bl_recl', (1.0, 0.15, 0.08)), parent=CR)
sphere('cr_rech', (0.33, -0.17, 0.13), 0.05, mat('bl_rech', (1.0, 0.2, 0.1), 0.2), parent=CR)
# CRT with a rising spectrogram
mon = box('lb_mon', (0.85, 0.65, 1.0), (0.46, 0.42, 0.4), BEIGE, 0.03)
box('lb_scr', (0.85, 0.43, 1.02), (0.36, 0.01, 0.27), mat('lb_scrbg', (0.03, 0.08, 0.05)))
for k in range(22):
    u = k/21
    box('spec', (0.85 - 0.15 + u*0.3, 0.42, 0.92 + 0.05 + 0.12*u*u + 0.01*math.sin(k)), (0.012, 0.004, 0.03), GREENS)
sphere('lb_scrh', (0.85, 0.35, 1.02), 0.3, mat('lb_scrhalo', (0.2, 0.9, 0.5), 0.06))
# equipment rack with LEDs
box('rack', (-1.7, 1.6, 1.0), (0.7, 0.6, 2.0), DARK, 0.01)
rr = random.Random(5)
for k in range(28):
    sphere('led', (-1.95 + (k % 7)*0.08, 1.29, 0.5 + (k//7)*0.32), 0.012, mat(f'led{k%3}', [(0.2, 1.0, 0.4), (1.0, 0.6, 0.1), (1.0, 0.15, 0.1)][k % 3]))
for k in range(5): box('rk_panel', (-1.7, 1.29, 0.42 + k*0.34), (0.66, 0.01, 0.3), mat('rk_p', (0.15, 0.15, 0.17)), 0.005)
# scientist with headphones, behind the desk
sci = person('scientist', (-0.15, 1.35, 0), face=0.0, top='shirt_white', legs='pants_grey', hair='hair_brown', skin=1, glasses=True, mood='calm')
for sx in (-1, 1): cyl('earcup', (sx*0.27, 0, 0.32), 0.1, 0.07, DARK, rot=(0, math.pi/2, 0), parent=sci.head)
box('hband', (0, 0, 0.6), (0.58, 0.06, 0.04), DARK, 0.01, sci.head)
for sx in (-1, 1): box('hband2', (sx*0.29, 0, 0.47), (0.03, 0.05, 0.24), DARK, 0.0, sci.head)
for a in sci.arms: K(a, 'rotation_euler', 0, (-0.75, 0, 0))
K(sci.head, 'rotation_euler', 0, (0.3, 0, 0))
K(sci.head, 'rotation_euler', vf('e1', 0.4), (0.3, 0, 0)); K(sci.head, 'rotation_euler', vf('e1', 0.6), (0.1, 0, 0.12))
K(sci.head, 'rotation_euler', vf('r1', 0.1), (0.1, 0, 0.12)); K(sci.head, 'rotation_euler', vf('r1', 0.4), (0.0, 0, -0.05))
set_brows(sci, vf('e1', 0.5), 'alert'); set_brows(sci, vf('r1', 0.3), 'worried')
# desk lamp + window glow
box('lb_lamp', (-0.75, 0.55, 1.45), (0.3, 0.15, 0.08), DARK, 0.02); box('lb_bulb', (-0.75, 0.55, 1.4), (0.24, 0.1, 0.02), mat('lb_warm', (1.0, 0.85, 0.55)))
beam((-0.75, 0.55, 1.38), (-0.2, 0.3, 0.8), r0=0.12, r1=0.6, col=(1.0, 0.85, 0.6), alpha=0.1)
glow_window((0.6, 2.88, 2.3), (1.4, 0.8), col=(0.3, 0.4, 0.75))
# the evidence corner: map table + report (x=+3)
box('mt', (3.2, 0.2, 0.74), (1.4, 1.0, 0.05), mat('lb_desk', (0.3, 0.29, 0.28)), 0.01)
for sx in (-1, 1): box('mtleg', (3.2 + sx*0.6, 0.2, 0.37), (0.05, 0.9, 0.74), METAL)
MP = map_card((2.95, 0.2, 0.775), 'SOUTH PACIFIC  50 S 100 W', marker=(0.06, -0.04), rot=(0, 0, 0.04), size=(0.6, 0.44))
DK = Vector((3.55, 0.15, 0.775))
case_doc((DK.x, DK.y, DK.z), ['SOUND: "BLOOP"', 'YEAR: 1997', 'HEARD: 5,000+ KM', 'PITCH: RISING, ~1 MIN', 'LOUDER THAN ANY', '  KNOWN ANIMAL CALL', 'SOURCE: UNKNOWN'],
         title='NOAA ACOUSTICS', rot=(0, 0, -0.06), stamp='UNEXPLAINED')
box('mt_lamp', (3.2, 0.25, 1.7), (0.25, 0.12, 0.06), DARK, 0.02); box('mt_bulb', (3.2, 0.25, 1.66), (0.2, 0.08, 0.02), mat('lb_warm', (1.0, 0.85, 0.55)))
beam((3.2, 0.25, 1.65), (3.2, 0.2, 0.78), r0=0.1, r1=0.6, col=(1.0, 0.85, 0.6), alpha=0.08)
particles('dust', (0.5, 0.6, 1.3), (5, 2.5, 2), n=110, seed=11)
fog_cards((0, 2.4, 0), 9, 1.0, height=3.5, n=4, col=(0.15, 0.18, 0.26), alpha=0.08)

# ======================================================== OPEN SEA (x=40), night: whale + rings, research buoy
SX = 40.0
sea((SX, 10), (60, 60), col=(0.04, 0.07, 0.11), waves=110, seed=7)
moon = sphere('moon', (SX - 14, 40, 16), 1.6, mat('moonc', (0.95, 0.95, 0.88)))
sphere('moonh', (SX - 14, 40.5, 16), 4.0, mat('moonh', (0.6, 0.7, 0.9), 0.08))
box('moonpath', (SX - 6, 18, 0.01), (1.6, 40, 0.01), mat('moonp', (0.55, 0.62, 0.75), 0.25)).rotation_euler = (0, 0, -0.35)
RINGM = mat('ringm', (0.6, 0.8, 1.0), 0.55); RINGB = mat('ringb', (0.7, 0.85, 1.0), 0.45)
# blue whale (stylised, respectful), back breaking the surface
W = empty('whale', (SX, 2, 0.08)); W.rotation_euler = (0, 0, 0.35)
wm = mat('whalem', (0.1, 0.14, 0.21)); wb = mat('whaleb', (0.4, 0.45, 0.5))
sphere('wbody', (0, 0, -0.05), 0.55, wm, scale=(4.2, 1.0, 0.55), parent=W)
sphere('whead', (2.0, 0, -0.02), 0.5, wm, scale=(1.6, 0.9, 0.45), parent=W)
box('wfin', (-0.9, 0, 0.26), (0.25, 0.05, 0.14), wm, 0.03, W)
for sx in (-1, 1): box('fluke', (-2.5, sx*0.45, 0.0), (0.5, 0.7, 0.05), wm, 0.04, W).rotation_euler = (0, 0, sx*0.5)
for k in range(14):
    u = k/13; sphere('wspout', (1.6 + 0.12*math.sin(k*2.1)*u, 0.12*math.cos(k*1.7)*u, 0.3 + 0.9*u), 0.06 + 0.12*u, mat('spout', (0.85, 0.9, 0.95), 0.22), parent=W)
for k in range(18):
    a = k/18*2*math.pi; box('foam', (0.2 + 2.6*math.cos(a), 0.8*math.sin(a), 0.02), (0.35, 0.06, 0.03), mat('foamm', (0.6, 0.68, 0.75), 0.6), 0.01, W).rotation_euler = (0, 0, a + math.pi/2)
K(W, 'location', sh('whale')[0], (SX, 2, 0.02)); K(W, 'location', sh('whale')[1], (SX + 0.6, 2.2, 0.1))
for k in range(3):
    r_ = ring(f'wring{k}', (SX + 0.5, 2.2, 0.03), 1.0, RINGM, n=36, th=0.04)
    a_, b_ = sh('whale'); expand(r_, a_ + 20 + k*35, b_, 0.5, 2.2 + 0.4*k)
# research buoy + the big rings (the Bloop) for the 'sea' shot
BY = Vector((SX + 6, -2, 0))
cyl('buoy', (BY.x, BY.y, 0.25), 0.35, 0.5, mat('buoym', (0.8, 0.5, 0.12)))
cyl('buoymast', (BY.x, BY.y, 1.0), 0.05, 1.2, METAL)
sphere('buoylamp', (BY.x, BY.y, 1.65), 0.08, mat('buoyl', (1.0, 0.9, 0.6)))
sphere('buoyh', (BY.x, BY.y, 1.65), 0.5, mat('buoyhalo', (1.0, 0.8, 0.4), 0.12))
text('NOAA', (BY.x, BY.y - 0.36, 0.3), 0.14, INK, rot=FACE_NY, extrude=0.002)
for k in range(4):
    r_ = ring(f'bring{k}', (SX + 14, 14, 0.03), 4.0, RINGB, n=90, th=0.08)
    a_, b_ = sh('sea'); expand(r_, a_ + k*30, b_ + 40, 0.3, 2.8 + 0.5*k)
low_fog((SX, 8, 0), (40, 30), col=(0.3, 0.36, 0.48), alpha=0.04)
fog_cards((SX, 16, 0), 40, 6, height=6, n=4, col=(0.2, 0.25, 0.36), alpha=0.07)
particles('dust', (SX + 2, 0, 1.5), (10, 6, 3), n=60, seed=17)

# ======================================================== ANTARCTIC ICE (x=80), night: an iceberg cracking off
IX = 170.0
sea((IX, 6), (50, 40), col=(0.03, 0.06, 0.1), waves=70, seed=9)
icem = mat('ice', (0.78, 0.9, 1.0)); iced = mat('iced', (0.45, 0.58, 0.7)); icec = mat('icec', (0.2, 0.32, 0.45))
box('shelf', (IX - 4, 9, 1.0), (14, 8, 2.2), icem, 0.15)
box('shelff', (IX - 4, 4.95, 0.9), (14, 0.1, 2.0), iced, 0.05)
rr = random.Random(9)
for k in range(10):
    box('shelfblk', (IX - 10 + k*1.4, 5.1 + rr.uniform(-0.2, 0.2), 1.0 + rr.uniform(-0.3, 0.3)), (1.2, 0.5, 2.0 + rr.uniform(-0.3, 0.4)), icem if k % 2 else iced, 0.1)
hills((IX - 2, 22), (30, 8), n=10, col=(0.55, 0.62, 0.72), h=(3, 8), seed=6)
BERG = empty('berg', (IX + 4.2, 6.5, 0))
box('bergb', (0, 0, 0.9), (2.6, 3.2, 2.1), icem, 0.12, BERG)
box('bergt', (0.3, 0.2, 2.05), (1.6, 2.0, 0.5), icem, 0.12, BERG)
box('bergf', (0, -1.62, 0.8), (2.4, 0.06, 1.8), iced, 0.04, BERG)
box('crack', (IX + 4.2 - 1.36, 6.5, 1.0), (0.08, 3.0, 2.2), icec, 0.0)
a_, b_ = sh('ice')
K(BERG, 'location', a_, (IX + 4.2, 6.5, 0)); K(BERG, 'location', a_ + 40, (IX + 4.2, 6.5, 0))
K(BERG, 'location', b_, (IX + 5.4, 5.8, -0.35))
K(BERG, 'rotation_euler', a_ + 40, (0, 0, 0)); K(BERG, 'rotation_euler', b_, (0, 0.09, -0.06))
for k in range(3):
    r_ = ring(f'iring{k}', (IX + 4.0, 4.8, 0.03), 1.5, RINGM, n=48, th=0.05)
    expand(r_, a_ + 45 + k*30, b_ + 10, 0.4, 2.6 + 0.6*k)
particles('snow', (IX + 1, 4, 3), (14, 10, 6), n=220, seed=19)
low_fog((IX, 4, 0), (30, 20), col=(0.5, 0.58, 0.7), alpha=0.05)
fog_cards((IX, 14, 0), 30, 4, height=6, n=4, col=(0.35, 0.42, 0.55), alpha=0.07)
sphere('moon2', (IX + 12, 40, 14), 1.4, mat('moonc', (0.95, 0.95, 0.88)))

# ======================================================== CASE ROOM (x=-80)
R = case_room(-80)
X0 = R['x0']
inv = investigator('inv', (X0 + 1.75, 1.7, 0), face=-0.5, mood='alert')
K(inv.armL, 'rotation_euler', 0, (-1.5, 0, -0.2)); K(inv.head, 'rotation_euler', 0, (0, 0, 0.35))
c1, p1 = pin(R, '1997: HEARD\n5,000+ KM', (-0.6, 0.35), 'FACT')
c2, p2 = pin(R, 'NOAA:\nICEQUAKE', (0.6, 0.38), 'FACT')
c3, p3 = pin(R, 'AN ANIMAL?\n(NONE THAT\nLOUD KNOWN)', (0.15, -0.42), 'THEORY', size=(0.5, 0.34))
c5, p5 = pin(R, 'THE BLOOP', (0.0, 0.0), '?', size=(0.36, 0.2))
mp2 = map_card((X0 - 1.0, R['board'].y - 0.01, 1.45), 'SOUTH PACIFIC', rot=(math.pi/2, 0, 0), size=(0.5, 0.38))
for p in (p1, p2, p3): red_string(p5, p)
inv2 = investigator('inv2', (X0 + 0.95, 0.25, 0), face=0.0, mood='calm')
dkr = R['desk']
pp = photo_print((dkr.x + 0.3, dkr.y - 0.25, dkr.z + 0.07), rot=(0, 0, 0.2), tone=(0.75, 0.72, 0.62))
TP = empty('ptrace', (dkr.x + 0.3, dkr.y - 0.25, dkr.z + 0.076)); TP.rotation_euler = (math.pi/2, 0, 0.2)
trace(TP, -0.12, 0.12, 0, lambda u: 0.003 + math.exp(-((u - 0.6)/0.12)**2)*0.07, n=30, w=0.004, m=RED_INK)
TP.rotation_euler = (-math.pi/2, 0, 0.2)
a_, b_ = sh('board1'); vis_tree(inv.root, a_, sh('board2')[1])
a_, b_ = sh('desk'); vis_tree(inv2.root, a_, b_)
K(inv2.head, 'rotation_euler', a_, (0, 0, 0.7)); K(inv2.head, 'rotation_euler', vf('f2', 0.0) + 4, (0, 0, 0.7))
K(inv2.head, 'rotation_euler', vf('f2', 0.0) + 20, (0, 0, 0.0))
set_brows(inv2, vf('f2', 0.4), 'worried')

# ======================================================== SHOTS
CT = Vector((0, 0.22, 0.98))   # chart recorder paper centre
diorama_cam('c_open', *sh('open'), (0.0, -1.6, 1.42), CT + Vector((0, 0, 0.18)), (0.0, -1.35, 1.36), CT + Vector((0, 0, 0.16)), lens=40, focus=CT, fstop=2.2)
diorama_cam('c_map', *sh('map'), (2.95, 0.1, 1.75), (2.95, 0.2, 0.77), (2.97, 0.12, 1.6), (2.97, 0.2, 0.77), lens=30, focus=(2.95, 0.2, 0.78), fstop=2.6)
diorama_cam('c_listen', *sh('listen'), (-1.1, -1.8, 1.7), (-0.1, 1.2, 1.2), (-0.9, -1.55, 1.65), (-0.1, 1.2, 1.25), lens=30, focus=sci.head, fstop=2.0)
diorama_cam('c_whale', *sh('whale'), (SX - 3.6, -5.8, 3.0), (SX - 0.1, 2.0, 0.1), (SX - 3.0, -5.0, 2.7), (SX + 0.2, 2.1, 0.1), lens=35, focus=(SX + 0.5, 2.2, 0), fstop=2.8)
diorama_cam('c_face', *sh('face'), (0.25, -0.35, 1.95), (-0.15, 1.35, 1.95), (0.2, -0.1, 1.95), (-0.15, 1.35, 1.95), lens=40, focus=sci.head, fstop=1.8)
diorama_cam('c_doc', *sh('doc'), (DK.x, DK.y - 0.12, DK.z + 0.95), (DK.x, DK.y - 0.04, DK.z), (DK.x - 0.02, DK.y - 0.1, DK.z + 0.82), (DK.x, DK.y - 0.03, DK.z), lens=30, focus=(DK.x, DK.y, DK.z), fstop=2.6)
diorama_cam('c_sea', *sh('sea'), (SX + 2, -8, 4.5), (SX + 12, 12, 0.0), (SX + 3, -6.5, 6.5), (SX + 12, 12, 0.0), lens=26, focus=BY, fstop=2.8)
diorama_cam('c_board1', *sh('board1'), (X0 + 0.2, -1.1, 1.8), (X0 + 1.1, 2.4, 1.75), (X0 + 0.35, -0.8, 1.8), (X0 + 1.1, 2.4, 1.75), lens=34, focus=c2, fstop=2.4)
diorama_cam('c_board2', *sh('board2'), (X0 + 0.24, 1.05, 1.42), (X0 + 0.21, 2.4, 1.38), (X0 + 0.22, 1.25, 1.42), (X0 + 0.21, 2.4, 1.38), lens=30, focus=c3, fstop=2.8)
diorama_cam('c_ice', *sh('ice'), (IX + 2.2, -4.2, 1.8), (IX + 3.4, 6.2, 1.2), (IX + 2.6, -3.4, 1.5), (IX + 3.8, 6.2, 1.0), lens=30, focus=(IX + 4.2, 5, 1), fstop=2.8)
diorama_cam('c_desk', *sh('desk'), (X0 + 0.75, -1.9, 1.5), (X0 + 0.9, 0.3, 1.72), (X0 + 0.8, -1.5, 1.5), (X0 + 0.92, 0.3, 1.76), lens=28, focus=inv2.head, fstop=2.0)
diorama_cam('c_end', *sh('end'), (0.0, -1.45, 1.38), CT + Vector((0, 0, 0.17)), (0.0, -1.35, 1.36), CT + Vector((0, 0, 0.16)), lens=40, focus=CT, fstop=2.2)
life_pass()
id_finish()
