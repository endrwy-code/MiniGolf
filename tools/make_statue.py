#!/usr/bin/env python3
"""Hole 1's statue: turn a downloaded Statue of Liberty model into ready-to-print pieces.

    pip install -r tools/requirements-3d.txt
    python3 tools/make_statue.py                 # every model at 45 and 60 cm
    python3 tools/make_statue.py bronze 60       # one model, one size
    python3 tools/make_statue.py kracken 60      # the one the team prints (smoothed, 22 Dec)

For each model and size it:
  1. scales the figure to the target height (base to flame tip) and removes any pedestal;
  2. rebuilds it as one closed solid (voxelise, close gaps, fill, smooth, marching cubes), because
     downloaded meshes are often several overlapping shells or a scan with holes;
     The Kracken's model is then smoothed for printing (22 Dec: "too many bumps"): SMOOTH below sets how much;
  3. splits it where a horizontal cut gives one solid section and both halves fit the printer,
     and cuts the flame off above the torch cup so it can be printed in yellow;
  4. adds dowel holes at the split, a pin hole for the flame, and screw pilot holes under the base
     (and draws a full-size template for drilling the matching holes in the bumper's top disc);
  5. checks every piece is closed and fits the H2C (305 x 320 x 325 mm), finds thin parts,
     estimates grams and print time, and draws preview sheets.

Output: holes/01-statue-of-liberty/statue/<model>-<size>cm/*.3mf (one file per piece, plus the pins),
preview PNGs, a 1:1 drilling template (PDF) for the bumper's top disc, a summary JSON, and the statue's
outlines from the side and above (silhouettes.json) for the hole 1 drawings. Source models and credits: reference/statue-models/.
Estimates of grams and time are rough; Bambu Studio's slice replaces them.
"""
import json, math, os, sys, time, zipfile
import numpy as np
import trimesh
import manifold3d as mf
from scipy import ndimage
from skimage.measure import marching_cubes, find_contours, approximate_polygon
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "reference", "statue-models")
OUT = os.path.join(ROOT, "holes", "01-statue-of-liberty", "statue")

PRINTER = (305.0, 320.0, 325.0)       # H2C, one nozzle (spec sheet)
MAX_PIECE_H = 315.0                   # leave 10 mm of headroom
SIZES = {"45": 450.0, "60": 600.0}    # figure height, base to flame tip, mm

MODELS = {
    "bronze": dict(file="jerryfisher-statue-of-liberty-bronze.usdz", keep_above=None,
                   title="Statue Of Liberty Bronze Model", designer="jerryfisher",
                   source="https://sketchfab.com/3d-models/statue-of-liberty-bronze-model-5b9aa58d51624f01b9009b52379bf18a"),
    "kracken": dict(file="kracken-statue-of-liberty.stl", keep_above=78.0,   # keep the pedestal's top tier as a plinth
                    smooth=True,
                    title="The Statue of Liberty", designer="The Kracken",
                    source="https://www.printables.com/model/31771-the-statue-of-liberty"),
}

# Smoothing for printing (22 Dec: the print came back "too detailed, too many bumps"). mm on the 60 cm figure; the 45 cm
# scales with it. Bigger = smoother. The robe can take a lot; the face, crown and hands need less or they melt away.
SMOOTH = dict(robe=3.6, detail=1.4,
              # the crown's seven spikes are thin and knobbly in the download, so they're replaced by plain cones
              crown=(8.0, -10.3, 422.6), crown_n=(0.0, 0.709, 0.705), spike_r=(4.6, 2.6),
              spikes=((-53.5, -14.4, 427.5), (-45.0, -34.4, 447.5), (-26.8, -48.4, 462.2), (7.2, -55.7, 469.5),
                      (41.2, -48.4, 462.2), (59.9, -34.4, 447.5), (68.5, -15.1, 426.8)),
              plinth=19.4)             # the plinth's top, before 0.9 is trimmed off the bottom

# joints, by size: dowel (diameter, hole depth each side, pin length), flame pin, screw pilot holes
JOINTS = {
    "45": dict(dowel_d=6.0, dowel_depth=16.0, flame_pin_d=3.0, flame_depth=6.0, screw_d=3.4, screw_depth=10.0),
    "60": dict(dowel_d=8.0, dowel_depth=20.0, flame_pin_d=4.0, flame_depth=7.0, screw_d=3.4, screw_depth=12.0),
}
HOLE_CLEARANCE = 0.4      # printed holes come out small; pins are printed at nominal size
PLA = 1.24                # g/cm3


def log(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ loading
def load_source(name):
    spec = MODELS[name]
    path = os.path.join(SRC, spec["file"])
    if path.endswith(".usdz"):
        from pxr import Usd, UsdGeom
        stage = Usd.Stage.Open(path)
        cache = UsdGeom.XformCache()
        parts = []
        for prim in stage.Traverse():
            if prim.IsA(UsdGeom.Mesh):
                g = UsdGeom.Mesh(prim)
                P = np.array(g.GetPointsAttr().Get(), dtype=float)
                cnt = np.array(g.GetFaceVertexCountsAttr().Get())
                idx = np.array(g.GetFaceVertexIndicesAttr().Get())
                faces, k = [], 0
                for n in cnt:
                    f = idx[k:k + n]
                    faces += [[f[0], f[i], f[i + 1]] for i in range(1, n - 1)]
                    k += n
                m = trimesh.Trimesh(P, np.array(faces), process=True)
                m.apply_transform(np.array(cache.GetLocalToWorldTransform(prim)).T)
                parts.append(m)
        m = trimesh.util.concatenate(parts)
        if UsdGeom.GetStageUpAxis(stage) == "Y":
            m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    else:
        m = trimesh.load(path, process=True)
    if spec["keep_above"] is not None:
        # drop the pedestal below a little under the cut, and seal the opening with a flat cap so the
        # solid rebuild can fill it; the final trim at keep_above removes the cap and the rest.
        zc = spec["keep_above"] - 3.0
        F = m.faces[m.vertices[m.faces][:, :, 2].max(axis=1) >= zc]
        m = trimesh.Trimesh(m.vertices, F, process=True)
        lo, hi = m.bounds[0][:2] - 5, m.bounds[1][:2] + 5
        cap = trimesh.Trimesh([[lo[0], lo[1], zc], [hi[0], lo[1], zc], [hi[0], hi[1], zc], [lo[0], hi[1], zc]], [[0, 2, 1], [0, 3, 2]])
        m = trimesh.util.concatenate([m, cap])
    return m


def normalise(m, H, base=None):
    """The figure's base (or `base`, in the source's units) on z=0, height H, base centre at x=y=0.
    Anything below the base stays below z=0 and is trimmed off after the rebuild. The figure faces -y."""
    m = m.copy()
    base = m.bounds[0][2] if base is None else base
    m.apply_translation([0, 0, -base])
    m.apply_scale(H / m.bounds[1][2])
    low = m.vertices[(m.vertices[:, 2] >= 0) & (m.vertices[:, 2] < 0.05 * H)]
    c = (low[:, :2].min(axis=0) + low[:, :2].max(axis=0)) / 2
    m.apply_translation([-c[0], -c[1], 0])
    return m


# ------------------------------------------------------------------ solid rebuild
def surface_points(m, step):
    T = m.vertices[m.faces]
    L = np.max(np.linalg.norm(T - np.roll(T, 1, axis=1), axis=2), axis=1)
    n = np.maximum(1, np.ceil(L / step)).astype(int)
    out = []
    for k in np.unique(n):
        sel = T[n == k]
        i, j = np.meshgrid(np.arange(k + 1), np.arange(k + 1), indexing="ij")
        keep = (i + j) <= k
        a, b = i[keep] / k, j[keep] / k
        c = 1 - a - b
        P = sel[:, None, 0] * a[None, :, None] + sel[:, None, 1] * b[None, :, None] + sel[:, None, 2] * c[None, :, None]
        out.append(P.reshape(-1, 3).astype(np.float32))
    return np.concatenate(out)


def solidify(m, pitch, close_r=2, sigma=0.8, t_min=3.2):
    lo = m.bounds[0] - (close_r + 4) * pitch
    hi = m.bounds[1] + (close_r + 4) * pitch
    shape = np.ceil((hi - lo) / pitch).astype(int) + 1
    surf = np.zeros(shape, dtype=bool)
    idx = np.floor((surface_points(m, pitch * 0.5) - lo) / pitch).astype(int)
    surf[idx[:, 0], idx[:, 1], idx[:, 2]] = True
    ball = ndimage.generate_binary_structure(3, 1)
    dil = ndimage.binary_dilation(surf, ball, iterations=close_r)
    lab, _ = ndimage.label(~dil)
    faces = [lab[0], lab[-1], lab[:, 0], lab[:, -1], lab[:, :, 0], lab[:, :, -1]]
    border = np.unique(np.concatenate([f.ravel() for f in faces]))
    solid = ~np.isin(lab, border[border > 0])
    solid = ndimage.binary_erosion(solid, ball, iterations=close_r, border_value=0) | surf
    if t_min:   # thicken anything thinner than t_min (crown spikes, fingers) so it survives printing and handling
        edt = ndimage.distance_transform_edt(solid) * pitch
        thin = np.argwhere(solid & (edt >= ndimage.maximum_filter(edt, size=3)) & (edt * 2 < t_min))
        del edt
        r = int(math.ceil(t_min / 2 / pitch))
        g = np.arange(-r, r + 1)
        off = np.array(np.meshgrid(g, g, g, indexing="ij")).reshape(3, -1).T
        off = off[np.linalg.norm(off, axis=1) <= r + 0.01]
        for chunk in np.array_split(thin, max(1, len(thin) // 20000)):
            q = (chunk[:, None, :] + off[None, :, :]).reshape(-1, 3)
            q = q[np.all((q >= 0) & (q < np.array(solid.shape)), axis=1)]
            solid[q[:, 0], q[:, 1], q[:, 2]] = True
    field = ndimage.gaussian_filter(solid.astype(np.float32), sigma)
    v, f, _, _ = marching_cubes(field, 0.5)
    man = mf.Manifold(mf.Mesh(vert_properties=(v * pitch + lo).astype(np.float32),
                              tri_verts=f[:, ::-1].astype(np.uint32)))
    assert man.status() == mf.Error.NoError, man.status()
    return man, solid, lo


def smooth_step(a, b, v):
    u = np.clip((v - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


def smooth_solid(solid, lo, pitch, H):
    """The solid with its small bumps gone: blurred hard on the robe and lightly on the face, crown and hand, with plain
    cones for the crown's spikes and a crisp, flat-sided plinth. Works on a distance field, so there are no stair-steps."""
    k, c = H / 600.0, SMOOTH
    ax = [((np.arange(n, dtype=np.float32) * pitch + l) / k).astype(np.float32) for n, l in zip(solid.shape, lo)]
    X, Y, Z = np.meshgrid(*ax, indexing="ij", sparse=True)       # in mm on the 60 cm figure
    p = pitch / k
    C, N = np.array(c["crown"]), np.array(c["crown_n"])
    # take the old spikes off: what a 4.2 mm ball can't reach, near the crown's plane and outside the diadem
    sl = tuple(slice(int((a - l[0]) / p), int((b - l[0]) / p)) for a, b, l in zip((-57, -62, 415), (75, 0, 476), ax))
    sub = solid[sl]
    core = ndimage.distance_transform_edt(~(ndimage.distance_transform_edt(sub) * p > 4.2)) * p <= 4.6
    dx, dy, dz = X[sl[0]] - C[0], Y[:, sl[1]] - C[1], Z[:, :, sl[2]] - C[2]
    spikes = ~core & (np.abs(dx * N[0] + dy * N[1] + dz * N[2]) < 6) & (dx ** 2 + dy ** 2 + dz ** 2 > 33 ** 2)
    f = solid.astype(np.float32)
    f[sl][spikes] = 0
    fine = (ndimage.gaussian_filter(f, c["detail"] / p) - 0.5) * (-2.5066 * c["detail"])      # ~ distance in mm, negative inside
    soft = (ndimage.gaussian_filter(f, c["robe"] / p) - 0.5) * (-2.5066 * c["robe"])
    del f
    w = np.maximum(smooth_step(372, 392, Z) * (1 - smooth_step(38, 60, np.abs(X - 6))), smooth_step(468, 490, Z)).astype(np.float32)
    field = soft + w * (fine - soft)
    del soft, w
    for tip in c["spikes"]:                                      # blended in, so there's no hard crease at the root
        a = C + (np.array(tip) - C) * 0.42
        d = np.array(tip) - a
        box_ = tuple(slice(max(0, int((min(q, r) - 12 - l[0]) / p)), int((max(q, r) + 12 - l[0]) / p)) for q, r, l in zip(a, tip, ax))
        x, y, z = X[box_[0]] - a[0], Y[:, box_[1]] - a[1], Z[:, :, box_[2]] - a[2]
        t = np.clip((x * d[0] + y * d[1] + z * d[2]) / (d @ d), 0, 1)
        cone = np.sqrt((x - t * d[0]) ** 2 + (y - t * d[1]) ** 2 + (z - t * d[2]) ** 2) - (c["spike_r"][0] + (c["spike_r"][1] - c["spike_r"][0]) * t)
        g, kk = field[box_], 2.0
        h = np.clip(0.5 + 0.5 * (cone - g) / kk, 0, 1)
        field[box_] = cone * (1 - h) + g * h - kk * h * (1 - h)

    v, t, _, _ = marching_cubes(field, 0.0)
    v = (v * pitch + lo).astype(np.float32)
    man = mf.Manifold(mf.Mesh(vert_properties=v, tri_verts=t.astype(np.uint32)))
    if man.volume() < 0:
        man = mf.Manifold(mf.Mesh(vert_properties=v, tri_verts=t[:, ::-1].astype(np.uint32)))
    assert man.status() == mf.Error.NoError, man.status()
    man = man.simplify(0.05)
    man = max(man.decompose(), key=lambda q: q.volume())          # drop any crumb the blur cut loose
    # the plinth: its outline from the lightly smoothed solid, as one straight-sided block
    ring = max(find_contours(fine[:, :, int((8 - ax[2][0]) / p)], 0.0), key=len) * pitch + lo[:2]
    foot = mf.CrossSection([ring[::2]], mf.FillRule.EvenOdd).hull().simplify(1.2 * k)
    top = c["plinth"] * k
    body = man.trim_by_plane((0, 0, 1), top - 2 * k)
    return body + foot.extrude(top), field < 0


def thin_parts(solid, lo, pitch, limit_mm=3.0):
    """Ridges of the solid thinner than limit_mm, grouped. Returns [(thickness_mm, z0, z1, x, y)]."""
    edt = ndimage.distance_transform_edt(solid) * pitch
    ridge = solid & (edt >= ndimage.maximum_filter(edt, size=3)) & (edt * 2 < limit_mm)
    lab, n = ndimage.label(ridge, structure=np.ones((3, 3, 3)))
    out = []
    for i, sl in enumerate(ndimage.find_objects(lab), start=1):
        mask = lab[sl] == i
        if mask.sum() < 8:
            continue
        zz = (np.array([sl[2].start, sl[2].stop]) * pitch + lo[2])
        xc = (sl[0].start + sl[0].stop) / 2 * pitch + lo[0]
        yc = (sl[1].start + sl[1].stop) / 2 * pitch + lo[1]
        out.append((round(2 * float(edt[sl][mask].min()), 1), round(zz[0]), round(zz[1]), round(xc), round(yc)))
    return sorted(out)


# ------------------------------------------------------------------ cross-sections
def section_raster(man, z, res=0.25):
    """Rasterise the cross-section at height z. Returns (mask, x0, y0, res) or None."""
    cs = man.slice(z)
    if cs.area() <= 0:
        return None
    b = cs.bounds()
    x0, y0 = b[0] - 2, b[1] - 2
    W, H = int((b[2] - b[0] + 4) / res) + 1, int((b[3] - b[1] + 4) / res) + 1
    img = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(img)
    polys = cs.to_polygons()
    def area(p):
        return 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
    for p in sorted(polys, key=lambda p: -abs(area(p))):     # outers (big, CCW) first, then holes
        pts = [((x - x0) / res, (y - y0) / res) for x, y in p]
        d.polygon(pts, fill=255 if area(p) > 0 else 0)
    return np.array(img).T > 0, x0, y0, res


def islands(man, z):
    parts = man.slice(z).decompose()
    return sorted([p.area() for p in parts], reverse=True)


def pick_split(man, H):
    """The lowest horizontal cut that gives one solid section and leaves both pieces short enough to print.
    Low cuts run through the robe folds, where a seam shows least."""
    flame_z = pick_flame(man, H)
    lo_z = max(flame_z - MAX_PIECE_H, 0.30 * H)
    hi_z = min(MAX_PIECE_H, 0.55 * H)
    for z in np.arange(lo_z, hi_z + 1e-6, H * 0.005):
        if len(islands(man, z)) == 1:
            return z, flame_z
    raise AssertionError("no single-section split height between %.0f and %.0f" % (lo_z, hi_z))


def pick_flame(man, H):
    """Just above the torch cup: first height above the cup's widest point where the top is one small island."""
    zs = np.arange(0.88 * H, 0.995 * H, H * 0.0025)
    tops = []
    for z in zs:
        parts = man.slice(z).decompose()
        top = max(parts, key=lambda p: p.bounds()[0]) if parts else None
        tops.append((z, len(parts), top.area() if top else 0))
    zr, _, ar = max(tops[: int(len(tops) * 0.85)], key=lambda t: t[2])
    for z, n, a in tops:
        if z > zr and n == 1 and a < 0.3 * ar:
            return z
    raise AssertionError("no flame cut found")


def far_points(mask, x0, y0, res, r_need, count, reach=None):
    """`count` points inside the section, each at least r_need from an edge, spread apart but no farther than
    `reach` from the thickest point (so dowels stay in the body, not in an arm or the tablet)."""
    edt = ndimage.distance_transform_edt(mask) * res
    ok = np.argwhere(edt >= r_need)
    if len(ok) == 0:
        return []
    first = ok[np.argmax(edt[ok[:, 0], ok[:, 1]])]
    if reach:
        ok = ok[np.linalg.norm(ok - first, axis=1) * res <= reach]
    pts = [first]
    while len(pts) < count:
        d = np.min([np.linalg.norm(ok - p, axis=1) for p in pts], axis=0)
        pts.append(ok[np.argmax(d)])
    return [(x0 + p[0] * res, y0 + p[1] * res) for p in pts]


def cylinder(x, y, z0, h, d):
    return mf.Manifold.cylinder(h, d / 2, d / 2, 48).translate((x, y, z0))


def pin(d, length, chamfer=0.6):
    """A chamfered pin lying on its side, with a small flat underneath so it prints without supports.
    Lying down, its layers run along it, so it doesn't snap at a layer line the way a standing pin can."""
    r = d / 2
    body = mf.Manifold.cylinder(length - 2 * chamfer, r, r, 48).translate((0, 0, chamfer))
    end = mf.Manifold.cylinder(chamfer, r - chamfer, r, 48)
    p = body + end + end.mirror((0, 0, 1)).translate((0, 0, length))
    p = p.rotate((0, 90, 0))                                   # along x, centred on the x axis
    flat = 0.12 * d
    return p.trim_by_plane((0, 0, 1), -r + flat).translate((0, 0, r - flat))


# ------------------------------------------------------------------ output
def to_trimesh(man):
    mm = man.to_mesh()
    return trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=False)


def write_3mf(path, objects, title, credit):
    """Minimal 3MF (core spec): one object per piece, each placed on the plate centre."""
    res, build = [], []
    meshes = [(name, to_trimesh(man)) for name, man in objects]
    lo = np.min([t.bounds[0] for _, t in meshes], axis=0)       # place the group, not each object, on the plate
    hi = np.max([t.bounds[1] for _, t in meshes], axis=0)
    cx, cy = (lo[:2] + hi[:2]) / 2
    for oid, (name, t) in enumerate(meshes, start=1):
        v, f = t.vertices, t.faces
        verts = "".join(f'<vertex x="{a:.3f}" y="{b:.3f}" z="{c:.3f}"/>' for a, b, c in v)
        tris = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in f)
        res.append(f'<object id="{oid}" type="model" name="{name}"><mesh><vertices>{verts}</vertices>'
                   f'<triangles>{tris}</triangles></mesh></object>')
        build.append(f'<item objectid="{oid}" transform="1 0 0 0 1 0 0 0 1 {165 - cx:.3f} {160 - cy:.3f} {-t.bounds[0][2]:.3f}"/>')
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
             f'<metadata name="Title">{title}</metadata><metadata name="Designer">{credit}</metadata>'
             '<metadata name="LicenseTerms">CC BY 4.0 (adapted for printing; see reference/statue-models/README.md)</metadata>'
             f'<resources>{"".join(res)}</resources><build>{"".join(build)}</build></model>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        _write = z.writestr                     # fixed dates, so re-running gives the same bytes (no git churn)
        z.writestr = lambda name, data: _write(zipfile.ZipInfo(name, date_time=(2026, 12, 15, 0, 0, 0)), data,
                                               compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        z.writestr("[Content_Types].xml", '<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr("3D/3dmodel.model", model)


def estimate(man, walls_mm=1.25, infill=0.10, support=0.20, flow=(9.0, 15.0)):
    """Rough grams and hours for a 0.6 mm hotend: 2 walls, 10% infill, ~20% extra for supports."""
    V, A = man.volume(), man.surface_area()
    shell = min(V, A * walls_mm)
    plastic = (shell + (V - shell) * infill) * (1 + support)          # mm3
    grams = plastic / 1000 * PLA
    hours = (plastic / flow[1] / 3600, plastic / flow[0] / 3600)
    return round(grams), (round(hours[0], 1), round(hours[1], 1))


# ------------------------------------------------------------------ previews
def render(mesh, az, el=8, H=520, colour=(111, 168, 152), scale=None, centre=None, W=None):
    V = mesh.vertices - (centre if centre is not None else mesh.bounds.mean(axis=0))
    a, e = math.radians(az), math.radians(el)
    Rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    Rx = np.array([[1, 0, 0], [0, math.cos(e), -math.sin(e)], [0, math.sin(e), math.cos(e)]])
    P = V @ Rz.T @ Rx.T
    T = P[mesh.faces]
    n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    light = np.array([-0.4, -0.8, 0.45]); light /= np.linalg.norm(light)
    shade = np.clip(np.abs(n @ light), 0, 1) * 0.75 + 0.25
    s = scale or (H - 20) / (P[:, 2].max() - P[:, 2].min())
    W = W or int((P[:, 0].max() - P[:, 0].min()) * s + 20)
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    cols = np.asarray(colour if np.ndim(colour[0]) == 0 else colour)
    for i in np.argsort(-T[:, :, 1].mean(axis=1)):
        c = cols if cols.ndim == 1 else cols[i]
        d.polygon([(W / 2 + T[i, k, 0] * s, H / 2 - T[i, k, 2] * s) for k in range(3)],
                  fill=tuple(int(ch * shade[i]) for ch in c))
    return img


def coloured(pieces, colours):
    meshes, cols = [], []
    for (name, man), c in zip(pieces, colours):
        t = to_trimesh(man)
        meshes.append(t)
        cols.append(np.tile(c, (len(t.faces), 1)))
    return trimesh.util.concatenate(meshes), np.concatenate(cols)


# ------------------------------------------------------------------ drilling template
def drill_template(path, man, screws, spec, size, pipe_d=160.0):
    """A 1:1 A4 PDF, seen from above: her footprint, the three screw holes and which way she faces.
    Lay it on the bumper's top disc, centre it, prick through the three crosses and drill 4.5 mm."""
    dpi = 300
    k = dpi / 25.4                                            # pixels per mm
    W, Hp = int(210 * k), int(297 * k)
    img = Image.new("RGB", (W, Hp), "white")
    d = ImageDraw.Draw(img)
    font = lambda n: ImageFont.load_default(size=int(n * k))
    cx, cy = W / 2, Hp * 0.46
    P = lambda x, y: (cx + x * k, cy - y * k)                 # model x right, y up the page; she faces -y (down)
    polys = man.slice(3.0).to_polygons()
    area = lambda p: 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
    for p in sorted(polys, key=lambda p: -abs(area(p))):
        d.polygon([P(x, y) for x, y in p], fill=(200, 226, 218) if area(p) > 0 else "white", outline=(60, 110, 95), width=4)
    r = pipe_d / 2
    for a in range(0, 360, 4):                                # the pipe's outside, dashed
        a0, a1 = math.radians(a), math.radians(a + 2)
        d.line([P(r * math.cos(a0), r * math.sin(a0)), P(r * math.cos(a1), r * math.sin(a1))], fill=(90, 90, 90), width=3)
    R = screws[0]
    d.ellipse([P(-R, R), P(R, -R)], outline=(150, 150, 150), width=2)
    for x, y in screws[1]:
        X, Y = P(x, y)
        d.line([(X - 6 * k, Y), (X + 6 * k, Y)], fill="black", width=3)
        d.line([(X, Y - 6 * k), (X, Y + 6 * k)], fill="black", width=3)
        d.ellipse([X - 2.25 * k, Y - 2.25 * k, X + 2.25 * k, Y + 2.25 * k], outline=(200, 30, 30), width=3)
    d.line([(cx - 4 * k, cy), (cx + 4 * k, cy)], fill=(90, 90, 90), width=2)
    d.line([(cx, cy - 4 * k), (cx, cy + 4 * k)], fill=(90, 90, 90), width=2)
    # she faces -y: arrow down the page
    ax, ay0, ay1 = cx, cy + (r + 8) * k, cy + (r + 26) * k
    d.line([(ax, ay0), (ax, ay1)], fill=(20, 20, 20), width=6)
    d.polygon([(ax - 4 * k, ay1 - 6 * k), (ax + 4 * k, ay1 - 6 * k), (ax, ay1 + 1 * k)], fill=(20, 20, 20))
    d.text((ax + 6 * k, ay0 + 4 * k), "FRONT: she faces this way (toward the tee)", fill="black", font=font(4))
    t = [f"Hole 1 statue, {size} cm: drilling template for the bumper's top disc. Print at 100%.",
         f"Model: {spec['title']} by {spec['designer']} (CC BY 4.0), adapted for printing.",
         "Seen from above. Green: her base. Dashed: the 160 mm pipe's outside. Crosses: the 3 screws, on a "
         f"{R * 2} mm circle.",
         "1. Check the 100 mm bar below measures 100 mm. 2. Centre the template on the disc, front toward the tee.",
         "3. Prick through the 3 crosses; drill 4.5 mm through the disc. 4. Stand her on the disc and line up her base",
         "   with the green shape; drive three 4 mm x 20 mm wood screws up through the disc into her base (pilot holes",
         "   3.4 mm, already printed). 5. Then fit the disc into the pipe and screw it through the pipe wall."]
    for i, line in enumerate(t):
        d.text((12 * k, (10 + i * 5.5) * k), line, fill="black", font=font(3.4 if i else 3.8))
    bx, by = 12 * k, Hp - 22 * k
    d.line([(bx, by), (bx + 100 * k, by)], fill="black", width=5)
    for x in (0, 50, 100):
        d.line([(bx + x * k, by - 3 * k), (bx + x * k, by + 3 * k)], fill="black", width=4)
    d.text((bx, by + 4 * k), "100 mm: measure this; if it isn't 100 mm, reprint at 100% / actual size", fill="black", font=font(3.4))
    fixed = time.strptime("2026-12-15", "%Y-%m-%d")           # fixed dates, so re-running gives the same bytes
    img.save(path, "PDF", resolution=dpi, creationDate=fixed, modDate=fixed)


# ------------------------------------------------------------------ outlines for the hole drawings
def silhouettes(parts, res=1.0, tol=0.6):
    """Outlines of the statue seen from the side (model y across, z up; she faces -y) and from above (x, y),
    in mm with her base centred on (0, 0). tools/make_yard_sheets.py draws them on the hole 1 plans."""
    out = {}
    for view, (a, b) in {"side": (1, 2), "top": (0, 1)}.items():
        out[view] = {}
        for label, mans in parts:
            ts = [to_trimesh(m) for m in mans]
            P = np.concatenate([t.vertices[:, [a, b]] for t in ts])
            lo, hi = P.min(axis=0) - 3, P.max(axis=0) + 3
            W, H = (np.ceil((hi - lo) / res) + 1).astype(int)
            img = Image.new("L", (int(W), int(H)), 0)
            d = ImageDraw.Draw(img)
            for t in ts:
                Q = (t.vertices[:, [a, b]] - lo) / res
                for f in t.faces:
                    d.polygon([tuple(Q[i]) for i in f], fill=255)
            mask = (np.array(img).T > 0).astype(float)        # indexed [x, y]
            polys = []
            for c in find_contours(mask, 0.5):
                if len(c) < 8:
                    continue
                c = approximate_polygon(c, tol / res)
                polys.append([[round(float(lo[0] + x * res), 1), round(float(lo[1] + y * res), 1)] for x, y in c])
            out[view][label] = polys
    return out


# ------------------------------------------------------------------ main
def build(name, size):
    H = SIZES[size]
    J = JOINTS[size]
    spec = MODELS[name]
    t0 = time.time()
    folder = os.path.join(OUT, f"{name}-{size}cm")
    os.makedirs(folder, exist_ok=True)
    log(f"== {name} at {size} cm")
    m = normalise(load_source(name), H, spec["keep_above"])
    smooth = spec.get("smooth", False)
    pitch = H / (720 if smooth else 900)
    man, solid, lo = solidify(m, pitch, t_min=None if smooth else 3.2)
    if smooth:
        man, solid = smooth_solid(solid, lo, pitch, H)
    else:
        man = man.simplify(0.15)
    trim = 0.0015 * H                                   # make the underside dead flat
    man = man.trim_by_plane((0, 0, 1), trim).translate((0, 0, -trim))
    H_real = man.bounding_box()[5]
    log(f"   solid: {man.num_tri()/1e3:.0f}k triangles, {man.volume()/1000:.0f} cm3, {time.time()-t0:.0f}s")
    thin = thin_parts(solid, lo - [0, 0, trim], pitch)
    del solid

    z_split, z_flame = pick_split(man, H_real)
    log(f"   split at {z_split:.0f} mm ({z_split/H_real:.3f}), flame from {z_flame:.0f} mm ({z_flame/H_real:.3f})")
    upper, bottom = man.split_by_plane((0, 0, 1), z_split)
    flame, top = upper.split_by_plane((0, 0, 1), z_flame)
    tip = None
    if smooth:
        # the cut leaves the bottom corner of her tablet sticking out of the bottom piece, fragile and needing a tall support:
        # it becomes a small glue-on piece, printed upside down beside the top piece
        dz = 4.0 * H / 600
        loose = [q for q in bottom.trim_by_plane((0, 0, -1), -(z_split - dz)).decompose() if q.volume() < 0.02 * bottom.volume()]
        if loose:
            zc = z_split - dz - 0.05                             # the tip gets everything near it that isn't over the body
            near = mf.CrossSection.batch_boolean([q.slice(zc).hull().offset(14.0, mf.JoinType.Round) for q in loose], mf.OpType.Add)
            body = max(bottom.slice(zc).decompose(), key=lambda q: q.area()).offset(0.8, mf.JoinType.Round)
            zone = (near - body).extrude(dz + 1).translate((0, 0, zc))
            tip = mf.Manifold.batch_boolean(loose + [bottom ^ zone], mf.OpType.Add)
            tip = max(tip.decompose(), key=lambda q: q.volume())
            bottom = bottom - mf.Manifold.batch_boolean([zone] + loose, mf.OpType.Add)
            bottom = max(bottom.decompose(), key=lambda q: q.volume())

    # dowels across the split
    dh = J["dowel_d"] + HOLE_CLEARANCE
    mask, x0, y0, res = section_raster(man, z_split)
    dowels = far_points(mask, x0, y0, res, dh / 2 + 6.0, 2, reach=0.08 * H)
    assert len(dowels) == 2, "no room for dowels"
    for x, y in dowels:
        bottom -= cylinder(x, y, z_split - J["dowel_depth"], J["dowel_depth"] + 0.01, dh)
        top -= cylinder(x, y, z_split - 0.01, J["dowel_depth"] + 0.01, dh)
    # flame pin
    fh = J["flame_pin_d"] + HOLE_CLEARANCE
    mask, x0, y0, res = section_raster(man, z_flame)
    fp = far_points(mask, x0, y0, res, fh / 2 + 1.2, 1)
    assert fp, "flame base too small for a pin"
    (fx, fy), = fp
    top -= cylinder(fx, fy, z_flame - J["flame_depth"], J["flame_depth"] + 0.01, fh)
    flame -= cylinder(fx, fy, z_flame - 0.01, J["flame_depth"] + 0.01, fh)
    # screw pilot holes under the base, on the largest circle that stays inside solid material
    mask, x0, y0, res = section_raster(man, 3.0)
    edt = ndimage.distance_transform_edt(mask) * res
    screws = None
    for R in np.arange(min(50.0, 0.33 * min(mask.shape) * res), 20.0, -2.0):   # stay well inside the plywood disc
        pts = [(R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for a in (90, 210, 330)]
        ij = [(int((x - x0) / res), int((y - y0) / res)) for x, y in pts]
        if all(0 <= i < mask.shape[0] and 0 <= j < mask.shape[1] and edt[i, j] >= 6.0 for i, j in ij):
            screws = (round(R), pts)
            break
    assert screws, "no room for screw holes"
    for x, y in screws[1]:
        bottom -= cylinder(x, y, -0.01, J["screw_depth"] + 0.01, J["screw_d"])

    pieces = [("1-bottom", bottom), ("2-top", top), ("3-flame", flame)]
    pins = [(f"dowel-{i}", pin(J["dowel_d"], 2 * J["dowel_depth"] - 1.0).translate((0, i * (J["dowel_d"] + 6), 0))) for i in range(3)]
    pins += [(f"flame-pin-{i}", pin(J["flame_pin_d"], 2 * J["flame_depth"] - 1.0).translate((0, -12 - i * (J["flame_pin_d"] + 6), 0))) for i in range(2)]

    summary = dict(model=name, size_cm=int(size), height_mm=round(H_real, 1), split_mm=round(z_split, 1),
                   flame_from_mm=round(z_flame, 1), dowels=[[round(a, 1), round(b, 1)] for a, b in dowels],
                   dowel=f"{J['dowel_d']:.0f} mm x {2*J['dowel_depth']-1:.0f} mm, holes {dh:.1f} mm x {J['dowel_depth']:.0f} mm each side",
                   flame_pin=f"{J['flame_pin_d']:.0f} mm x {2*J['flame_depth']-1:.0f} mm",
                   screws=f"3 pilot holes {J['screw_d']} mm x {J['screw_depth']:.0f} mm deep on a {screws[0]*2} mm circle (4 mm wood screws up through the top disc)",
                   thin_parts_under_3mm=thin[:12], pieces={})
    for pname, pm in pieces:
        assert pm.status() == mf.Error.NoError and len(pm.decompose()) >= 1
        b = pm.bounding_box()
        dims = (b[3] - b[0], b[4] - b[1], b[5] - b[2])
        fits = dims[0] <= PRINTER[0] and dims[1] <= PRINTER[1] and dims[2] <= PRINTER[2]
        fits_turned = dims[1] <= PRINTER[0] and dims[0] <= PRINTER[1] and dims[2] <= PRINTER[2]
        g, h = estimate(pm)
        summary["pieces"][pname] = dict(size_mm=[round(x) for x in dims], fits_printer=bool(fits or fits_turned),
                                        bodies=len(pm.decompose()), volume_cm3=round(pm.volume() / 1000),
                                        est_grams=g, est_hours_06=h, triangles=pm.num_tri())
        group = [(pname, pm.translate((0, 0, -b[2])))]
        if pname == "2-top" and tip is not None:
            flip = tip.rotate((180, 0, 0))
            tb = flip.bounding_box()
            group.append(("tablet-tip", flip.translate((b[3] - tb[3], b[1] - 12 - tb[4], -tb[2]))))
            summary["tablet_tip_mm"] = [round(tb[i + 3] - tb[i]) for i in range(3)]
        write_3mf(os.path.join(folder, f"liberty-{name}-{size}cm-{pname}.3mf"), group,
                  f"Statue of Liberty, {size} cm, {pname}", spec["designer"])
    write_3mf(os.path.join(folder, f"liberty-{name}-{size}cm-4-pins.3mf"), pins, f"Statue of Liberty, {size} cm, pins", spec["designer"])
    tot_g = sum(p["est_grams"] for p in summary["pieces"].values())
    tot_h = [round(sum(p["est_hours_06"][k] for p in summary["pieces"].values()), 1) for k in (0, 1)]
    summary["total"] = dict(est_grams=tot_g, est_hours_06=tot_h)
    json.dump(summary, open(os.path.join(folder, "summary.json"), "w"), indent=1)
    log(f"   pieces: " + "; ".join(f"{k} {v['size_mm']} mm, fits={v['fits_printer']}, ~{v['est_grams']} g" for k, v in summary["pieces"].items()))
    log(f"   total ~{tot_g} g, ~{tot_h[0]}-{tot_h[1]} h (0.6 mm hotend); thin parts <3 mm: {len(thin)}; {time.time()-t0:.0f}s")

    drill_template(os.path.join(folder, "drill-template.pdf"), man, screws, spec, size)
    base = man.slice(3.0).bounds()
    sil = silhouettes([("statue", [bottom, top] + ([tip] if tip is not None else [])), ("flame", [flame])])
    sil.update(model=name, size_cm=int(size), height_mm=round(H_real, 1),
               base_mm=[round(base[2] - base[0]), round(base[3] - base[1])],
               note="Outlines in mm, base centred on (0, 0). side: model y across (she faces -y), z up. top: x, y.")
    json.dump(sil, open(os.path.join(folder, "silhouettes.json"), "w"), separators=(",", ":"))
    summary["base_mm"] = sil["base_mm"]
    json.dump(summary, open(os.path.join(folder, "summary.json"), "w"), indent=1)

    # previews: assembled views, exploded view
    greens = [(111, 168, 152), (96, 156, 140), (240, 190, 60)]
    if tip is not None:
        pieces.append(("tablet-tip", tip))
        greens = greens + [(111, 168, 152)]
    whole, cols = coloured(pieces, greens)
    views = [render(whole, az, 8, H=640, colour=cols) for az in (0, 90, 180, 300)]
    gap = 0.08 * H_real
    expl = [(n, p.translate((0, 0, gap * (0.5 if n == "tablet-tip" else k)))) for k, (n, p) in enumerate(pieces)]
    ew, ecol = coloured(expl, greens)
    views.append(render(ew, 30, 12, H=640, colour=ecol))
    W = sum(v.width for v in views) + 20 * len(views)
    sheet = Image.new("RGB", (W, 700), "white")
    d = ImageDraw.Draw(sheet)
    d.text((10, 8), f"{spec['title']} by {spec['designer']} (CC BY), {size} cm: front, side, back, three-quarter, and the pieces apart "
                    f"(split at {z_split:.0f} mm, flame from {z_flame:.0f} mm). ~{tot_g} g, ~{tot_h[0]}-{tot_h[1]} h on the 0.6 mm hotend (estimate)", fill=(20, 20, 20))
    x = 10
    for v in views:
        sheet.paste(v, (x, 40))
        x += v.width + 20
    sheet.save(os.path.join(folder, "preview.png"))
    return summary


if __name__ == "__main__":
    names = [sys.argv[1]] if len(sys.argv) > 1 else list(MODELS)
    sizes = [sys.argv[2]] if len(sys.argv) > 2 else list(SIZES)
    for n in names:
        for s in sizes:
            build(n, s)
