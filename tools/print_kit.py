#!/usr/bin/env python3
"""Shared helpers for the 3D-printed parts: simple solids, 3MF export, print checks, a test slice and preview pictures.

    pip install -r tools/requirements-3d.txt        (needed)
    apt-get install prusa-slicer                     (optional: the test slice)

Used by make_hole02_print.py, make_hole03_print.py, make_hole04_print.py, make_hole07_print.py and make_statue.py.
Everything here is in mm, z up, the print bed at z = 0.

One 3MF file is one plate, already laid out for the team's Bambu Lab H2C. `plate()` checks it (closed solid, fits the
bed, stands on enough plastic, how much hangs in the air), writes it, and test-slices it. The slice is PrusaSlicer with
H2C-like limits (PROFILES below), so its hours and grams are an estimate: Bambu Studio's own slice is the real number.
"""
import hashlib, json, math, os, re, shutil, subprocess, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor

import manifold3d as mf
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "for-the-printer")
BED = (330.0, 320.0, 325.0)          # H2C: the whole bed (spec sheet: docs/printer-h2c.md)
ROOM = (281.0, 312.0, 322.0)         # what a plate may use, and
CENTRE = (175.0, 160.0)              # where its middle goes. Neither nozzle reaches the whole bed; the strip both reach is 300
                                     # wide (spec sheet), at x = 25 to 325 by Claude's reading (not confirmed for the H2C)
SCREW_D, SCREW_CLEAR = 3.4, 4.5      # pilot hole for a 4 mm wood screw; clearance hole for the same screw
mf.set_circular_segments(96)


# ------------------------------------------------------------------ simple solids
def box(x0, x1, y0, y1, z0, z1):
    return mf.Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def cyl(x, y, z0, z1, d, d2=None):
    return mf.Manifold.cylinder(z1 - z0, d / 2, (d if d2 is None else d2) / 2).translate((x, y, z0))


def prism(poly, z0, z1):
    """A 2D outline (list of (x, y), or a CrossSection) pulled up from z0 to z1."""
    cs = poly if isinstance(poly, mf.CrossSection) else mf.CrossSection([np.asarray(poly, dtype=float)], mf.FillRule.NonZero)
    return cs.extrude(z1 - z0).translate((0, 0, z0))


def round_rect(x0, x1, y0, y1, r):
    """A rectangle with rounded corners, as a CrossSection."""
    r = min(r, (x1 - x0) / 2 - 0.01, (y1 - y0) / 2 - 0.01)
    c = mf.CrossSection.square((x1 - x0 - 2 * r, y1 - y0 - 2 * r)).translate((x0 + r, y0 + r))
    return c.offset(r, mf.JoinType.Round, 2.0, 48)


def union(parts):
    return mf.Manifold.batch_boolean(list(parts), mf.OpType.Add)


def on_bed(m):
    b = m.bounding_box()
    return m.translate((0, 0, -b[2]))


def from_sdf(f, lo, hi, pitch, tol=0.04):
    """A solid from a signed distance function f(X, Y, Z) (mm, negative inside). A true distance, not yes/no cubes,
    so its surface comes out smooth with no stair-steps."""
    from skimage.measure import marching_cubes
    ax = [np.arange(a - 2 * pitch, b + 3 * pitch, pitch, dtype=np.float32) for a, b in zip(lo, hi)]
    F = f(*np.meshgrid(*ax, indexing="ij", sparse=True)).astype(np.float32)
    F = np.pad(F[1:-1, 1:-1, 1:-1], 1, constant_values=pitch)
    v, t, _, _ = marching_cubes(F, 0.0)
    m = mf.Manifold(mf.Mesh(vert_properties=(v * pitch + [a[0] for a in ax]).astype(np.float32), tri_verts=t.astype(np.uint32)))
    assert m.status() == mf.Error.NoError, m.status()
    if m.volume() < 0:
        m = mf.Manifold(mf.Mesh(vert_properties=(v * pitch + [a[0] for a in ax]).astype(np.float32), tri_verts=t[:, ::-1].astype(np.uint32)))
    return m.simplify(tol)


def arrays(man):
    mm = man.to_mesh()
    return np.asarray(mm.vert_properties)[:, :3].astype(float), np.asarray(mm.tri_verts).astype(int)


# ------------------------------------------------------------------ 3MF
def write_3mf(path, objects, title, designer="Countdown mini golf team", licence="Made for the team's own course"):
    """Minimal 3MF: one object per (name, solid), the group centred on the H2C's bed and resting on it."""
    meshes = [(n, *arrays(m)) for n, m in objects]
    lo = np.min([v.min(axis=0) for _, v, _ in meshes], axis=0)
    hi = np.max([v.max(axis=0) for _, v, _ in meshes], axis=0)
    dx, dy = CENTRE[0] - (lo[0] + hi[0]) / 2, CENTRE[1] - (lo[1] + hi[1]) / 2
    res, items = [], []
    for oid, (name, v, f) in enumerate(meshes, start=1):
        verts = "".join(f'<vertex x="{a:.3f}" y="{b:.3f}" z="{c:.3f}"/>' for a, b, c in v)
        tris = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in f)
        res.append(f'<object id="{oid}" type="model" name="{name}"><mesh><vertices>{verts}</vertices><triangles>{tris}</triangles></mesh></object>')
        items.append(f'<item objectid="{oid}" transform="1 0 0 0 1 0 0 0 1 {dx:.3f} {dy:.3f} {-lo[2]:.3f}"/>')
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
             f'<metadata name="Title">{title}</metadata><metadata name="Designer">{designer}</metadata><metadata name="LicenseTerms">{licence}</metadata>'
             f'<resources>{"".join(res)}</resources><build>{"".join(items)}</build></model>')
    files = {"[Content_Types].xml": '<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
             '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
             '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>',
             "_rels/.rels": '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
             '<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>',
             "3D/3dmodel.model": model}
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, data in files.items():                       # fixed dates, so re-running gives the same bytes
            z.writestr(zipfile.ZipInfo(name, date_time=(2026, 12, 22, 0, 0, 0)), data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


# ------------------------------------------------------------------ checks
def stl(path, solids):
    """The same solids as a binary STL, for a slicer that can't take the 3MF. An STL carries no units: it's in mm."""
    import trimesh
    trimesh.util.concatenate([trimesh.Trimesh(*arrays(m), process=False) for m in solids]).export(path)


def overhang(man, limit_deg=50.0, floor=0.4):
    """cm2 of surface that leans out more than limit_deg from vertical and isn't on the bed: what may need support."""
    v, f = arrays(man)
    T = v[f]
    n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    a2 = np.linalg.norm(n, axis=1)
    nz = n[:, 2] / np.maximum(a2, 1e-12)
    zmin = v[:, 2].min()
    hang = (nz < -math.sin(math.radians(limit_deg))) & (T[:, :, 2].mean(axis=1) > zmin + floor)
    return float(a2[hang].sum() / 2 / 100)


def contact(man):
    """cm2 of the part that touches the bed."""
    b = man.bounding_box()
    return man.slice(b[2] + 0.1).area() / 100


def in_the_air(man, layer=0.3, line=0.62, least=5.0):
    """Layer by layer: patches more than one line's width away from anything below them, as [(height mm, mm2)].
    That's a bridge, or plastic laid on nothing. A single line in the air is only about 0.5 mm wide, so even a few mm2
    counts; under `least` mm2 prints fine if it touches something, and nothing may start in the air on its own."""
    b = man.bounding_box()
    out, below = [], None
    for z in np.arange(b[2] + layer / 2, b[5], layer):
        cs = man.slice(float(z)).offset(-0.2, mf.JoinType.Round, 2.0, 16).offset(0.2, mf.JoinType.Round, 2.0, 16)     # slivers too thin to print don't count
        if below is not None:
            for p in (cs - below.offset(line, mf.JoinType.Round, 2.0, 16)).decompose():
                if p.area() > least or (p.area() > 0.5 and (p.offset(1.0, mf.JoinType.Round, 2.0, 16) ^ below).area() < 0.01):
                    out.append((round(float(z - b[2]), 1), round(p.area())))
        below = cs
    return out


def check_part(name, man):
    assert man.status() == mf.Error.NoError and man.volume() > 0, f"{name}: not a closed solid"
    bodies = len(man.decompose())
    assert bodies == 1, f"{name}: {bodies} loose bodies"
    b = man.bounding_box()
    dims = [b[3] - b[0], b[4] - b[1], b[5] - b[2]]
    return dict(size_mm=[round(d, 1) for d in dims], contact_cm2=round(contact(man), 1), overhang_cm2=round(overhang(man), 1),
                volume_cm3=round(man.volume() / 1000, 1), triangles=man.num_tri())


# ------------------------------------------------------------------ the test slice
# The H2C's own limits are far higher (1000 mm/s, 20,000 mm/s2); these are ordinary everyday speeds for it, held down
# by how fast each plastic melts through the hotend (max flow, mm3/s).
_BASE = {"bed_shape": f"0x0,{BED[0]:g}x0,{BED[0]:g}x{BED[1]:g},0x{BED[1]:g}", "max_print_height": f"{BED[2]:g}", "gcode_flavor": "marlin2",
         "machine_max_acceleration_x": "20000", "machine_max_acceleration_y": "20000", "machine_max_acceleration_extruding": "20000",
         "machine_max_acceleration_travel": "20000", "machine_max_feedrate_x": "500", "machine_max_feedrate_y": "500",
         "machine_max_feedrate_z": "20", "machine_max_jerk_x": "9", "machine_max_jerk_y": "9", "travel_speed": "400",
         "default_acceleration": "8000", "perimeter_acceleration": "5000", "external_perimeter_acceleration": "4000",
         "infill_acceleration": "8000", "first_layer_acceleration": "500", "perimeter_speed": "200", "external_perimeter_speed": "130",
         "infill_speed": "220", "solid_infill_speed": "200", "top_solid_infill_speed": "120", "bridge_speed": "50", "gap_fill_speed": "80",
         "support_material_speed": "150", "first_layer_speed": "45", "skirts": "0", "retract_length": "0.8", "retract_speed": "30",
         "fill_pattern": "gyroid", "seam_position": "aligned", "filament_diameter": "1.75", "slowdown_below_layer_time": "8", "cooling": "1",
         "elefant_foot_compensation": "0.1", "resolution": "0.012", "small_perimeter_speed": "80",
         "support_material_style": "organic", "support_material_threshold": "38"}
_NOZZLE = {"0.6": {"nozzle_diameter": "0.6", "layer_height": "0.3", "first_layer_height": "0.3", "extrusion_width": "0.62",
                   "external_perimeter_extrusion_width": "0.62", "perimeter_extrusion_width": "0.62", "infill_extrusion_width": "0.62",
                   "solid_infill_extrusion_width": "0.62", "top_infill_extrusion_width": "0.6", "top_solid_layers": "4", "bottom_solid_layers": "3"},
           "0.4": {"nozzle_diameter": "0.4", "layer_height": "0.2", "first_layer_height": "0.2", "extrusion_width": "0.42",
                   "external_perimeter_extrusion_width": "0.42", "perimeter_extrusion_width": "0.45", "infill_extrusion_width": "0.45",
                   "solid_infill_extrusion_width": "0.42", "top_infill_extrusion_width": "0.42", "top_solid_layers": "5", "bottom_solid_layers": "3"}}
_PLASTIC = {"PLA": {"filament_density": "1.24", "temperature": "220", "first_layer_temperature": "220", "filament_type": "PLA"},
            "PETG": {"filament_density": "1.27", "temperature": "250", "first_layer_temperature": "250", "filament_type": "PETG"}}
FLOW = {("PLA", "0.6"): 20, ("PLA", "0.4"): 18, ("PETG", "0.6"): 15, ("PETG", "0.4"): 12}        # mm3/s, on the careful side


def slice_plate(path, plastic="PLA", nozzle="0.6", walls=2, infill=10, supports=False, brim=0, extra=None):
    """Hours and grams from PrusaSlicer, or None if it isn't installed."""
    exe = shutil.which("prusa-slicer")
    if not exe:
        return None
    cfg = {**_BASE, **_NOZZLE[nozzle], **_PLASTIC[plastic], "perimeters": str(walls), "fill_density": f"{infill}%", "brim_width": str(brim),
           "filament_max_volumetric_speed": str(FLOW[plastic, nozzle]), "support_material": "1" if supports else "0",
           "support_material_auto": "1", **(extra or {})}
    key = hashlib.sha1(open(path, "rb").read() + repr(sorted(cfg.items())).encode()).hexdigest()
    cache = os.path.join(tempfile.gettempdir(), "minigolf-slices", key + ".json")         # the slice is the slow part
    if os.path.exists(cache):
        return json.load(open(cache))
    with tempfile.TemporaryDirectory() as d:
        ini, g = os.path.join(d, "c.ini"), os.path.join(d, "o.gcode")
        open(ini, "w").write("\n".join(f"{k} = {v}" for k, v in cfg.items()) + "\n")
        r = subprocess.run([exe, "--load", ini, "--dont-arrange", "-g", "-o", g, path], capture_output=True, text=True, timeout=900)
        if not os.path.exists(g):
            raise RuntimeError(f"slice failed for {os.path.basename(path)}: {(r.stdout + r.stderr)[-600:]}")
        with open(g, errors="replace") as fh:
            text = fh.read()
    tm = re.search(r"estimated printing time \(normal mode\) = (.*)", text).group(1)
    sec = sum(int(n) * k for n, k in ((m, {"d": 86400, "h": 3600, "m": 60, "s": 1}[u]) for m, u in re.findall(r"(\d+)([dhms])", tm)))
    grams = float(re.search(r"filament used \[g\] = ([\d.]+)", text).group(1))
    warn = [ln.strip() for ln in (r.stdout + r.stderr).splitlines() if re.search(r"warn|loose|float|collaps|stabil|thin", ln, re.I)]
    sup = sum(1 for _ in re.finditer(r"^;TYPE:Support material", text, re.M))
    out = dict(hours=round(sec / 3600, 1), grams=round(grams), support_moves=sup, warnings=warn)
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    json.dump(out, open(cache, "w"))
    return out


def plate(folder, fname, objects, title, plastic="PLA", nozzle="0.6", walls=2, infill=10, supports=False, brim=0, extra=None, copies=1, meta=None, air_ok=0):
    """Check, write and test-slice one plate. objects: [(name, solid placed where it should sit on the bed)].
    copies: how many times to print this plate. air_ok: mm2 of short bridges that are fine on this plate."""
    os.makedirs(folder, exist_ok=True)
    parts = {n: check_part(n, m) for n, m in objects}
    lo = np.min([m.bounding_box()[:3] for _, m in objects], axis=0)
    hi = np.max([m.bounding_box()[3:] for _, m in objects], axis=0)
    size = hi - lo
    assert all(size <= ROOM), f"{fname}: {size.round()} is too big for the bed"
    for i, (na, a) in enumerate(objects):
        air = [] if supports else in_the_air(a)
        assert sum(q for _, q in air) <= air_ok, f"{fname}: {na} prints in mid-air (height, mm2): {air}"
        assert abs(a.bounding_box()[2] - lo[2]) < 0.02, f"{fname}: {na} floats {a.bounding_box()[2] - lo[2]:.2f} mm above the bed"
        for nb, b in objects[i + 1:]:
            assert a.min_gap(b, 2.0) > 1.5, f"{fname}: {na} and {nb} are less than 1.5 mm apart"
    path = os.path.join(folder, fname)
    write_3mf(path, objects, title, **(meta or {}))
    s = _POOL.submit(slice_plate, path, plastic, nozzle, walls, infill, supports, brim, extra)      # finish() collects it
    out = dict(file=os.path.relpath(path, ROOT), title=title, copies=copies, plate_mm=[round(float(x)) for x in size], plastic=plastic, nozzle=nozzle,
               walls=walls, infill=infill, supports=supports, brim=brim, slice=s, parts=parts)
    return out


_POOL = ThreadPoolExecutor(3)


def finish(plates):
    """Wait for the test slices and print one line a plate."""
    for p in plates:
        s = p["slice"] = p["slice"].result() if hasattr(p["slice"], "result") else p["slice"]
        print(f"{os.path.basename(p['file'])}: {p['plate_mm']} mm, " + (f"{s['hours']} h, {s['grams']} g" if s else "not sliced") +
              (f" x {p['copies']}" if p["copies"] > 1 else "") + f"; overhang {sum(q['overhang_cm2'] for q in p['parts'].values()):.1f} cm2" +
              (f"; {s['warnings']}" if s and s["warnings"] else ""), flush=True)
    return plates


def save_summary(folder, plates, **more):
    finish(plates)
    json.dump(dict(note="Hours and grams: a PrusaSlicer test slice with H2C-like limits (tools/print_kit.py). Bambu Studio's slice is the real number.",
                   **more, plates=plates), open(os.path.join(folder, "summary.json"), "w"), indent=1)


# ------------------------------------------------------------------ previews
def render(objs, az=30, el=20, H=600, W=None, scale=None, bg=(255, 255, 255), centre=None):
    """Shaded picture of [(solid, colour)], flat-shaded so every bump shows. az 0 looks along +y (from the front)."""
    a, e = math.radians(az), math.radians(el)
    Rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    Rx = np.array([[1, 0, 0], [0, math.cos(e), -math.sin(e)], [0, math.sin(e), math.cos(e)]])
    M = Rx @ Rz
    light = np.array([-0.45, -0.75, 0.55]); light /= np.linalg.norm(light)
    Ts, Cs = [], []
    for man, col in objs:
        v, f = arrays(man) if isinstance(man, mf.Manifold) else man
        T = (v @ M.T)[f]
        n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        keep = n[:, 1] < 0.02                                             # facing the camera (which looks along +y)
        sh = np.clip(n @ light, 0, 1) * 0.72 + 0.30
        Ts.append(T[keep]); Cs.append(np.clip(np.outer(sh, col), 0, 255)[keep])
    T, C = np.concatenate(Ts), np.concatenate(Cs)
    lo, hi = T.reshape(-1, 3).min(axis=0), T.reshape(-1, 3).max(axis=0)
    s = scale or (H - 24) / (hi[2] - lo[2])
    if W and scale is None:
        s = min(s, (W - 24) / (hi[0] - lo[0]))
    W = W or int((hi[0] - lo[0]) * s + 24)
    c = (lo + hi) / 2 if centre is None else M @ np.asarray(centre, dtype=float)
    ss = 2
    P = np.stack([(W / 2 + (T[..., 0] - c[0]) * s) * ss, (H / 2 - (T[..., 2] - c[2]) * s) * ss, T[..., 1]], axis=-1)
    w2, h2 = W * ss, H * ss
    zb = np.full(w2 * h2, np.inf); img = np.tile(np.asarray(bg, float), (w2 * h2, 1))
    L = np.max(np.linalg.norm((P - np.roll(P, 1, axis=1))[..., :2], axis=2), axis=1)
    k = np.maximum(1, np.ceil(L / 0.7)).astype(int)
    k = np.where(k > 24, (np.ceil(k / 16) * 16).astype(int), k)
    for kk in np.unique(k):
        sel = np.where(k == kk)[0]
        i, j = np.meshgrid(np.arange(kk + 1), np.arange(kk + 1), indexing="ij")
        m = (i + j) <= kk
        u, v_ = i[m] / kk, j[m] / kk
        for part in np.array_split(sel, max(1, len(sel) * len(u) // 3_000_000 + 1)):
            Q = P[part][:, None, 0] * u[None, :, None] + P[part][:, None, 1] * v_[None, :, None] + P[part][:, None, 2] * (1 - u - v_)[None, :, None]
            Q = Q.reshape(-1, 3); idc = np.repeat(part, len(u))
            x, y = Q[:, 0].astype(int), Q[:, 1].astype(int)
            ok = (x >= 0) & (x < w2) & (y >= 0) & (y < h2)
            idx, z, idc = y[ok] * w2 + x[ok], Q[ok, 2], idc[ok]
            if not len(idx):
                continue
            o = np.lexsort((z, idx))
            idx, z, idc = idx[o], z[o], idc[o]
            first = np.r_[True, idx[1:] != idx[:-1]]
            idx, z, idc = idx[first], z[first], idc[first]
            nearer = z < zb[idx]
            zb[idx[nearer]] = z[nearer]; img[idx[nearer]] = C[idc[nearer]]
    return Image.fromarray(img.reshape(h2, w2, 3).astype(np.uint8)).resize((W, H), Image.LANCZOS)


def font(n, bold=False):
    for p in (("DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf") if bold else ("DejaVuSans.ttf", "LiberationSans-Regular.ttf")):
        try:
            return ImageFont.truetype(p, n)
        except OSError:
            pass
    return ImageFont.load_default(size=n)


def sheet(path, title, lines, tiles, cols=4, pad=24):
    """A labelled contact sheet. tiles: [(picture, caption)]; captions may have line breaks."""
    rows = [tiles[i:i + cols] for i in range(0, len(tiles), cols)]
    fh, fb, fc = font(30, True), font(17), font(16)
    W = max(max(sum(im.width + pad for im, _ in r) + pad for r in rows), 1100)
    top = 70 + 25 * len(lines) + 12
    hs = [max(im.height + 26 + 21 * (c.count("\n") + 1) for im, c in r) for r in rows]
    img = Image.new("RGB", (W, top + sum(hs) + 20), "white")
    d = ImageDraw.Draw(img)
    d.text((pad, 20), title, fill=(29, 36, 51), font=fh)
    for i, ln in enumerate(lines):
        d.text((pad, 64 + 25 * i), ln, fill=(74, 82, 98), font=fb)
    y = top
    for r, h in zip(rows, hs):
        x = pad
        for im, c in r:
            img.paste(im, (x, y))
            d.multiline_text((x, y + im.height + 6), c, fill=(29, 36, 51), font=fc, spacing=4)
            x += im.width + pad
        y += h
    img.save(path)
