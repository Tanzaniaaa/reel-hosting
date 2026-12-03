"""Cinematic layer for the fast Workbench renderer (EEVEE is ~40 s/frame in the cloud = too slow for a full reel).
exec it AFTER core.py:  exec(open(os.path.join(os.environ['FACTORY'],'lib','cinema.py')).read())
In-scene:  fog_cards, beams (god rays / flashlight / moon shafts), neon, glow_window, particles (dust/rain/snow/embers/fireflies), dof
In post:   cinema_grade(style) -> ffmpeg filter string to append to grade.txt (bloom, vignette, grain, colour look)
"""

def fog_cards(center, width, depth, height=2.5, n=6, col=(0.75, 0.82, 0.95), alpha=0.07, axis='y', drift=0.0):
    """stacked translucent sheets = depth haze. Put them BEHIND the subject only (between subject and back wall), never between
    camera and face; use a dark tint close to the world colour at night. axis: the direction the camera looks along."""
    m = mat(f'fog_{col}_{alpha}', col, alpha)
    out = []
    for i in range(n):
        u = (i + 0.5)/n - 0.5
        if axis == 'y':
            o = box('fog', (center[0], center[1] + u*depth, center[2] + height/2), (width, 0.01, height), m)
        else:
            o = box('fog', (center[0] + u*depth, center[1], center[2] + height/2), (0.01, width, height), m)
        if drift:
            for f in (0, NF):
                o.location.x += drift*(1 if f else 0)*(1 if i % 2 else -1); o.keyframe_insert('location', frame=f)
            lin(o)
        out.append(o)
    return out

def low_fog(center, size, col=(0.6, 0.66, 0.8), alpha=0.07, layers=3):
    """ground mist: flat translucent layers hugging the floor"""
    m = mat(f'mist_{col}_{alpha}', col, alpha)
    return [box('mist', (center[0], center[1], center[2] + 0.08 + k*0.12), (size[0], size[1], 0.01), m) for k in range(layers)]

def beam(start, end, r0=0.05, r1=0.8, col=(1.0, 0.95, 0.7), alpha=0.16, segs=3):
    """light shaft (moonlight through a window, flashlight, street lamp cone): nested translucent cones"""
    s, e = Vector(start), Vector(end); d = e - s; L = d.length
    rot = d.to_track_quat('Z', 'Y').to_euler()
    objs = []
    for k in range(segs):
        f_ = 1 - k*0.25
        me = bpy.data.meshes.new('beam'); bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=False, segments=24, radius1=r0*f_, radius2=r1*f_, depth=L)
        bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new('beam', me); S.collection.objects.link(o)
        me.materials.append(mat(f'beam_{col}_{k}', col, alpha*(0.6 + 0.4*k)))
        o.location = s + d/2; o.rotation_euler = rot; objs.append(o)
    return objs

def neon(body, loc, size, col=(1.0, 0.2, 0.6), rot=None, halo=True):
    """glowing sign: saturated text + soft translucent halo plate behind it (bloom in post makes it glow)"""
    t = text(body, loc, size, mat(f'neon_{col}', col), rot=rot or FACE_NY, extrude=0.02)
    if halo:
        w = size*len(body)*0.62
        hl = box('halo', (loc[0], loc[1] + 0.03, loc[2]), (w*1.15, 0.005, size*1.6), mat(f'halo_{col}', col, 0.18))
        if rot is not None: hl.rotation_euler = (0, 0, rot[2])
    return t

def glow_window(loc, size, col=(1.0, 0.8, 0.45), face='y'):
    """warm lit window (reads as light from inside at night) with a faint halo"""
    sx, sz = size
    if face == 'y':
        box('gwin', loc, (sx, 0.02, sz), mat(f'gwin_{col}', col)); box('gwinh', (loc[0], loc[1] - 0.02, loc[2]), (sx*1.35, 0.01, sz*1.35), mat(f'gwinh_{col}', col, 0.15))
    else:
        box('gwin', loc, (0.02, sx, sz), mat(f'gwin_{col}', col)); box('gwinh', (loc[0] - 0.02, loc[1], loc[2]), (0.01, sx*1.35, sz*1.35), mat(f'gwinh_{col}', col, 0.15))

def particles(kind, center, size, n=60, a=0, b=None, seed=3):
    """kind: dust | rain | snow | embers | fireflies | ash.  Cheap looping keyframes (CYCLES modifier)."""
    b = NF if b is None else b
    rnd = random.Random(seed)
    spec = {'dust': ((1, 0.95, 0.8), 0.6, 0.012, 240, (0.15, 0.15, 0.1)),
            'rain': ((0.75, 0.85, 1.0), 0.5, 0.008, 14, (0, 0, -1)),
            'snow': ((1, 1, 1), 0.9, 0.025, 200, (0.1, 0.05, -1)),
            'embers': ((1, 0.5, 0.1), 1.0, 0.02, 90, (0.1, 0.1, 1)),
            'fireflies': ((0.9, 1, 0.4), 1.0, 0.025, 160, (0.3, 0.3, 0.2)),
            'ash': ((0.5, 0.5, 0.52), 0.9, 0.02, 220, (0.1, 0.1, -0.4))}[kind]
    col, alpha, r, per, vel = spec
    m = mat(f'pt_{kind}', col, alpha)
    out = []
    for i in range(n):
        p = Vector((center[0] + rnd.uniform(-1, 1)*size[0]/2, center[1] + rnd.uniform(-1, 1)*size[1]/2, center[2] + rnd.uniform(0, 1)*size[2]))
        if kind == 'rain':
            o = box('rain', p, (0.008, 0.008, 0.35), m)
        else:
            o = sphere('pt', p, r, m)
        ph = rnd.randint(0, per); pr = per + rnd.randint(-per//5, per//5)
        span = Vector((vel[0]*size[0]*0.3, vel[1]*size[1]*0.3, vel[2]*size[2]))
        if kind in ('dust', 'fireflies'): span = Vector((rnd.uniform(-1, 1)*0.6, rnd.uniform(-1, 1)*0.6, rnd.uniform(-0.3, 0.5)))
        o.location = p; o.keyframe_insert('location', frame=ph)
        o.location = p + span; o.keyframe_insert('location', frame=ph + pr)
        for fc in all_fcurves(o):
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR' if kind in ('rain', 'snow', 'ash', 'embers') else 'BEZIER'
            md = fc.modifiers.new('CYCLES')
            if kind in ('dust', 'fireflies'): md.mode_before = md.mode_after = 'MIRROR'
        if a or b < NF: vis_tree(o, a, b)
        out.append(o)
    return out

def dof(c, target, fstop=2.0):
    """shallow depth of field (Workbench supports it): background softens, subject pops"""
    c.data.dof.use_dof = True; c.data.dof.aperture_fstop = fstop
    if isinstance(target, (tuple, list, Vector)):
        e = empty('focus', Vector(target)); c.data.dof.focus_object = e
    else:
        c.data.dof.focus_object = target

def cinema_finish(world_col=(0.05, 0.07, 0.14), exposure=0.75, shadow=0.45, light_dir=(0.6, -0.4, 0.7), first_cam=None):
    """finish() with deeper shadows and a directional key light (moon / sun) for a more dramatic look"""
    S.display.light_direction = Vector(light_dir).normalized()
    S.display.shadow_shift = 0.05; S.display.shadow_focus = 0.6
    if True:
        for name, f in CAM_SWITCH:
            m = S.timeline_markers.new(name, frame=f); m.camera = CAMS[name]
        S.camera = CAMS[first_cam or CAM_SWITCH[0][0]]
        w = bpy.data.worlds.new('w'); S.world = w; w.color = world_col
        S.render.resolution_x, S.render.resolution_y = 1080, 1920
        S.render.resolution_percentage = int(RES*100)
        S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 92
        S.render.filepath = OUT
        S.view_settings.view_transform = 'Standard'; S.view_settings.exposure = exposure
        S.render.engine = 'BLENDER_WORKBENCH'
        shd = S.display.shading
        shd.light = 'STUDIO'; shd.color_type = 'MATERIAL'; shd.studio_light = 'paint.sl'
        shd.show_shadows = True; shd.shadow_intensity = shadow
        shd.show_cavity = True; shd.cavity_type = 'BOTH'; shd.show_specular_highlight = True
        shd.curvature_ridge_factor = 0.6; shd.curvature_valley_factor = 0.9
        S.display.render_aa = AA if 'AA' in globals() else 'FXAA'
        for c_ in CAMS.values(): c_.data.clip_end = 3000
        if STILLS:
            for f in STILLS:
                S.frame_set(f); S.render.filepath = OUT + '%04d' % f; bpy.ops.render.render(write_still=True)
        else:
            bpy.ops.render.render(animation=True)

# post look (bloom, vignette, grain, colour): see lib/look.py, applied via make_captions(look='night')

# ---------------------------------------------------------------- character upgrades (memorable silhouettes)
def outfit(h, items=(), col=None):
    """add accessories to a Hero/member. items: backpack, scarf, glasses, flashlight, cap, headphones, cape, badge.
    Returns dict of created objects (flashlight returns its tip empty, to aim a beam() from)."""
    out = {}
    c = col or (0.85, 0.2, 0.2)
    m = mat(f'acc_{c}', c)
    if 'backpack' in items:
        out['backpack'] = box('backpack', (0, 0.27, 1.05), (0.5, 0.22, 0.56), mat('pack', (0.2, 0.3, 0.45)), 0.06, h.body)
        box('packflap', (0, 0.39, 1.2), (0.42, 0.03, 0.18), mat('pack2', (0.95, 0.75, 0.2)), 0.02, h.body)
    if 'scarf' in items:
        out['scarf'] = box('scarf', (0, 0, 1.4), (0.66, 0.38, 0.12), m, 0.05, h.body)
        box('scarft', (0.18, -0.2, 1.22), (0.12, 0.04, 0.3), m, 0.03, h.body)
    if 'glasses' in items:
        for sx in (-1, 1): box('lens', (sx*0.1, -0.262, 0.35), (0.15, 0.015, 0.12), mat('glass', (0.6, 0.85, 1.0), 0.5), 0.02, h.head)
        box('bridge', (0, -0.262, 0.36), (0.06, 0.015, 0.02), C['ink'], 0, h.head)
    if 'cap' in items:
        out['cap'] = box('cap', (0, 0.0, 0.58), (0.54, 0.54, 0.14), m, 0.06, h.head)
        box('visor', (0, -0.33, 0.53), (0.42, 0.22, 0.04), m, 0.02, h.head)
    if 'headphones' in items:
        box('hpband', (0, 0, 0.62), (0.6, 0.08, 0.06), C['ink'], 0.02, h.head)
        for sx in (-1, 1): box('hpcup', (sx*0.28, 0, 0.32), (0.08, 0.2, 0.22), m, 0.04, h.head)
    if 'cape' in items:
        out['cape'] = box('cape', (0, 0.22, 0.85), (0.66, 0.04, 1.0), m, 0.02, h.body)
    if 'badge' in items:
        box('badge', (0.17, -0.18, 1.2), (0.1, 0.02, 0.1), C['gold'], 0.01, h.body)
    if 'flashlight' in items:
        cyl('flash', (0, 0, -0.72), 0.06, 0.3, C['steel'], parent=h.arms[1], verts=12)   # along the arm: raise the arm to aim
        out['flashlight'] = empty('flashtip', (0, 0, -0.88), h.arms[1])
    return out
