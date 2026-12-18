"""CASE FILE #057 THE LYCURGUS CUP. Render: TIMELINE=timeline.json python3 scene.py -- RES OUT FS FE [stills]"""
import os, math, random
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'core.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'cinema.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'identity.py')).read())
random.seed(57)
FACE_NY = (math.pi/2, 0, 0)   # text readable from -Y (camera side)

GREEN, GREEN_D = (0.17, 0.45, 0.26), (0.07, 0.26, 0.13)
RED, RED_D = (1.0, 0.16, 0.03), (0.55, 0.05, 0.02)
CUPM = mat('cupglass', GREEN); CAGEM = mat('cupcage', GREEN_D)
GOLD = mat('cupgold', (0.75, 0.58, 0.25))

def keycol(m, f, col):
    m.diffuse_color = (*col, 1.0); m.keyframe_insert('diffuse_color', frame=f)

def make_cup(loc, s=1.0):
    c = empty('cup', loc); c.scale = (s, s, s)
    cyl('foot', (0, 0, 0.025), 0.095, 0.05, GOLD, parent=c)
    cyl('stem', (0, 0, 0.07), 0.045, 0.05, GOLD, parent=c)
    sphere('bowlb', (0, 0, 0.17), 0.165, CUPM, scale=(1, 1, 0.5), parent=c)
    cyl('bowl', (0, 0, 0.28), 0.165, 0.22, CUPM, parent=c, verts=32)
    cyl('rim', (0, 0, 0.395), 0.172, 0.03, GOLD, parent=c, verts=32)
    # the cage: the king at the front (facing -Y), two figures around, a vine wrapping him
    R_ = 0.172
    def on(ang, z, size, name='fig'):
        b = box(name, (R_*math.sin(ang), -R_*math.cos(ang), z), size, CAGEM, 0.01, c); b.rotation_euler = (0, 0, ang); return b
    on(0, 0.25, (0.07, 0.035, 0.13), 'king')
    sphere('kinghead', (0, -R_ - 0.005, 0.345), 0.03, CAGEM, parent=c)
    for sx in (-1, 1):
        a = on(sx*0.32, 0.27, (0.02, 0.03, 0.11), 'karm'); a.rotation_euler = (0, sx*0.5, sx*0.32)
    for ang in (1.6, -1.7, 3.14):
        on(ang, 0.24, (0.06, 0.035, 0.14)); sphere('fhead', (R_*1.02*math.sin(ang), -R_*1.02*math.cos(ang), 0.34), 0.027, CAGEM, parent=c)
    for k in range(26):   # vine spiral around the king
        u = k/25; ang = -0.9 + 1.8*u; z = 0.15 + 0.2*u + 0.03*math.sin(u*12)
        v = box('vine', (R_*1.04*math.sin(ang), -R_*1.04*math.cos(ang), z), (0.03, 0.02, 0.012), CAGEM, 0, c)
        v.rotation_euler = (0, 0.6*math.sin(u*9), ang)
        if k % 3 == 0: sphere('leaf', (R_*1.07*math.sin(ang), -R_*1.07*math.cos(ang), z + 0.02), 0.02, CAGEM, scale=(1, 0.5, 0.7), parent=c)
    for ang in [i*0.4 for i in range(16)]:   # cage bridges
        on(ang, 0.39 - 0.03, (0.012, 0.03, 0.02), 'bridge')
    return c

# ======================================================== MUSEUM (x=0): the cup on a plinth
stone = mat('mu_stone', (0.1, 0.1, 0.12)); wallm = mat('mu_wall', (0.08, 0.08, 0.1))
box('mu_floor', (0, 0, -0.05), (16, 16, 0.1), mat('mu_fl', (0.06, 0.06, 0.07)))
box('mu_back', (0, 5, 3), (16, 0.2, 6), wallm)
box('plinth', (0, 0, 0.55), (0.62, 0.62, 1.1), stone, 0.02)
box('plinthcap', (0, 0, 1.11), (0.7, 0.7, 0.03), mat('mu_cap', (0.16, 0.15, 0.16)), 0.01)
cup = make_cup((0, 0, 1.125), 1.0)
lab = box('mu_label', (0, -0.32, 0.86), (0.36, 0.01, 0.1), mat('mu_labc', (0.75, 0.72, 0.62)))
text('LYCURGUS CUP', (0, -0.327, 0.875), 0.03, mat('mu_ink', (0.1, 0.09, 0.08)), rot=FACE_NY, extrude=0.001)
text('LATE ROMAN · c. 300 AD', (0, -0.327, 0.84), 0.018, mat('mu_ink', (0.1, 0.09, 0.08)), rot=FACE_NY, extrude=0.001)
# the backlight that makes it glow red
lamp = empty('backlamp', (0, 0.5, 1.4))
sphere('lampcore', (0, 0, 0), 0.09, mat('lampc', (1.0, 0.95, 0.85)), parent=lamp)
sphere('lamphalo', (0, 0.05, 0), 0.35, mat('lamph', (1.0, 0.6, 0.35), 0.18), parent=lamp)
sphere('lamphalo2', (0, 0.1, 0), 0.7, mat('lamph2', (1.0, 0.4, 0.2), 0.08), parent=lamp)
# other dim display cases in the dark gallery
for x_, y_ in ((-2.6, 2.8), (2.6, 2.8), (-1.2, 4.2), (1.4, 4.2)):
    box('mu_case', (x_, y_, 0.5), (0.6, 0.6, 1.0), stone, 0.02)
    box('mu_caseg', (x_, y_, 1.3), (0.62, 0.62, 0.6), mat('mu_glass', (0.5, 0.6, 0.7), 0.1))
    cyl('mu_vase', (x_, y_, 1.15), 0.08, 0.28, mat(f'mu_v{x_}', random.choice([(0.5, 0.4, 0.25), (0.3, 0.35, 0.4)])))
    glow_window((x_, y_ - 0.32, 1.62), (0.5, 0.03), col=(0.9, 0.8, 0.6))
fog_cards((0, 2.2, 0), 10, 3, height=4, n=4, col=(0.15, 0.17, 0.25), alpha=0.1)
particles('dust', (0, 0, 1.4), (2.4, 2.4, 2.0), n=90, seed=11)
low_fog((0, 1, 0), (12, 8), col=(0.3, 0.33, 0.45), alpha=0.03)

# colour story: green (front-lit) -> red (backlit) on "Lit from behind", green again for the final loop frame
FLIP = vf('h2', 0.5); ENDA = sh('end')[0]
keycol(CUPM, 0, GREEN); keycol(CAGEM, 0, GREEN_D)
keycol(CUPM, FLIP, GREEN); keycol(CAGEM, FLIP, GREEN_D)
keycol(CUPM, FLIP + 8, RED); keycol(CAGEM, FLIP + 8, RED_D)
keycol(CUPM, ENDA - 1, RED); keycol(CAGEM, ENDA - 1, RED_D)
keycol(CUPM, ENDA, GREEN); keycol(CAGEM, ENDA, GREEN_D)
K(lamp, 'scale', 0, OFF); K(lamp, 'scale', FLIP, OFF); K(lamp, 'scale', FLIP + 8, ON)
K(lamp, 'scale', ENDA - 1, ON); K(lamp, 'scale', ENDA, OFF)
for o in (CUPM, CAGEM):
    for fc in all_fcurves(o): pass
for fc in (lamp.animation_data.action.fcurves if hasattr(lamp.animation_data.action, 'fcurves') else []):
    for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'

# ======================================================== ROMAN GLASS WORKSHOP (x=40), night
WX = 40.0
brick = mat('ws_brick', (0.3, 0.17, 0.1)); woodw = mat('ws_wood', (0.26, 0.16, 0.09))
box('ws_floor', (WX, 0, -0.05), (14, 14, 0.1), mat('ws_fl', (0.2, 0.15, 0.11)))
box('ws_back', (WX, 3.2, 2.2), (14, 0.2, 4.4), mat('ws_wall', (0.25, 0.2, 0.16)))
box('ws_left', (WX - 3.6, 0, 2.2), (0.2, 14, 4.4), mat('ws_wall', (0.25, 0.2, 0.16)))
box('furnace', (WX - 1.6, 2.2, 0.9), (1.5, 1.3, 1.8), brick, 0.06)
sphere('furn_dome', (WX - 1.6, 2.2, 1.8), 0.75, brick, scale=(1, 0.9, 0.6))
box('furn_mouth', (WX - 1.6, 1.54, 0.7), (0.55, 0.02, 0.45), mat('ws_fire', (1.0, 0.55, 0.15)))
sphere('furn_halo', (WX - 1.6, 1.45, 0.7), 0.6, mat('ws_fireh', (1.0, 0.45, 0.1), 0.15))
beam((WX - 1.6, 1.5, 0.75), (WX - 0.2, -0.6, 0.0), r0=0.25, r1=1.4, col=(1.0, 0.6, 0.25), alpha=0.08)
particles('embers', (WX - 1.5, 1.3, 1.0), (1.4, 1.0, 1.6), n=50, seed=4)
box('bench', (WX + 0.4, 0.9, 0.8), (1.6, 0.6, 0.08), woodw, 0.01)
for sx in (-1, 1): box('benchleg', (WX + 0.4 + sx*0.7, 0.9, 0.4), (0.08, 0.5, 0.8), woodw)
vcols = [(0.2, 0.45, 0.3), (0.25, 0.35, 0.55), (0.55, 0.4, 0.15), (0.3, 0.5, 0.45)]
for k in range(5):
    cyl('ws_vessel', (WX - 0.1 + k*0.25, 1.05, 0.92), 0.05 + 0.01*(k % 2), 0.16 + 0.04*(k % 3), mat(f'ws_v{k}', vcols[k % 4], 0.75))
make_cup((WX + 0.9, 0.85, 0.84), 0.55)
for k in range(3):
    box('ws_shelf', (WX + 1.9, 3.0, 1.2 + k*0.6), (1.6, 0.3, 0.04), woodw)
    for j in range(5): cyl('ws_sv', (WX + 1.3 + j*0.3, 3.0, 1.32 + k*0.6), 0.06, 0.2, mat(f'ws_v{(j+k)%4}', vcols[(j + k) % 4], 0.75))
for k in range(3):
    a_ = empty('amph', (WX + 2.6 - k*0.45, 2.2 + 0.2*k, 0))
    sphere('amb', (0, 0, 0.45), 0.2, mat('ws_clay', (0.45, 0.25, 0.14)), scale=(1, 1, 1.6), parent=a_)
    cyl('amn', (0, 0, 0.85), 0.05, 0.2, mat('ws_clay', (0.45, 0.25, 0.14)), parent=a_)
glow_window((WX + 0.5, 3.08, 2.6), (0.8, 0.6), col=(0.35, 0.45, 0.8))
maker = person('maker', (WX + 0.5, 0.2, 0), face=0.35, top='coat_cream', legs='pants_brown', hair='hair_black', skin=2, beard=True, mood='calm')
K(maker.arms[0], 'rotation_euler', 0, (-0.9, 0, 0)); K(maker.arms[1], 'rotation_euler', 0, (-0.9, 0, 0))
K(maker.head, 'rotation_euler', 0, (0.25, 0, 0.3))
fog_cards((WX, 2.6, 0), 10, 1.0, height=3.5, n=3, col=(0.3, 0.2, 0.15), alpha=0.08)

# ======================================================== 1990 LAB (x=80)
LX = 80.0
box('lb_floor', (LX, 0, -0.05), (12, 12, 0.1), mat('lb_fl', (0.14, 0.15, 0.16)))
box('lb_back', (LX, 3.0, 2.0), (12, 0.2, 4), mat('lb_wall', (0.2, 0.22, 0.24)))
box('lb_desk', (LX, 0.9, 0.76), (1.9, 0.85, 0.06), mat('lb_desk', (0.45, 0.45, 0.43)), 0.01)
for sx in (-1, 1): box('lb_dleg', (LX + sx*0.85, 0.9, 0.38), (0.06, 0.75, 0.76), mat('lb_leg', (0.2, 0.2, 0.22)))
dark = mat('lb_dark', (0.08, 0.08, 0.09)); cream = mat('lb_cream', (0.78, 0.76, 0.7))
MS = empty('scope', (LX + 0.15, 1.0, 0.79))
box('ms_base', (0, 0.02, 0.02), (0.22, 0.28, 0.04), cream, 0.01, MS)
box('ms_post', (0, 0.12, 0.22), (0.06, 0.06, 0.38), cream, 0.01, MS)
box('ms_stage', (0, -0.02, 0.17), (0.18, 0.16, 0.02), dark, 0, MS)
cyl('ms_obj', (0, -0.02, 0.26), 0.025, 0.1, dark, parent=MS)
cyl('ms_tube', (0, 0.0, 0.42), 0.035, 0.26, dark, rot=(-0.45, 0, 0), parent=MS)
cyl('ms_eye', (0, 0.07, 0.56), 0.028, 0.08, dark, rot=(-0.45, 0, 0), parent=MS)
for k, col in enumerate([RED, GREEN, RED]):
    box('chip', (-0.04 + k*0.035, -0.03, 0.185), (0.025, 0.02, 0.006), mat(f'chip{k}', col), 0, MS).rotation_euler = (0, 0, k*0.7)
mon = box('lb_mon', (LX + 0.65, 1.1, 1.0), (0.42, 0.38, 0.38), mat('lb_beige', (0.7, 0.66, 0.56)), 0.03)
box('lb_scr', (LX + 0.65, 0.905, 1.02), (0.32, 0.01, 0.24), mat('lb_screen', (0.25, 0.75, 0.45)))
box('lb_kb', (LX + 0.6, 0.75, 0.8), (0.4, 0.14, 0.03), mat('lb_beige', (0.7, 0.66, 0.56)), 0.01)
box('lb_shelf', (LX - 1.5, 2.8, 1.3), (1.4, 0.3, 0.04), mat('lb_leg', (0.2, 0.2, 0.22)))
for j in range(6): cyl('lb_bottle', (LX - 2.0 + j*0.2, 2.8, 1.42), 0.05, 0.2, mat(f'lb_b{j%3}', [(0.5, 0.35, 0.2), (0.6, 0.7, 0.75), (0.3, 0.4, 0.35)][j % 3], 0.8))
glow_window((LX - 0.6, 2.88, 2.3), (1.0, 0.7), col=(0.3, 0.4, 0.75))
box('lb_lamp', (LX - 0.5, 1.15, 1.35), (0.3, 0.15, 0.08), dark, 0.02); box('lb_bulb', (LX - 0.5, 1.15, 1.3), (0.24, 0.1, 0.02), mat('lb_warm', (1.0, 0.85, 0.55)))
beam((LX - 0.5, 1.15, 1.28), (LX - 0.4, 0.85, 0.8), r0=0.12, r1=0.5, col=(1.0, 0.85, 0.6), alpha=0.1)
sci = person('scientist', (LX + 0.15, 1.75, 0), face=0.0, top='shirt_white', legs='pants_grey', hair='hair_grey', skin=0, glasses=True, mood='calm')
K(sci.head, 'rotation_euler', 0, (0.32, 0, 0)); K(sci.head, 'rotation_euler', vf('r1', 0.55), (0.32, 0, 0))
K(sci.head, 'rotation_euler', vf('r1', 0.65), (0.0, 0, -0.15))
set_brows(sci, vf('r1', 0.6), 'alert')
for a in sci.arms: K(a, 'rotation_euler', 0, (-0.7, 0, 0))
# the lab report + micrograph on the desk (evidence inserts)
dk = Vector((LX - 0.45, 0.78, 0.8))
case_doc((dk.x, dk.y, dk.z), ['SAMPLE: CUP FRAGMENTS', 'METHOD: ELECTRON', '  MICROSCOPE', 'FOUND: SILVER + GOLD', 'PARTICLES ~50-70 nm', 'INSIDE THE GLASS'],
         title='LAB NOTE · 1990', rot=(0, 0, 0.08), stamp='EXPLAINED?')
ph = photo_print((LX - 0.08, 0.68, 0.815), rot=(0, 0, -0.15), tone=(0.16, 0.13, 0.12))
rr = random.Random(3)
for k in range(26):
    sphere('np', (rr.uniform(-0.13, 0.13), rr.uniform(-0.09, 0.09), 0.006), rr.uniform(0.006, 0.012), mat(f'np{k%2}', [(0.95, 0.8, 0.4), (0.85, 0.85, 0.9)][k % 2]), parent=ph)
particles('dust', (LX, 1.0, 1.2), (3, 2.5, 2), n=60, seed=21)
fog_cards((LX, 2.5, 0), 8, 0.8, height=3, n=3, col=(0.15, 0.18, 0.25), alpha=0.08)

# ======================================================== CASE ROOM (x=-80): theories + final question
R = case_room(-80)
X0 = R['x0']
inv = investigator('inv', (X0 + 1.75, 1.7, 0), face=-0.5, mood='alert')
K(inv.armL, 'rotation_euler', 0, (-1.5, 0, -0.2)); K(inv.head, 'rotation_euler', 0, (0, 0, 0.35))
c1, p1 = pin(R, '1990: SILVER\n+ GOLD INSIDE', (-0.6, 0.35), 'FACT')
c2, p2 = pin(R, 'ACCIDENT\n(METAL DUST)', (0.6, 0.38), 'THEORY')
c3, p3 = pin(R, 'SKILL\n(CAREFUL\nAMOUNTS)', (0.6, -0.38), 'THEORY')
c5, p5 = pin(R, 'c. 300 AD', (0.0, 0.0), '?', size=(0.36, 0.2))
mp = map_card((X0 - 1.0, R['board'].y - 0.01, 1.45), 'ALEXANDRIA', rot=(math.pi/2, 0, 0), size=(0.5, 0.38))
for p in (p1, p2, p3): red_string(p5, p)
inv2 = investigator('inv2', (X0 + 0.95, 0.25, 0), face=0.0, mood='calm')
dkr = R['desk']
pp = photo_print((dkr.x + 0.3, dkr.y - 0.25, dkr.z + 0.07), rot=(0, 0, 0.2), tone=(0.12, 0.12, 0.13))
make_cup((dkr.x + 0.3, dkr.y - 0.25, dkr.z + 0.075), 0.22).rotation_euler = (0, 0, 0.2)
a_, b_ = sh('board1'); vis_tree(inv.root, a_, b_)
a_, b_ = sh('desk'); vis_tree(inv2.root, a_, b_)
K(inv2.head, 'rotation_euler', a_, (0, 0, 0.7)); K(inv2.head, 'rotation_euler', vf('f1', 0.0) + 6, (0, 0, 0.7))
K(inv2.head, 'rotation_euler', vf('f1', 0.0) + 22, (0, 0, 0.0))
set_brows(inv2, vf('f1', 0.5), 'worried')

# ======================================================== SHOTS
CT = Vector((0, 0, 1.36))   # cup centre
diorama_cam('c_open', *sh('open'), (0.15, -1.55, 1.5), CT + Vector((0, 0, 0.05)), (0.05, -1.3, 1.45), CT + Vector((0, 0, 0.03)), lens=50, focus=CT + Vector((0, -0.17, 0)), fstop=2.0)
diorama_cam('c_flip', *sh('flip'), (-0.45, -1.15, 1.42), CT, (-0.3, -1.0, 1.4), CT, lens=50, focus=CT + Vector((0, -0.17, 0)), fstop=1.8)
diorama_cam('c_workshop', *sh('workshop'), (WX + 2.2, -3.0, 2.1), (WX - 0.2, 1.2, 0.9), (WX + 1.8, -2.5, 1.9), (WX - 0.1, 1.2, 0.9), lens=28, focus=maker.head, fstop=2.0)
diorama_cam('c_relief', *sh('relief'), (-0.12, -1.0, 1.4), CT + Vector((0, 0, -0.02)), (0.1, -0.85, 1.4), CT + Vector((0, 0, -0.02)), lens=55, focus=CT + Vector((0, -0.17, -0.03)), fstop=1.6)
diorama_cam('c_lab', *sh('lab'), (LX - 1.6, -2.3, 1.9), (LX + 0.1, 1.2, 1.1), (LX - 1.3, -2.0, 1.85), (LX + 0.1, 1.2, 1.1), lens=30, focus=sci.head, fstop=2.0)
diorama_cam('c_micro', *sh('micro'), (LX + 0.7, 0.2, 1.75), (LX + 0.15, 1.75, 1.5), (LX + 0.6, 0.35, 1.6), (LX + 0.1, 1.5, 1.25), lens=32, focus=sci.head, fstop=1.6)
diorama_cam('c_doc', *sh('doc'), (dk.x + 0.15, dk.y - 0.12, dk.z + 1.05), (dk.x + 0.15, dk.y - 0.05, dk.z), (dk.x + 0.12, dk.y - 0.1, dk.z + 0.9), (dk.x + 0.12, dk.y - 0.04, dk.z), lens=28, focus=(dk.x, dk.y, dk.z), fstop=2.4)
diorama_cam('c_board1', *sh('board1'), (X0 + 0.2, -1.1, 1.8), (X0 + 1.1, 2.4, 1.75), (X0 + 0.35, -0.8, 1.8), (X0 + 1.1, 2.4, 1.75), lens=34, focus=c2, fstop=2.4)
diorama_cam('c_board2', *sh('board2'), (X0 + 0.85, 1.05, 1.42), (X0 + 0.84, 2.4, 1.38), (X0 + 0.82, 1.25, 1.42), (X0 + 0.84, 2.4, 1.38), lens=30, focus=c3, fstop=2.8)
diorama_cam('c_desk', *sh('desk'), (X0 + 0.75, -1.9, 1.5), (X0 + 0.9, 0.3, 1.72), (X0 + 0.8, -1.5, 1.5), (X0 + 0.92, 0.3, 1.76), lens=28, focus=inv2.head, fstop=2.0)
diorama_cam('c_end', *sh('end'), (0.15, -1.55, 1.5), CT + Vector((0, 0, 0.05)), (0.1, -1.4, 1.47), CT + Vector((0, 0, 0.04)), lens=50, focus=CT + Vector((0, -0.17, 0)), fstop=2.0)
life_pass()
id_finish()
