"""CASE FILE #058 THE CHRISTIE DISAPPEARANCE. Render: TIMELINE=timeline.json python3 scene.py -- RES OUT FS FE [stills]"""
import os, math, random
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'core.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'cinema.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'identity.py')).read())
random.seed(58)
FACE_NY = (math.pi/2, 0, 0)   # text readable from -Y (camera side)

CARB = mat('car_body', (0.13, 0.15, 0.2)); CARD = mat('car_dark', (0.04, 0.04, 0.05)); CHROME = mat('car_chrome', (0.6, 0.6, 0.58))
LAMPM = mat('car_lamp', (1.0, 0.92, 0.7)); TYRE = mat('car_tyre', (0.03, 0.03, 0.03)); SEAT = mat('car_seat', (0.3, 0.17, 0.1))
FUR = mat('fur', (0.42, 0.33, 0.25)); CASEM = mat('suitcase', (0.35, 0.22, 0.12))

def make_car(loc, rotz=0.0, pitch=0.0, lights=True, s=1.0):
    """1920s two-seat tourer (Morris Cowley style, generic), front faces -Y"""
    c = empty('car', loc); c.rotation_euler = (pitch, 0, rotz); c.scale = (s, s, s)
    box('chassis', (0, 0, 0.42), (1.2, 2.9, 0.22), CARD, 0.03, c)
    box('bonnet', (0, -0.85, 0.66), (0.78, 1.05, 0.38), CARB, 0.06, c)
    box('radiator', (0, -1.39, 0.66), (0.72, 0.06, 0.52), CHROME, 0.02, c)
    box('radgrille', (0, -1.42, 0.64), (0.6, 0.02, 0.42), CARD, 0.0, c)
    box('tub', (0, 0.45, 0.72), (1.12, 1.6, 0.46), CARB, 0.08, c)
    box('seat', (0, 0.55, 0.88), (0.95, 0.5, 0.16), SEAT, 0.04, c); box('seatb', (0, 0.82, 1.08), (0.95, 0.14, 0.42), SEAT, 0.04, c)
    box('dash', (0, -0.3, 0.98), (1.0, 0.08, 0.14), CARD, 0.02, c)
    box('screen', (0, -0.33, 1.25), (0.95, 0.02, 0.4), mat('car_glass', (0.6, 0.7, 0.8), 0.25), 0.0, c)
    box('screenf', (0, -0.33, 1.46), (0.98, 0.04, 0.03), CHROME, 0.0, c)
    cyl('wheelst', (0.25, -0.15, 1.12), 0.17, 0.03, CARD, rot=(1.1, 0, 0), parent=c)
    box('hoodfold', (0, 1.25, 1.0), (1.05, 0.3, 0.2), mat('car_hood', (0.12, 0.1, 0.09)), 0.06, c)
    for sx in (-1, 1):
        box('fender', (sx*0.62, -0.95, 0.62), (0.32, 0.9, 0.08), CARB, 0.03, c)
        box('fenderr', (sx*0.62, 1.0, 0.62), (0.32, 0.8, 0.08), CARB, 0.03, c)
        box('step', (sx*0.66, 0.05, 0.42), (0.22, 1.1, 0.04), CARD, 0.01, c)
        for wy in (-0.95, 1.0):
            cyl('tyre', (sx*0.6, wy, 0.34), 0.34, 0.16, TYRE, rot=(0, math.pi/2, 0), parent=c)
            cyl('hub', (sx*0.69, wy, 0.34), 0.12, 0.02, CHROME, rot=(0, math.pi/2, 0), parent=c)
        sphere('lamp', (sx*0.42, -1.45, 0.98), 0.11, CHROME, parent=c)
        lm = sphere('lampglow', (sx*0.42, -1.53, 0.98), 0.085, LAMPM if lights else CARD, scale=(1, 0.4, 1), parent=c)
    # fur coat over the seat + suitcase behind (the things found inside)
    box('furcoat', (0.2, 0.5, 0.99), (0.5, 0.42, 0.1), FUR, 0.05, c); box('furcollar', (0.05, 0.75, 1.15), (0.4, 0.12, 0.25), FUR, 0.05, c)
    box('case', (-0.25, 0.45, 1.06), (0.36, 0.22, 0.26), CASEM, 0.02, c)
    return c

def bushes(center, size, n, seed, col=(0.07, 0.13, 0.08), r=(0.25, 0.6)):
    rnd = random.Random(seed)
    for k in range(n):
        rr = rnd.uniform(*r)
        sphere('bush', (center[0] + rnd.uniform(-.5, .5)*size[0], center[1] + rnd.uniform(-.5, .5)*size[1], rr*0.55), rr,
               mat(f'bush{k%3}', [col, (0.09, 0.15, 0.09), (0.06, 0.1, 0.07)][k % 3]), scale=(1, 1, 0.8))

# ======================================================== NEWLANDS CORNER (x=0): grassy slope, night, car abandoned
gm = mat('nc_grass', (0.1, 0.14, 0.09))
slope = box('nc_slope', (0, 3, -0.5), (30, 30, 1.0), gm); slope.rotation_euler = (-0.1, 0, 0)   # ground rises away (+Y)
box('nc_lower', (0, -10, -0.55), (30, 12, 1.0), gm)
car = make_car((0.0, 0.6, 0.0), rotz=0.25, pitch=0.1)
# bonnet "buried in some bushes": bushes beside and just past the front wheels, not over the lamps
bushes((-1.2, -0.9), (1.2, 1.0), 7, 3); bushes((1.3, -1.0), (1.0, 0.9), 6, 4)
bushes((0, 4.5), (10, 3), 18, 5, r=(0.4, 0.9))
# headlight beams spilling down the slope toward camera
for sx in (-1, 1):
    hx = 0.42*sx*math.cos(0.25) + 1.45*math.sin(0.25); hy = 0.6 - 1.45*math.cos(0.25)
    beam((hx, hy, 0.98), (hx + 1.1, hy - 4.5, 0.0), r0=0.08, r1=1.2, col=(1.0, 0.9, 0.65), alpha=0.12)
    sphere('lamphalo', (hx, hy - 0.08, 0.98), 0.15, mat('lamph', (1.0, 0.85, 0.55), 0.18))
# chalk track, downs in the distance, trees
for k in range(10): box('track', (-2.6 + 0.1*k, 6 - k*1.6, 0.0 + 0.16*(10 - k)*0.5*0), (0.6, 1.4, 0.02), mat('nc_chalk', (0.45, 0.43, 0.38)))
hills((0, 40), (40, 6), n=10, col=(0.1, 0.12, 0.14), h=(5, 10), seed=8)
forest((0, 14), (26, 6), n=34, seed=9, col=(0.05, 0.11, 0.08))
forest((-9, 2), (5, 10), n=10, seed=10, col=(0.05, 0.11, 0.08))
forest((9, 3), (5, 10), n=10, seed=11, col=(0.05, 0.11, 0.08))
fog_cards((0, 6, 0), 20, 6, height=3, n=5, col=(0.4, 0.45, 0.6), alpha=0.07)
low_fog((0, 1, 0), (20, 16), col=(0.5, 0.55, 0.7), alpha=0.05)
particles('dust', (0, 0, 1.2), (5, 5, 2.4), n=90, seed=12)
glow_window((6, 30, 3), (0.6, 0.4), col=(1.0, 0.75, 0.4))   # far-off cottage light

# ======================================================== THE SEARCH (x=40): volunteers with lanterns on the downs, the Silent Pool
SX = 40.0
box('se_ground', (SX, 0, -0.05), (30, 30, 0.1), mat('se_grass', (0.09, 0.12, 0.09)))
sea((SX + 2.5, 3.5), (5, 3), col=(0.05, 0.08, 0.1), waves=14, seed=13)
boat = empty('boat', (SX + 2.2, 3.3, 0.05)); boat.rotation_euler = (0, 0, 0.4)
box('hull', (0, 0, 0.1), (0.5, 1.4, 0.22), mat('se_boat', (0.28, 0.18, 0.1)), 0.06, boat)
cyl('pole', (0.1, 0.4, 0.6), 0.015, 1.4, mat('se_pole', (0.4, 0.3, 0.2)), rot=(0.5, 0, 0), parent=boat)
rower = person('rower', (SX + 2.2, 3.3, 0.1), face=0.4, top='coat_navy', legs='pants_dark', hair='hair_black', hat='cap', scale=0.8)
searchers = []
spots = [(-3.0, 0.5), (-1.8, -0.4), (-0.6, 0.9), (0.6, -0.8), (-4.2, 1.8), (-2.4, 2.6), (-0.2, 2.2), (1.0, 1.3)]
tops = ['coat_grey', 'coat_brown', 'coat_olive', 'coat_navy', 'coat_brown', 'coat_grey', 'coat_cream', 'coat_olive']
hats = ['fedora', 'cap', 'fedora', 'cap', 'woolhat', 'fedora', 'cap', 'fedora']
for k, (x_, y_) in enumerate(spots):
    p = person(f'srch{k}', (SX + x_, y_, 0), face=random.uniform(-0.4, 0.4), top=tops[k], legs='pants_dark', hair='hair_brown', skin=k % 2 * 4, hat=hats[k], scale=0.9)
    K(p.arms[1], 'rotation_euler', 0, (-0.5, 0, 0))
    lan = sphere('lantern', (SX + x_ + 0.28, y_ - 0.2, 0.75), 0.06, mat('lant', (1.0, 0.75, 0.35)))
    sphere('lanth', (SX + x_ + 0.28, y_ - 0.2, 0.75), 0.25, mat('lanthalo', (1.0, 0.65, 0.3), 0.15))
    searchers.append(p)
forest((SX, 9), (24, 6), n=30, seed=14, col=(0.05, 0.11, 0.08))
hills((SX, 30), (30, 5), n=8, col=(0.1, 0.12, 0.14), h=(5, 9), seed=15)
fog_cards((SX, 5, 0), 18, 4, height=2.5, n=4, col=(0.4, 0.45, 0.6), alpha=0.07)
low_fog((SX, 2, 0), (18, 12), col=(0.5, 0.55, 0.7), alpha=0.05)
particles('dust', (SX, 1, 1.2), (8, 5, 2), n=70, seed=16)

# ======================================================== POLICE DESK (x=80): report + map (evidence inserts, top-down)
PX = 80.0
box('pd_floor', (PX, 0, -0.05), (10, 10, 0.1), mat('pd_fl', (0.1, 0.08, 0.06)))
box('pd_desk', (PX, 0, 0.76), (3.0, 1.6, 0.06), mat('pd_wood', (0.24, 0.15, 0.09)), 0.02)
dk = Vector((PX - 0.6, 0.0, 0.8))
case_doc((dk.x, dk.y, dk.z), ['CAR FOUND: NEWLANDS', '  CORNER, SURREY', 'HEADLIGHTS STILL ON', 'INSIDE:', ' - FUR COAT', ' - SUITCASE', ' - DRIVING LICENCE:', '   MRS A. CHRISTIE'],
         title='POLICE · 4 DEC 1926', rot=(0, 0, 0.04), stamp='MISSING')
mk = Vector((PX + 0.7, 0.05, 0.8))
mp = map_card((mk.x, mk.y, mk.z), 'HARROGATE', marker=(0.05, 0.12), size=(0.6, 0.46))
text('SURREY', (mk.x - 0.17, mk.y - 0.15, mk.z + 0.006), 0.026, mat('pd_ink', (0.1, 0.09, 0.08)), rot=(0, 0, 0), extrude=0.0005)
text('200+ MILES', (mk.x - 0.1, mk.y - 0.0, mk.z + 0.006), 0.022, mat('pd_red', (0.65, 0.08, 0.06)), rot=(0, 0, 0.6), extrude=0.0005)
photo_print((PX + 0.0, -0.45, 0.805), rot=(0, 0, -0.2), tone=(0.35, 0.3, 0.24))
make_car((PX + 0.0, -0.45, 0.81), rotz=-0.2, s=0.06, lights=False)
box('pd_lamp', (PX + 1.2, 0.55, 1.2), (0.3, 0.15, 0.08), mat('pd_dark', (0.06, 0.06, 0.06)), 0.02)
beam((PX + 1.2, 0.55, 1.15), (PX + 0.5, 0.1, 0.8), r0=0.12, r1=0.8, col=(1.0, 0.85, 0.6), alpha=0.1)
cyl('pd_cup', (PX + 1.25, -0.5, 0.85), 0.045, 0.1, mat('pd_cupc', (0.8, 0.78, 0.72)))
particles('dust', (PX, 0, 1.3), (3, 2, 1.2), n=50, seed=17)

# ======================================================== HARROGATE HYDRO (x=120): grand spa hotel at night
HX = 120.0
box('hh_ground', (HX, 0, -0.05), (30, 30, 0.1), mat('hh_road', (0.12, 0.12, 0.13)))
box('hh_lawn', (HX, 4, 0.0), (20, 4, 0.04), mat('hh_lawnc', (0.08, 0.12, 0.08)))
stoneh = mat('hh_stone', (0.3, 0.28, 0.25))
box('hh_main', (HX, 8, 3.5), (14, 4, 7), stoneh, 0.05)
box('hh_wingL', (HX - 8.5, 7, 2.8), (4, 5, 5.6), stoneh, 0.05); box('hh_wingR', (HX + 8.5, 7, 2.8), (4, 5, 5.6), stoneh, 0.05)
box('hh_roof', (HX, 8, 7.2), (14.4, 4.4, 0.4), mat('hh_roofc', (0.12, 0.11, 0.12)))
for k in range(3): cyl('hh_chim', (HX - 5 + k*5, 8.5, 7.9), 0.25, 1.2, mat('hh_roofc', (0.12, 0.11, 0.12)), verts=8)
rnd = random.Random(20)
for row in range(4):
    for col in range(9):
        lit_ = rnd.random() < 0.55
        box('hh_win', (HX - 6 + col*1.5, 5.98, 1.3 + row*1.5), (0.6, 0.02, 0.85), mat('hh_winlit' if lit_ else 'hh_windark', (1.0, 0.76, 0.42) if lit_ else (0.05, 0.06, 0.09)))
for x_ in (HX - 8.5, HX + 8.5):
    for row in range(3):
        for col in (-1, 0, 1):
            box('hh_winw', (x_ + col*1.2, 4.48, 1.3 + row*1.5), (0.5, 0.02, 0.8), mat('hh_winlit', (1.0, 0.76, 0.42)) if rnd.random() < 0.5 else mat('hh_windark', (0.05, 0.06, 0.09)))
# porch with columns + sign
box('hh_porch', (HX, 5.2, 2.4), (3.6, 1.6, 0.25), stoneh, 0.03)
for sx in (-1.5, -0.5, 0.5, 1.5): cyl('hh_col', (HX + sx, 4.6, 1.2), 0.12, 2.4, mat('hh_colc', (0.5, 0.48, 0.44)), verts=12)
box('hh_door', (HX, 5.97, 1.1), (1.2, 0.04, 2.2), mat('hh_doorlit', (1.0, 0.78, 0.45)))
box('hh_signb', (HX, 4.38, 2.75), (3.4, 0.06, 0.4), mat('hh_signc', (0.08, 0.07, 0.07)))
text('SWAN HYDROPATHIC HOTEL', (HX, 4.34, 2.68), 0.2, mat('hh_gold', (0.85, 0.7, 0.35)), rot=FACE_NY, extrude=0.005)
beam((HX, 5.9, 2.0), (HX, 2.0, 0.0), r0=0.5, r1=1.8, col=(1.0, 0.8, 0.5), alpha=0.08)
for sx in (-1, 1):
    cyl('hh_post', (HX + sx*3.2, 2.6, 1.3), 0.05, 2.6, mat('hh_iron', (0.05, 0.05, 0.05)), verts=8)
    sphere('hh_lampg', (HX + sx*3.2, 2.6, 2.7), 0.16, mat('hh_lampc', (1.0, 0.82, 0.5)))
    sphere('hh_lamph', (HX + sx*3.2, 2.6, 2.7), 0.6, mat('hh_lamphalo', (1.0, 0.7, 0.35), 0.12))
    beam((HX + sx*3.2, 2.6, 2.65), (HX + sx*3.2, 2.4, 0.0), r0=0.1, r1=1.0, col=(1.0, 0.8, 0.5), alpha=0.1)
make_car((HX - 4.8, 1.4, 0), rotz=math.pi/2, lights=False)
forest((HX, 14), (30, 4), n=20, seed=21, col=(0.05, 0.1, 0.08))
bushes((HX, 4.1), (12, 0.6), 14, 22)
guest = person('guest', (HX + 0.9, 3.2, 0), face=0.2, top='coat_wine', legs='pants_dark', hair='hair_brown', skin=4, hat='woolhat', mood='calm')
K(guest.head, 'rotation_euler', 0, (0.05, 0, -0.15))
set_brows(guest, sh('guest')[0], 'calm'); set_brows(guest, vf('p3', 0.4), 'sad')
fog_cards((HX, 3, 0), 20, 3, height=2.5, n=4, col=(0.35, 0.38, 0.5), alpha=0.06)
low_fog((HX, 2, 0), (20, 10), col=(0.5, 0.52, 0.65), alpha=0.04)
particles('rain', (HX, 2, 2), (10, 6, 4), n=160, seed=23)

# hotel register (insert) on the reception desk at x=160
RX = 160.0
box('rg_floor', (RX, 0, -0.05), (8, 8, 0.1), mat('rg_fl', (0.15, 0.1, 0.07)))
box('rg_desk', (RX, 0, 0.76), (2.2, 1.2, 0.06), mat('rg_wood', (0.3, 0.17, 0.09)), 0.02)
rg = Vector((RX, 0, 0.8))
case_doc((rg.x, rg.y, rg.z), ['GUEST REGISTER', 'DECEMBER 1926', '', 'MRS TERESA NEELE', '  (SOUTH AFRICA)'],
         title='SWAN HYDRO · HARROGATE', rot=(0, 0, -0.05), size=(0.48, 0.5))
cyl('rg_pen', (rg.x + 0.32, rg.y + 0.05, 0.81), 0.008, 0.22, mat('rg_penc', (0.08, 0.08, 0.08)), rot=(math.pi/2, 0, 0.5))
cyl('rg_ink', (rg.x + 0.42, rg.y + 0.25, 0.84), 0.04, 0.07, mat('rg_inkc', (0.1, 0.1, 0.15)))
box('rg_bell', (rg.x - 0.4, rg.y + 0.3, 0.83), (0.1, 0.1, 0.05), mat('rg_brass', (0.7, 0.55, 0.25)), 0.02)
box('rg_key', (rg.x - 0.35, rg.y - 0.25, 0.805), (0.12, 0.03, 0.01), mat('rg_brass', (0.7, 0.55, 0.25)))
box('rg_lamp', (RX + 0.8, 0.45, 1.2), (0.3, 0.15, 0.08), mat('pd_dark', (0.06, 0.06, 0.06)), 0.02)
beam((RX + 0.8, 0.45, 1.15), (RX + 0.2, 0.0, 0.8), r0=0.12, r1=0.8, col=(1.0, 0.85, 0.6), alpha=0.1)
particles('dust', (RX, 0, 1.3), (3, 2, 1.2), n=40, seed=24)

# ======================================================== CASE ROOM (x=-80): theories + final question
R = case_room(-80)
X0 = R['x0']
inv = investigator('inv', (X0 + 1.75, 1.7, 0), face=-0.5, mood='alert')
K(inv.armL, 'rotation_euler', 0, (-1.5, 0, -0.2)); K(inv.head, 'rotation_euler', 0, (0, 0, 0.35))
c1, p1 = pin(R, '11 DAYS\nMISSING', (-0.6, 0.35), 'FACT')
c2, p2 = pin(R, 'MEMORY\nLOSS', (0.6, 0.38), 'THEORY')
c3, p3 = pin(R, 'A PLAN\n(REVENGE)', (0.6, -0.38), 'THEORY')
c4, p4 = pin(R, 'MRS T.\nNEELE', (-0.6, -0.38), 'FACT')
c5, p5 = pin(R, 'DEC 1926', (0.0, 0.0), '?', size=(0.36, 0.2))
mpb = map_card((X0 - 1.15, R['board'].y - 0.01, 1.75), 'HARROGATE', rot=(math.pi/2, 0, 0), size=(0.42, 0.34))
for p in (p1, p2, p3, p4): red_string(p5, p)
inv2 = investigator('inv2', (X0 + 0.95, 0.25, 0), face=0.0, mood='calm')
dkr = R['desk']
pp = photo_print((dkr.x + 0.3, dkr.y - 0.25, dkr.z + 0.07), rot=(0, 0, 0.2), tone=(0.3, 0.28, 0.24))
make_car((dkr.x + 0.3, dkr.y - 0.25, dkr.z + 0.075), rotz=0.2, s=0.05, lights=False)
a_, b_ = sh('board1'); vis_tree(inv.root, a_, b_)
a_, b_ = sh('desk'); vis_tree(inv2.root, a_, b_)
K(inv2.head, 'rotation_euler', a_, (0, 0, 0.7)); K(inv2.head, 'rotation_euler', vf('f2', 0.0), (0, 0, 0.7))
K(inv2.head, 'rotation_euler', vf('f2', 0.0) + 16, (0, 0, 0.0))
set_brows(inv2, vf('f2', 0.3), 'worried')

# ======================================================== SHOTS
CT = Vector((0.15, 0.2, 0.85))   # the car's front
diorama_cam('c_open', *sh('open'), (2.9, -3.3, 1.25), CT + Vector((0, 0, -0.05)), (2.5, -2.9, 1.2), CT + Vector((0, 0, -0.05)), lens=38, focus=CT + Vector((0.3, -0.8, 0)), fstop=2.4)
diorama_cam('c_slope', *sh('slope'), (-3.6, -6.5, 3.4), (0.0, 0.6, 0.6), (-2.6, -5.8, 5.0), (0.0, 1.0, 0.4), lens=32, focus=CT, fstop=2.8)
diorama_cam('c_doc', *sh('doc'), (dk.x + 0.02, dk.y - 0.1, dk.z + 1.1), (dk.x, dk.y - 0.03, dk.z), (dk.x + 0.02, dk.y - 0.08, dk.z + 0.98), (dk.x, dk.y - 0.02, dk.z), lens=30, focus=(dk.x, dk.y, dk.z), fstop=2.4)
diorama_cam('c_search', *sh('search'), (SX - 4.5, -6.0, 2.6), (SX - 1.0, 1.2, 0.7), (SX - 3.0, -5.6, 2.4), (SX - 0.4, 1.4, 0.7), lens=30, focus=searchers[1].head, fstop=2.4)
diorama_cam('c_map', *sh('map'), (mk.x, mk.y - 0.12, mk.z + 1.1), (mk.x, mk.y - 0.02, mk.z), (mk.x + 0.02, mk.y - 0.08, mk.z + 0.85), (mk.x + 0.03, mk.y + 0.03, mk.z), lens=30, focus=(mk.x, mk.y, mk.z), fstop=2.4)
diorama_cam('c_hotel', *sh('hotel'), (HX - 3.0, -9.0, 1.6), (HX, 6.0, 3.0), (HX - 2.0, -7.5, 2.2), (HX, 6.0, 3.0), lens=26, focus=(HX, 4.4, 2.7), fstop=2.8)
diorama_cam('c_register', *sh('register'), (rg.x - 0.02, rg.y - 0.1, rg.z + 0.9), (rg.x, rg.y - 0.02, rg.z), (rg.x, rg.y - 0.08, rg.z + 0.75), (rg.x, rg.y - 0.01, rg.z), lens=30, focus=(rg.x, rg.y, rg.z), fstop=2.4)
bpy.context.view_layer.update(); GH = guest.head.matrix_world.translation.copy() + Vector((0, 0, 0.28))
diorama_cam('c_guest', *sh('guest'), (HX + 0.3, 0.2, GH.z + 0.1), GH + Vector((0, 0, -0.15)), (HX + 0.45, 0.6, GH.z + 0.08), GH + Vector((0, 0, -0.15)), lens=40, focus=guest.head, fstop=1.8)
diorama_cam('c_board1', *sh('board1'), (X0 + 0.2, -1.1, 1.8), (X0 + 1.1, 2.4, 1.75), (X0 + 0.35, -0.8, 1.8), (X0 + 1.1, 2.4, 1.75), lens=34, focus=c2, fstop=2.4)
diorama_cam('c_board2', *sh('board2'), (X0 + 0.85, 1.05, 1.42), (X0 + 0.84, 2.4, 1.38), (X0 + 0.82, 1.25, 1.42), (X0 + 0.84, 2.4, 1.38), lens=30, focus=c3, fstop=2.8)
diorama_cam('c_desk', *sh('desk'), (X0 + 0.75, -1.9, 1.5), (X0 + 0.9, 0.3, 1.72), (X0 + 0.8, -1.5, 1.5), (X0 + 0.92, 0.3, 1.76), lens=28, focus=inv2.head, fstop=2.0)
diorama_cam('c_end', *sh('end'), (2.9, -3.3, 1.25), CT + Vector((0, 0, -0.05)), (2.75, -3.15, 1.23), CT + Vector((0, 0, -0.05)), lens=38, focus=CT + Vector((0.3, -0.8, 0)), fstop=2.4)
life_pass()
id_finish()
