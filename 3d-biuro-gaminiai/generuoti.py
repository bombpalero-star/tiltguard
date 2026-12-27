"""Paleidimas: python3 generuoti.py [J03 N12 ...]  -> stl/, stl-2-spalvos/, gaminiai.json"""
import json, os, shutil, sys, traceback
from multiprocessing import Pool
import numpy as np, trimesh
import juodeliai, nica
from lib3d import H, M
def save(m, p):
    k = m.to_mesh(); trimesh.Trimesh(k.vert_properties[:, :3], k.tri_verts, process=False).export(p)
def one(a):
    grp, i = a; fn, slug, name, c1, c2 = grp_items(grp)[i]
    try:
        r = fn(); body, txt = r[0], r[1]; cut = r[2] if len(r) > 2 else (txt if slug in ("viziciu-dezute-su-dangteliu", "mini-padeklas") else None)
        inl = cut is not None
        full = body - cut if inl else body + txt
        if len(r) > 2: full = full + txt; txt = txt + cut
        z = full.bounding_box(); c = (-(z[0]+z[3])/2, -(z[1]+z[4])/2, -z[2])
        full, body, txt = (o.translate(c) for o in (full, body, txt)); only = body - txt
        code = ("J" if grp == 0 else "N") + f"{i+1:02d}"; f = f"{code}_{slug}"; d = ("juodeliai", "nica")[grp]
        for s in ("stl", "stl-2-spalvos"): os.makedirs(f"{H}/{s}/{d}", exist_ok=True)
        full = full.simplify(.002)
        save(full, f"{H}/stl/{d}/{f}.stl"); save(only, f"{H}/stl-2-spalvos/{d}/{f}__1-korpusas.stl"); save(txt, f"{H}/stl-2-spalvos/{d}/{f}__2-tekstas.stl")
        b = full.bounding_box(); t = trimesh.load(f"{H}/stl/{d}/{f}.stl")
        n, ar, zc = t.face_normals, t.area_faces, t.triangles[:, :, 2]
        dn = (n[:, 2] < -.72) & (zc.min(1) > .25)
        return dict(kodas=code, failas=f, imone=d, pavadinimas=name, korpusas=c1, tekstas=c2, x=round(b[3], 1)*2, y=round(b[4], 1)*2, z=round(b[5], 1),
            tikr=dict(sandarus=bool(t.is_watertight), dalys=len([p for p in full.decompose() if p.volume() > .5]), kontaktas_mm2=round(float(ar[(zc.max(1) < .02)].sum())), kabantis_mm2=round(float(ar[dn].sum())), z_kab=round(float(zc[dn].min()), 1) if dn.any() else None, trikampiai=len(t.faces)))
    except Exception: return dict(kodas=f"{grp}-{i+1}", klaida=traceback.format_exc()[-700:])
def grp_items(g): return (juodeliai, nica)[g].ITEMS
if __name__ == "__main__":
    want = set(sys.argv[1:]); jobs = [(g, i) for g in (0, 1) for i in range(22) if not want or f"{'JN'[g]}{i+1:02d}" in want]
    if not want:
        for s in ("stl", "stl-2-spalvos"): shutil.rmtree(f"{H}/{s}", ignore_errors=True)
    with Pool(4) as p: res = p.map(one, jobs, 1)
    for r in res: print(r["klaida"] if "klaida" in r else f'{r["failas"]:42} {r["x"]:.0f}x{r["y"]:.0f}x{r["z"]:.0f} {r["tikr"]}')
    if want:
        new = {r["kodas"]: r for r in res}; res = [new.get(r["kodas"], r) for r in json.load(open(f"{H}/gaminiai.json"))]
    json.dump(res, open(f"{H}/gaminiai.json", "w"), ensure_ascii=False, indent=1)
