"""STYLE REFERENCE for the page identity (dark miniature diorama documentary). Render: TIMELINE=timeline.json python3 scene.py -- 0.5 $PWD/ref_ 0 299 30,90,150,210,270
Every reel should look like these five frames: case room, evidence board, a location diorama, a respectful close-up, an evidence insert."""
import os, math, random
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'core.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'cinema.py')).read())
exec(open(os.path.join(os.environ['FACTORY'], 'lib', 'identity.py')).read())
random.seed(14)

# ---- case room + investigator at the board
R = case_room(-80)
inv = investigator('inv', (R['x0'] + 1.75, 1.7, 0), face=-0.5, mood='alert')
K(inv.armL, 'rotation_euler', 0, (-1.5, 0, -0.2))
K(inv.head, 'rotation_euler', 0, (0, 0, 0.35))
c1, p1 = pin(R, 'TENT CUT\nFROM INSIDE', (-0.6, 0.35), 'FACT')
c2, p2 = pin(R, 'AVALANCHE\n(SLAB)', (0.35, 0.45), 'THEORY')
c3, p3 = pin(R, 'INFRASOUND\nPANIC', (0.65, -0.35), 'THEORY')
c4, p4 = pin(R, 'MILITARY\nTEST', (-0.35, -0.45), 'THEORY')
c5, p5 = pin(R, '1 FEB 1959', (0.0, 0.0), '?', size=(0.36, 0.2))
mp = map_card((R['x0'] - 1.1, R['board'].y - 0.01, 1.55), 'KHOLAT SYAKHL', rot=(math.pi/2, 0, 0), size=(0.5, 0.38))
for p in (p1, p2, p3, p4): red_string(p5, p)

# ---- location diorama: snowy slope at night, the tent, two hikers with torches (generic figures)
SX = 0.0
SNOW = (0.5, 0.55, 0.66)
ground((SX, 0), (60, 60), col=SNOW)
hills((SX, 40), (40, 6), n=10, col=(0.12, 0.13, 0.17), h=(6, 14), seed=3, snow=(0.6, 0.64, 0.74))
forest((SX - 4, 12), (16, 10), n=40, snow=(0.62, 0.66, 0.76), seed=5)
forest((SX + 9, 22), (14, 8), n=22, snow=(0.62, 0.66, 0.76), seed=6)
rocks((SX + 3, 2), (8, 6), n=10)
tent = empty('tent', (SX - 1.6, 3.0, 0)); tent.rotation_euler = (0, 0, 0.35)
tm = mat('tentc', (0.42, 0.36, 0.25))
for s in (-1, 1): box('tside', (0, s*0.45, 0.45), (3.0, 0.04, 1.05), tm, 0, tent).rotation_euler = (s*0.62, 0, 0)
box('tcut', (0.3, -0.4, 0.5), (0.9, 0.06, 0.04), mat('tcutc', (0.03, 0.03, 0.04)), 0, tent).rotation_euler = (0.62, 0, 0.1)
glow = box('tglow', (0, 0, 0.3), (2.8, 0.5, 0.4), mat('tglowc', (1, 0.7, 0.35), 0.25), 0, tent)
h1 = person('hiker1', (SX + 0.6, 1.2, 0), face=0.4, top='parka_blue', legs='pants_dark', hair='hair_brown', hat='woolhat', skin=0, mood='worried')
h2 = person('hiker2', (SX - 0.4, 0.6, 0), face=-0.3, top='parka_red', legs='pants_grey', hair='hair_blond', hat='hood', skin=4, mood='alert', beard=True)
for h_ in (h1, h2):
    f_ = outfit(h_, ('flashlight',)); K(h_.arms[1], 'rotation_euler', 0, (-1.2, 0, 0))
    bpy.context.view_layer.update(); tp = f_['flashlight'].matrix_world.translation.copy()
    d = (tp - h_.root.location); d.z = 0; d.normalize()
    beam(tp, tp + Vector((d.x*0.2, 0, 0)) + Vector((0, 4.0, -1.2)), r0=0.04, r1=0.9, col=(1, 0.93, 0.75), alpha=0.1)
particles('snow', (SX, 3, 0), (14, 14, 6), n=260, seed=9)
low_fog((SX, 6, 0), (40, 20), col=(0.6, 0.65, 0.8), alpha=0.06)
fog_cards((SX, 14, 0), 40, 6, height=6, n=4, col=(0.12, 0.14, 0.22), alpha=0.12)
sphere('moon', (SX + 25, 90, 45), 5, mat('moonc', (1, 0.97, 0.88)))

# ---- desk insert: documents, photo, map
dk = R['desk']
case_doc((dk.x - 0.35, dk.y - 0.15, dk.z + 0.06), ['SEARCH REPORT', 'TENT FOUND 26 FEB', 'CUT FROM INSIDE', 'NO SIGN OF STRUGGLE', 'FOOTPRINTS: 9 SETS', 'LEADING DOWNHILL'],
         title='CASE 1959/02', rot=(0, 0, 0.12), stamp='CLOSED?')
ph = photo_print((dk.x + 0.15, dk.y - 0.1, dk.z + 0.07), rot=(0, 0, -0.18))
for k in range(4): box('phfig', (-0.09 + k*0.06, -0.02, 0.006), (0.03, 0.07, 0.002), mat(f'phf{k}', (0.3, 0.25, 0.2)), 0, ph)

# ---- shots
diorama_cam('c_room', *sh('room'), (R['x0'] - 0.6, -2.3, 1.75), (R['x0'] + 0.6, 1.8, 1.4), (R['x0'] - 0.4, -1.7, 1.7), (R['x0'] + 0.7, 1.8, 1.45), lens=26, focus=inv.head, fstop=2.2)
diorama_cam('c_board', *sh('board'), (R['x0'] - 0.1, 0.6, 1.8), (R['x0'] + 0.0, 2.4, 1.75), (R['x0'] - 0.05, 0.85, 1.78), (R['x0'] + 0.0, 2.4, 1.75), lens=26, focus=c5, fstop=2.8)
diorama_cam('c_slope', *sh('slope'), (SX + 3.5, -5.0, 2.2), (SX - 0.3, 2.5, 1.0), (SX + 2.8, -4.0, 1.9), (SX - 0.3, 2.5, 1.0), lens=28, focus=h1.head, fstop=1.4)
diorama_cam('c_face', *sh('face'), (SX + 1.35, -0.5, 1.6), (SX + 0.6, 1.2, 1.6), (SX + 1.2, -0.25, 1.62), (SX + 0.6, 1.2, 1.62), lens=40, focus=h1.head, fstop=1.4)
diorama_cam('c_desk', *sh('desk'), (dk.x - 0.1, dk.y - 0.7, dk.z + 1.1), (dk.x - 0.1, dk.y - 0.1, dk.z), (dk.x - 0.1, dk.y - 0.6, dk.z + 1.0), (dk.x - 0.1, dk.y - 0.1, dk.z), lens=26, focus=(dk.x - 0.2, dk.y - 0.12, dk.z + 0.06), fstop=2.0)
life_pass()
id_finish()
