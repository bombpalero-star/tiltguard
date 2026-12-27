"""Product renders in Blender (bpy). Usage: render.py 01 02 ... ; env SAMPLES, RES"""
import bpy, sys, os, math, glob
from mathutils import Vector
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); STL = ROOT+"/stl/"
C = dict(cream=(.80, .72, .58), amber=(.85, .33, .03), red=(.42, .03, .03), green=(.05, .16, .09), navy=(.03, .07, .16), sand=(.66, .47, .28), white=(.85, .84, .80), terra=(.55, .17, .07), black=(.03, .03, .035), wood=(.30, .16, .07), sage=(.26, .34, .24))
def mat(a, b=None, z=0, tr=0):
    m = bpy.data.materials.new("m"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; p = n["Principled BSDF"]
    p.inputs["Roughness"].default_value = .48; p.inputs["Base Color"].default_value = (*C[a], 1)
    if tr: p.inputs["Transmission Weight"].default_value = tr
    if b:                                                # colour swap at layer height z (local coordinates)
        t = n.new("ShaderNodeTexCoord"); s = n.new("ShaderNodeSeparateXYZ"); g = n.new("ShaderNodeMath"); g.operation = "GREATER_THAN"; g.inputs[1].default_value = z
        x = n.new("ShaderNodeMix"); x.data_type = "RGBA"; x.inputs[6].default_value = (*C[a], 1); x.inputs[7].default_value = (*C[b], 1)
        l.new(t.outputs["Object"], s.inputs[0]); l.new(s.outputs[2], g.inputs[0]); l.new(g.outputs[0], x.inputs[0]); l.new(x.outputs[2], p.inputs["Base Color"])
    return m
def add(f, m, loc=(0, 0, 0), rot=(0, 0, 0), base=True, part=None):
    bpy.ops.wm.stl_import(filepath=STL+f+".stl"); o = bpy.context.object
    if part is not None:                                  # ornament plates hold two halves
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.separate(type="LOOSE"); bpy.ops.object.mode_set(mode="OBJECT")
        a = sorted(bpy.context.selected_objects, key=lambda q: min(v.co.x for v in q.data.vertices)); o = a.pop(part)
        for q in a: bpy.data.objects.remove(q)
        xs = [v.co.x for v in o.data.vertices]; c = (min(xs)+max(xs))/2
        for v in o.data.vertices: v.co.x -= c
    o.data.materials.clear(); o.data.materials.append(m); o.rotation_euler = [math.radians(a) for a in rot]; o.location = loc
    return o
def drop(o, z=0):
    bpy.context.view_layer.update(); o.location.z += z-min((o.matrix_world@v.co).z for v in o.data.vertices); return o
def prim(kind, m, **k):
    getattr(bpy.ops.mesh, f"primitive_{kind}_add")(**k); o = bpy.context.object; o.data.materials.append(m); return o
R90 = (90, 0, 0)
def s01(): add("01_saule_lantern", mat("cream"), rot=(0, 0, 90)); lamp((0, 0, 28), 2.6e5); return 62, 330, 14
def s02(): add("02_zaltys_vase", mat("green"), rot=(0, 0, 12)); return 90, 400, 14
def s03():
    add("03_rasa_planter_outer", mat("terra"), (-62, 0, 0)); add("03_rasa_planter_inner", mat("white"), (-62, 0, 4), (0, 0, -60))
    prim("cylinder", mat("black"), radius=59, depth=2, location=(-62, 0, 90)); add("03_rasa_planter_inner", mat("white"), (88, 20, 0), (0, 0, -90)); return 48, 690, 26
def s04(): add("04_kopos_tray", mat("sand"), rot=(0, 0, 12)); return 8, 390, 42
def s05():
    c = [("red", "cream"), ("cream", "green"), ("navy", "cream"), ("green", "cream"), ("cream", "red"), ("cream", "navy")]
    for i, n in enumerate(["saule", "ausrine", "rozete", "zaltys", "rombas", "eglute"]): add("05_coaster_"+n, mat(*c[i], 3.1), ((i % 3-1)*100, -(i//3)*100+30, 0))
    add("05_coaster_holder", mat("cream"), (0, 135, 0)); add("05_coaster_saule", mat("red", "cream", 3.1), (0, 135, 2.5)); return 6, 640, 52
def s06():
    add("06_vetrunge_base", mat("navy")); o = add("06_vetrunge_vane", mat("red"), rot=R90)
    lo = min(v.co.y for v in o.data.vertices); xs = [v.co.x for v in o.data.vertices if v.co.y < lo+.02]
    o.location = (-28-(min(xs)+max(xs))/2, 2, 3.25-lo); return 72, 440, 10
def s07():
    for k, x, z, c in (("a", -95, 125, "sand"), ("b", 0, 95, "red"), ("c", 92, 130, "sand")):
        a = add("07_sodas_"+k, mat(c), rot=(90, 0, 30), part=0); b = add("07_sodas_"+k, mat(c), rot=(90, 0, 120), part=1)
        t = math.radians(30); a.location = (x-1.2*math.sin(t), 1.2*math.cos(t), z); t += math.pi/2; b.location = (x-1.2*math.sin(t), 1.2*math.cos(t), z)
        top = z+max(v.co.y for v in a.data.vertices); prim("cylinder", mat("black"), radius=.35, depth=300, location=(x, 0, top+148))
    return 112, 520, 4
def s08():
    add("08_egle_base", mat("green")); m = mat("green")
    for f, r in (("a", 25), ("b", 115)):
        o = add("08_egle_tree_"+f, m, rot=(90, 0, r)); drop(o, 3); t = math.radians(r); o.location.x, o.location.y = -1.6*math.sin(t), 1.6*math.cos(t)
    for a in (15, 110, 200, 300):                        # stand-in rings on the dish
        prim("torus", metal(), major_radius=8.5, minor_radius=.9, location=(36*math.cos(math.radians(a)), 36*math.sin(math.radians(a)), 4))
    return 82, 460, 16
def s09():
    add("09_skrynele_box", mat("red"), (-52, 0, 0)); add("09_skrynele_lid", mat("cream"), (-52, 0, 95), (180, 0, 0))
    add("09_skrynele_box", mat("cream"), (52, 10, 0)); o = add("09_skrynele_lid", mat("red"), (62, -62, 0), (112, 0, -8)); drop(o); return 44, 470, 20
def s10(): add("10_zalciu_raktine", mat("green"), (0, 0, 80), R90); wall(); return 84, 330, 16
def s11(): add("11_zirgeliai_number_27", mat("black", "cream", 4.1), (0, 0, 100), R90); wall(); return 102, 370, 5
def metal():
    m = bpy.data.materials.new("g"); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]; p.inputs["Metallic"].default_value = 1; p.inputs["Roughness"].default_value = .2; p.inputs["Base Color"].default_value = (.9, .6, .25, 1); return m
def wall(): W.append(1)
def lamp(loc, e):
    l = bpy.data.lights.new("p", "POINT"); l.energy = e; l.color = (1, .55, .2); l.shadow_soft_size = 5; o = bpy.data.objects.new("p", l); o.location = loc; bpy.context.scene.collection.objects.link(o)
def area(loc, tgt, size, e, col):
    l = bpy.data.lights.new("a", "AREA"); l.size = size; l.energy = e; l.color = col; o = bpy.data.objects.new("a", l); o.location = loc
    o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat("-Z", "Y").to_euler(); bpy.context.scene.collection.objects.link(o)
for k in sys.argv[1:]:
    W = []; bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene
    tz, dist, el = globals()["s"+k](); dark = k == "01"
    b = bpy.data.materials.new("bg"); b.use_nodes = True; q = b.node_tree.nodes["Principled BSDF"]; q.inputs["Roughness"].default_value = .9
    q.inputs["Base Color"].default_value = (.20, .17, .15, 1) if dark else (.62, .57, .50, 1)
    if W: prim("plane", b, size=4000, location=(0, 0, 0), rotation=(math.pi/2, 0, 0))
    else:                                                # seamless backdrop
        Y = 420; r = 180; pr = [(-1500, 0), (Y-r, 0)]+[(Y-r+r*math.sin(a*math.pi/40), r-r*math.cos(a*math.pi/40)) for a in range(1, 21)]+[(Y, 2000)]
        v = [(x, y, z) for y, z in pr for x in (-2500, 2500)]; f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pr)-1)]
        me = bpy.data.meshes.new("b"); me.from_pydata(v, [], f); me.polygons.foreach_set("use_smooth", [True]*len(f)); me.materials.append(b); s.collection.objects.link(bpy.data.objects.new("b", me))
    g = .12 if dark else 1
    area((-420, -330, 520), (0, 0, tz), 260, 5.2e6*g, (1, .93, .84)); area((480, -420, 260), (0, 0, tz), 420, 1.3e6*g, (.86, .92, 1)); 
    if not W: area((200, 330, 480), (0, 0, tz), 160, 2e6*g, (1, .95, .9))
    w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.9, .92, 1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .22*g
    c = bpy.data.cameras.new("c"); c.lens = 60; c.clip_end = 9000; o = bpy.data.objects.new("c", c); e = math.radians(el); d = dist*.98
    az = math.radians(-14 if W else 0); o.location = (math.sin(az)*d*math.cos(e), -d*math.cos(e)*math.cos(az), tz+d*math.sin(e)); o.rotation_euler = (Vector((0, 0, tz))-o.location).to_track_quat("-Z", "Y").to_euler(); s.collection.objects.link(o); s.camera = o
    s.render.engine = "CYCLES"; s.cycles.samples = int(os.environ.get("SAMPLES", 32)); s.cycles.use_denoising = True
    s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Medium High Contrast"
    s.render.resolution_x = s.render.resolution_y = int(os.environ.get("RES", 1000)); s.render.image_settings.file_format = "JPEG"; s.render.image_settings.quality = 90
    s.render.filepath = os.environ.get("OUT", ROOT+"/renders")+f"/{k}.jpg"; bpy.ops.render.render(write_still=True)
