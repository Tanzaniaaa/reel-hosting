"""THE PAGE IDENTITY: "dark miniature diorama" documentary look.  exec AFTER core.py and cinema.py:
    exec(open(os.path.join(os.environ['FACTORY'],'lib','identity.py')).read())

Every reel is built from these pieces so every episode looks like the same series:
  person()        respectful period figure (muted clothes, calm small eyes, brows for emotion; never cartoon grins)
  investigator()  the page mascot (orange hoodie + green beanie) - ONLY in the case room, never inside the real events
  case_room()     the investigator's dark office: desk lamp, evidence board, red string, files, rain window
  pin()           pin a card on the evidence board (kind: FACT / WITNESS / THEORY / LEGEND / ?)
  case_doc(), photo_print(), map_card()   evidence inserts (typed documents, period photos, maps with a red marker)
  ground(), hills(), forest(), rocks(), sea(), buildings()  environment kit (miniature-model style)
  diorama_cam()   house camera: shallow tilt-shift focus + slow drift  (use on EVERY shot)
  id_finish()     the house render settings (moonlit key, deep shadows, cavity)  - always this, never finish()
Post look: make_captions(look='case', case=..., labels=..., end_stamp='UNSOLVED') - see captions.py.
"""

# ---------------------------------------------------------------- house palette (muted, night)
P = dict(
    coat_brown=(0.32, 0.22, 0.15), coat_grey=(0.33, 0.34, 0.36), coat_navy=(0.12, 0.16, 0.26), coat_olive=(0.27, 0.29, 0.18),
    coat_wine=(0.36, 0.12, 0.13), coat_cream=(0.72, 0.66, 0.55), parka_red=(0.55, 0.15, 0.12), parka_blue=(0.18, 0.28, 0.45),
    shirt_white=(0.82, 0.8, 0.74), pants_dark=(0.12, 0.12, 0.14), pants_brown=(0.25, 0.18, 0.12), pants_grey=(0.3, 0.3, 0.32),
    hair_black=(0.06, 0.05, 0.05), hair_brown=(0.25, 0.15, 0.08), hair_blond=(0.7, 0.56, 0.3), hair_grey=(0.6, 0.6, 0.62),
    hair_red=(0.5, 0.2, 0.08),
)
SKINS = [(0.93, 0.74, 0.58), (0.82, 0.6, 0.44), (0.62, 0.42, 0.28), (0.42, 0.28, 0.18), (0.96, 0.82, 0.7)]

def _m(name, col, alpha=1.0): return mat(name, tuple(col), alpha)

def person(name, loc, face=0.0, top='coat_grey', legs='pants_dark', hair='hair_brown', skin=0, hat=None, coat=True,
           mood='calm', sit=False, scale=1.0, beard=False, glasses=False, long_hair=False):
    """A respectful, generic period figure. mood: calm | worried | sad | alert (brows carry the emotion; small calm eyes,
    a small nose, a thin mouth - never cartoon grins or frowns).  hat: None | fedora | cap | woolhat | hood | captain | scarf
    Returns the Hero rig (.root .head .arms .legs .eyes .mouth) so walk()/shock()/talk()/set_brows() work. Don't use set_face on it."""
    h = Hero(name, loc, face=face, sit=sit)
    h.root.scale = (scale,)*3
    cT = _m(f'p_{top}', P.get(top, top) if isinstance(top, str) else top)
    cL = _m(f'p_{legs}', P.get(legs, legs) if isinstance(legs, str) else legs)
    cH = _m(f'p_{hair}', P.get(hair, hair) if isinstance(hair, str) else hair)
    cS = _m(f'skin{skin}', SKINS[skin % len(SKINS)])
    shoe = _m('p_shoe', (0.1, 0.08, 0.07))
    for ob in list(h.root.children_recursive):
        if ob.type != 'MESH' or not ob.material_slots or not ob.material_slots[0].material: continue
        nm = ob.material_slots[0].material.name; sl = ob.material_slots[0]; sl.link = 'OBJECT'
        if nm in ('hood', 'hood2'): sl.material = cT
        elif nm == 'pants': sl.material = cL
        elif nm == 'beanie': sl.material = cH
        elif nm == 'skin': sl.material = cS
        elif nm == 'shoe': sl.material = shoe
    for ob in list(h.root.children_recursive):
        if ob.name.startswith(('pom', 'pocket', 'shine')): bpy.data.objects.remove(ob, do_unlink=True)
    # calmer, smaller eyes (documentary, not cartoon): each eye sits under a scaled socket so blinks still work
    for e in h.eyes:
        sock = empty('socket', e.location.copy(), h.head); sock.scale = (0.62, 1.0, 0.62)
        e.parent = sock; e.location = (0, 0, 0)
    h.mouth.scale = (0.75, 1, 0.55)
    box('nose', (0, -0.258, 0.255), (0.05, 0.03, 0.065), cS, 0.015, h.head)
    h.beanie_hair = [o for o in h.head.children if o.name.startswith('beanie')]
    for o in h.beanie_hair: o.scale = (1.0, 1.0, 0.55); o.location.z = 0.56
    if long_hair: box('hairback', (0, 0.17, 0.26), (0.54, 0.2, 0.56), cH, 0.05, h.head)
    if coat:
        box('coat', (0, 0, 0.82), (0.66, 0.38, 0.5), cT, 0.04, h.body)
        box('collar', (0, -0.02, 1.36), (0.5, 0.36, 0.1), cT, 0.03, h.body)
        box('btn', (0, -0.195, 1.0), (0.04, 0.01, 0.4), _m('p_btn', (0.08, 0.07, 0.06)), 0, h.body)
    if beard: box('beard', (0, -0.24, 0.12), (0.44, 0.06, 0.2), cH, 0.04, h.head)
    if glasses:
        for sx in (-1, 1): box('lens', (sx*0.1, -0.26, 0.35), (0.13, 0.012, 0.1), _m('p_glass', (0.7, 0.8, 0.9), 0.35), 0.02, h.head)
        box('bridge', (0, -0.262, 0.36), (0.06, 0.012, 0.015), C['ink'], 0, h.head)
    hatm = _m('p_hat', (0.1, 0.09, 0.09))
    if hat == 'fedora':
        box('brim', (0, 0, 0.58), (0.72, 0.72, 0.04), hatm, 0.02, h.head); box('crown', (0, 0, 0.68), (0.48, 0.48, 0.2), hatm, 0.05, h.head)
        box('band', (0, 0, 0.62), (0.49, 0.49, 0.05), _m('p_band', (0.35, 0.1, 0.08)), 0.01, h.head)
    elif hat == 'cap':
        box('cap', (0, 0, 0.6), (0.54, 0.54, 0.12), hatm, 0.05, h.head); box('visor', (0, -0.33, 0.56), (0.44, 0.2, 0.03), hatm, 0.01, h.head)
    elif hat == 'woolhat':
        box('wool', (0, 0, 0.6), (0.56, 0.56, 0.2), _m('p_wool', (0.45, 0.42, 0.38)), 0.07, h.head)
    elif hat == 'hood':
        box('hoodback', (0, 0.12, 0.32), (0.62, 0.36, 0.66), cT, 0.1, h.head); box('hoodtop', (0, -0.08, 0.6), (0.62, 0.5, 0.14), cT, 0.05, h.head)
        for sx in (-1, 1): box('hoodside', (sx*0.29, -0.08, 0.32), (0.07, 0.42, 0.62), cT, 0.03, h.head)
        fur = _m('p_fur', (0.62, 0.57, 0.5))
        box('furtop', (0, -0.31, 0.6), (0.62, 0.06, 0.1), fur, 0.04, h.head)
        for sx in (-1, 1): box('furside', (sx*0.3, -0.3, 0.32), (0.08, 0.06, 0.6), fur, 0.03, h.head)
    elif hat == 'captain':
        box('ccap', (0, 0, 0.62), (0.56, 0.56, 0.14), _m('p_navyhat', (0.06, 0.08, 0.15)), 0.04, h.head)
        box('cvisor', (0, -0.33, 0.56), (0.46, 0.2, 0.03), C['ink'], 0.01, h.head); box('cbadge', (0, -0.285, 0.64), (0.1, 0.01, 0.06), C['gold'], 0, h.head)
    elif hat == 'scarf':
        box('scarf', (0, 0, 1.4), (0.66, 0.38, 0.12), _m('p_scarf', (0.45, 0.12, 0.1)), 0.05, h.body)
    h.brows = []
    tilt = {'calm': 0.0, 'worried': 0.35, 'sad': 0.35, 'alert': -0.25}[mood]
    for sx in (-1, 1):
        b = box('brow', (sx*0.1, -0.258, 0.46), (0.12, 0.03, 0.025), cH if hat != 'hood' else C['ink'], 0.008, h.head)
        b.rotation_euler = (0, sx*tilt, 0); h.brows.append(b)
    return h

def set_brows(h, f, mood):
    tilt = {'calm': 0.0, 'worried': 0.35, 'sad': 0.35, 'alert': -0.25}[mood]
    for b, sx in zip(h.brows, (-1, 1)): K(b, 'rotation_euler', f, (0, sx*tilt, 0))

def investigator(name, loc, face=0.0, mood='calm'):
    """THE MASCOT: orange hoodie, green beanie. Case room only (opening/closing beats, the theories board)."""
    h = Hero(name, loc, face=face)
    face_kit(h, 'flat')
    h.brows = []
    for sx in (-1, 1):
        b = box('brow', (sx*0.1, -0.258, 0.47), (0.12, 0.03, 0.025), C['ink'], 0.008, h.head); h.brows.append(b)
    set_brows(h, 0, mood)
    return h

# ---------------------------------------------------------------- evidence inserts
PAPERC = _m('id_paper', (0.86, 0.82, 0.7)); TYPE = _m('id_type', (0.1, 0.09, 0.08)); STAMP = _m('id_stamp', (0.7, 0.08, 0.06))
def case_doc(loc, lines, title=None, rot=(0, 0, 0), size=(0.42, 0.56), stamp=None, parent=None):
    """typed document lying flat (readable from +Z). lines: list of short strings (<= 26 chars)."""
    d = empty('doc', loc, parent); d.rotation_euler = rot
    box('docp', (0, 0, 0), (size[0], size[1], 0.004), PAPERC, 0, d)
    y = size[1]/2 - 0.07
    if title:
        text(title, (0, y, 0.004), 0.034, TYPE, rot=(0, 0, 0), parent=d, extrude=0.0005); y -= 0.06
        box('rule', (0, y + 0.02, 0.0035), (size[0]*0.8, 0.003, 0.001), TYPE, 0, d)
    for ln in lines:
        text(ln, (0, y, 0.004), 0.024, TYPE, rot=(0, 0, 0), parent=d, extrude=0.0005); y -= 0.042
    if stamp:
        s = text(stamp, (0.06, -size[1]/2 + 0.09, 0.0045), 0.05, STAMP, rot=(0, 0, 0.25), parent=d, extrude=0.0005)
    return d

def photo_print(loc, rot=(0, 0, 0), size=(0.3, 0.22), tone=(0.5, 0.42, 0.32), parent=None):
    """an old photo (sepia card). Put tiny figures/props on it at z=0.006 (children of the returned empty)."""
    p = empty('photo', loc, parent); p.rotation_euler = rot
    box('phb', (0, 0, 0), (size[0] + 0.03, size[1] + 0.03, 0.004), PAPERC, 0, p)
    box('phi', (0, 0, 0.003), (size[0], size[1], 0.002), _m(f'sep{tone}', tone), 0, p)
    return p

def map_card(loc, label, marker=(0.05, 0.03), rot=(0, 0, 0), size=(0.5, 0.38), parent=None):
    """an old map with contour blobs, a dashed route and a red marker + label"""
    m = empty('map', loc, parent); m.rotation_euler = rot
    box('mapp', (0, 0, 0), (size[0], size[1], 0.004), _m('id_map', (0.78, 0.74, 0.6)), 0, m)
    rnd = random.Random(len(label))
    for k in range(9):
        r = rnd.uniform(0.03, 0.09)
        cyl('contour', (rnd.uniform(-0.2, 0.2)*size[0]/0.5, rnd.uniform(-0.15, 0.15)*size[1]/0.38, 0.003), r, 0.002, _m('id_cont', (0.62, 0.6, 0.45)), parent=m)
    for k in range(8):
        u = k/8
        box('route', (lerp(-0.18, marker[0], u), lerp(-0.12, marker[1], u) + 0.02*math.sin(u*9), 0.004), (0.018, 0.006, 0.001), STAMP, 0, m)
    cyl('pinm', (marker[0], marker[1], 0.006), 0.014, 0.004, STAMP, parent=m)
    text(label, (marker[0], marker[1] - 0.045, 0.005), 0.026, TYPE, rot=(0, 0, 0), parent=m, extrude=0.0005)
    return m

# ---------------------------------------------------------------- the case room (investigator's office)
LABEL_COL = {'FACT': (0.85, 0.82, 0.7), 'WITNESS': (0.75, 0.82, 0.9), 'THEORY': (0.95, 0.85, 0.45), 'LEGEND': (0.8, 0.7, 0.9), '?': (0.9, 0.6, 0.55)}
def case_room(x0=-80.0):
    """dark office at x0. Board on the back wall (y=+2.4) facing -Y, desk in front. Returns anchors."""
    R = {}
    wall = _m('cr_wall', (0.14, 0.12, 0.11)); wood = _m('cr_wood', (0.22, 0.13, 0.08)); cork = _m('cr_cork', (0.45, 0.32, 0.2))
    box('cr_floor', (x0, 0, -0.04), (7, 7, 0.08), _m('cr_floor', (0.1, 0.07, 0.05)))
    box('cr_back', (x0, 2.5, 1.7), (7, 0.1, 3.4), wall); box('cr_left', (x0 - 3.0, 0, 1.7), (0.1, 7, 3.4), wall)
    box('cr_right', (x0 + 3.0, 0, 1.7), (0.1, 7, 3.4), wall); box('cr_ceil', (x0, 0, 3.4), (7, 7, 0.1), wall)
    box('cr_board', (x0, 2.42, 1.75), (3.2, 0.05, 1.7), cork, 0.01); box('cr_bframe', (x0, 2.44, 1.75), (3.35, 0.04, 1.85), wood)
    R['board'] = Vector((x0, 2.39, 1.75))
    # window with rain (left wall)
    box('cr_win', (x0 - 2.94, 0.6, 1.9), (0.02, 1.2, 1.3), _m('cr_night', (0.08, 0.12, 0.22))); box('cr_winf', (x0 - 2.93, 0.6, 1.9), (0.04, 1.32, 1.42), wood)
    box('cr_winm', (x0 - 2.92, 0.6, 1.9), (0.04, 0.05, 1.3), wood)
    beam((x0 - 2.9, 0.6, 2.2), (x0 - 0.6, 0.2, 0.0), r0=0.45, r1=1.3, col=(0.55, 0.7, 1.0), alpha=0.06)
    for k in range(30):
        d = box('cr_drop', (x0 - 2.92, random.uniform(0.1, 1.1), 2.5), (0.01, 0.012, 0.09), _m('cr_dropc', (0.6, 0.7, 0.9)))
        per = random.randint(10, 18); ph = random.randint(0, per)
        d.location.z = 2.5; d.keyframe_insert('location', index=2, frame=ph); d.location.z = 1.3; d.keyframe_insert('location', index=2, frame=ph + per)
        for fc in all_fcurves(d):
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
            fc.modifiers.new('CYCLES')
    # desk, lamp, files, typewriter, mug
    box('cr_desk', (x0, 0.9, 0.76), (2.2, 1.0, 0.08), wood, 0.02)
    for sx in (-1, 1): box('cr_dleg', (x0 + sx*1.0, 0.9, 0.38), (0.1, 0.9, 0.76), wood)
    R['desk'] = Vector((x0, 0.9, 0.8))
    box('cr_lampb', (x0 + 0.75, 1.1, 0.82), (0.2, 0.2, 0.04), C['gold']); cyl('cr_lamps', (x0 + 0.75, 1.1, 1.05), 0.015, 0.45, C['gold'], verts=8)
    box('cr_shade', (x0 + 0.62, 1.05, 1.3), (0.45, 0.18, 0.1), _m('cr_green', (0.08, 0.35, 0.2)), 0.04)
    box('cr_bulb', (x0 + 0.62, 1.05, 1.24), (0.38, 0.12, 0.02), _m('cr_warm', (1.0, 0.8, 0.45)))
    beam((x0 + 0.62, 1.05, 1.22), (x0 + 0.35, 0.95, 0.8), r0=0.18, r1=0.7, col=(1.0, 0.82, 0.5), alpha=0.12)
    for k in range(4):
        box('cr_folder', (x0 - 0.55 + k*0.03, 0.95, 0.81 + k*0.02), (0.5, 0.36, 0.015), _m(f'cr_fold{k%2}', [(0.75, 0.6, 0.35), (0.6, 0.48, 0.28)][k % 2])).rotation_euler = (0, 0, 0.1*k)
    cyl('cr_mug', (x0 + 0.35, 0.7, 0.86), 0.05, 0.12, _m('cr_mugc', (0.5, 0.15, 0.12)))
    box('cr_tw', (x0 - 0.1, 1.15, 0.88), (0.45, 0.35, 0.16), _m('cr_twc', (0.08, 0.08, 0.09)), 0.04)
    box('cr_chair', (x0, 0.2, 0.48), (0.6, 0.55, 0.08), wood, 0.02); box('cr_chairb', (x0, -0.05, 0.85), (0.6, 0.08, 0.7), wood, 0.02)
    # shelves + boxes of old cases
    for k in range(3):
        box('cr_shelf', (x0 + 2.5, 1.4, 0.6 + k*0.7), (0.8, 1.6, 0.05), wood)
        for j in range(4): box('cr_box', (x0 + 2.5, 0.85 + j*0.38, 0.8 + k*0.7), (0.5, 0.34, 0.32), _m('cr_boxc', (0.5, 0.38, 0.24)), 0.02)
    sphere('cr_ceilbulb', (x0, 0.5, 3.1), 0.08, _m('cr_warm', (1.0, 0.8, 0.45)))
    particles('dust', (x0, 1.2, 0.6), (4, 3, 2.4), n=70, seed=77)
    R['x0'] = x0
    return R

def pin(R, text_body, uv, kind='FACT', size=(0.42, 0.3), photo=False):
    """pin a card on the board. uv in -1..1 across the board. kind sets the card colour + small label."""
    x = R['board'].x + uv[0]*1.4; z = R['board'].z + uv[1]*0.7
    c = empty('card', (x, R['board'].y, z))
    box('cardp', (0, 0, 0), (size[0], size[1], 0.004), _m(f'card_{kind}', LABEL_COL.get(kind, (0.85, 0.82, 0.7))), 0, c)
    text(kind, (0, size[1]/2 - 0.04, 0.004), 0.03, STAMP, rot=(0, 0, 0), parent=c, extrude=0.0005)
    for k, ln in enumerate(text_body.split('\n')):
        text(ln, (0, size[1]/2 - 0.1 - k*0.055, 0.004), 0.04, TYPE, rot=(0, 0, 0), parent=c, extrude=0.0005)
    sphere('pinhead', (0, size[1]/2 - 0.015, 0.01), 0.018, STAMP, parent=c)
    c.rotation_euler = (math.pi/2, random.uniform(-0.05, 0.05), 0)   # +X rot 90: faces -Y (readable from the desk side)
    return c, Vector((x, R['board'].y - 0.02, z + size[1]/2 - 0.015))

def red_string(p0, p1, segs=8):
    """red thread between two pin points (slight sag)"""
    m = _m('id_string', (0.75, 0.05, 0.04))
    for k in range(segs):
        a, b = Vector(p0).lerp(Vector(p1), k/segs), Vector(p0).lerp(Vector(p1), (k + 1)/segs)
        sag = lambda u: 0.05*math.sin(math.pi*u)
        a.z -= sag(k/segs); b.z -= sag((k + 1)/segs)
        d = b - a; o = box('string', (a + b)/2, (0.008, 0.008, d.length), m)
        o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()

# ---------------------------------------------------------------- environment kit (miniature-model style)
def cone_(name, loc, r, depth, m, segs=10):
    me = bpy.data.meshes.new('cone'); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=r, radius2=0.0, depth=depth)
    bm.to_mesh(me); bm.free(); me.materials.append(m)
    return _link(name, me, loc, None, None)

def ground(center, size, col=(0.12, 0.13, 0.12), z=0.0):
    return box('ground', (center[0], center[1], z - 0.05), (size[0], size[1], 0.1), _m(f'gr{col}', col))

def hills(center, spread, n=12, col=(0.14, 0.15, 0.18), h=(4, 12), seed=1, snow=None):
    """distant mountain/hill silhouettes (cones) - backgrounds"""
    rnd = random.Random(seed); out = []
    for k in range(n):
        r = rnd.uniform(*h); x = center[0] + rnd.uniform(-1, 1)*spread[0]; y = center[1] + rnd.uniform(-1, 1)*spread[1]
        out.append(cone_('hill', (x, y, r*0.45), r*1.3, r, _m(f'hill{col}', col), segs=7))
        if snow: cone_('hillsnow', (x, y, r*0.45 + r*0.32), r*0.45, r*0.36, _m(f'hs{snow}', snow), segs=7)
    return out

def forest(center, size, n=40, seed=2, col=(0.06, 0.14, 0.1), snow=None, avoid=None, s=(0.8, 1.6)):
    rnd = random.Random(seed)
    for k in range(n):
        x = center[0] + rnd.uniform(-0.5, 0.5)*size[0]; y = center[1] + rnd.uniform(-0.5, 0.5)*size[1]
        if avoid and (Vector((x, y)) - Vector(avoid[0])).length < avoid[1]: continue
        sc = rnd.uniform(*s)
        cyl('trunk', (x, y, 0.4*sc), 0.08*sc, 0.8*sc, _m('id_trunk', (0.14, 0.09, 0.06)), verts=6)
        for j, (r_, z_) in enumerate(((1.0, 1.2), (0.75, 1.9), (0.5, 2.5))):
            cone_('pine', (x, y, z_*sc), r_*sc, 1.2*sc, _m(f'pine{col}', col), segs=8)
            if snow: cone_('pinesnow', (x, y, z_*sc + 0.22*sc), r_*sc*0.55, 0.5*sc, _m(f'ps{snow}', snow), segs=8)

def rocks(center, size, n=20, seed=3, col=(0.25, 0.25, 0.27)):
    rnd = random.Random(seed)
    for k in range(n):
        s_ = rnd.uniform(0.15, 0.6)
        r = box('rock', (center[0] + rnd.uniform(-0.5, 0.5)*size[0], center[1] + rnd.uniform(-0.5, 0.5)*size[1], s_*0.3),
                (s_, s_*rnd.uniform(0.7, 1.3), s_*0.7), _m(f'rock{col}', col), s_*0.25)
        r.rotation_euler = (rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), rnd.uniform(0, 3))

def sea(center, size, col=(0.06, 0.1, 0.16), waves=60, seed=4):
    """dark sea plane + animated wave caps"""
    box('sea', (center[0], center[1], -0.05), (size[0], size[1], 0.1), _m(f'sea{col}', col))
    rnd = random.Random(seed); wm = _m('id_wave', (0.35, 0.42, 0.5), 0.7)
    for k in range(waves):
        w = box('wave', (center[0] + rnd.uniform(-0.5, 0.5)*size[0], center[1] + rnd.uniform(-0.5, 0.5)*size[1], 0.0), (rnd.uniform(0.6, 2.0), 0.08, 0.05), wm, 0.02)
        per = rnd.randint(50, 90); ph = rnd.randint(0, per)
        w.location.z = -0.06; w.keyframe_insert('location', index=2, frame=ph); w.location.z = 0.04; w.keyframe_insert('location', index=2, frame=ph + per//2)
        w.location.z = -0.06; w.keyframe_insert('location', index=2, frame=ph + per)
        for fc in all_fcurves(w): fc.modifiers.new('CYCLES')

def buildings(center, n=8, seed=5, col=(0.16, 0.14, 0.15), lit=0.4, spacing=3.2, depth=4.0, height=(3, 7), face='y'):
    """a row of simple houses/buildings with some warm lit windows (facing -Y)"""
    rnd = random.Random(seed)
    for k in range(n):
        w = spacing*0.9; h_ = rnd.uniform(*height); x = center[0] + (k - n/2)*spacing; y = center[1]
        box('bld', (x, y, h_/2), (w, depth, h_), _m(f'bld{col}', col))
        cone_('roof', (x, y, h_ + 0.6), w*0.75, 1.2, _m('id_roof', (0.09, 0.08, 0.09)), segs=4).rotation_euler = (0, 0, math.pi/4)
        for r_ in range(int(h_//1.4)):
            for cx in (-0.25, 0.25):
                lit_ = rnd.random() < lit
                box('bwin', (x + cx*w, y - depth/2 - 0.01, 1.0 + r_*1.3), (0.4, 0.02, 0.55),
                    _m('id_winlit' if lit_ else 'id_windark', (1.0, 0.75, 0.4) if lit_ else (0.05, 0.06, 0.09)))

# ---------------------------------------------------------------- house camera + render settings
def diorama_cam(name, a, b, frm0, to0, frm1, to1, lens=35, focus=None, fstop=1.6, n=6):
    """THE camera language: slow eased drift on every shot + shallow 'miniature' focus. Returns the camera."""
    c = cam(name, lens); campath(c, a, b, frm0, to0, frm1, to1, n=n)
    dof(c, focus if focus is not None else to1, fstop)
    CAM_SWITCH.append((name, a)); return c

def id_finish(world_col=(0.025, 0.03, 0.05), exposure=0.62, light_dir=(-0.45, -0.35, 0.8)):
    """the house render: moonlit key light, deep shadows, strong cavity. Always use this (never finish())."""
    cinema_finish(world_col=world_col, exposure=exposure, shadow=0.55, light_dir=light_dir)
