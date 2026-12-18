"""Read-only checks on a local Veyrwren 78 release. Requires NumPy and Shapely."""
from __future__ import annotations

import configparser
import csv
import hashlib
from itertools import combinations
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

import numpy as np
from shapely.geometry import MultiPoint

ROOT = Path(__file__).resolve().parent.parent
BINARY = np.dtype([("normal", "<3f4"), ("vertices", "<f4", (3, 3)), ("tag", "<u2")])
TEXT = {".py", ".csv", ".md", ".txt", ".json", ".svg", ".html", ".ini"}


def require(cond, message):
    if not cond:
        raise ValueError(message)


def rows(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def digest(path):
    data = path.read_bytes()
    if path.suffix in TEXT or path.name in {".gitattributes", ".gitignore"}:
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def check_manifest():
    records = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    for line in records:
        expected, name = line.split("  ", 1)
        path = (ROOT / name).resolve()
        require(path.is_relative_to(ROOT) and path.is_file(), name)
        require(digest(path) == expected, "Checksum mismatch for " + name)
    return len(records)


def triangles(record):
    key = record["id"]
    data = (ROOT / record["file"]).read_bytes()
    count = int.from_bytes(data[80:84], "little")
    require(count == int(record["triangles"]) and len(data) == 84 + 50 * count, key)
    rec = np.frombuffer(data, dtype=BINARY, offset=84)
    tri = rec["vertices"].astype(float)
    a, b, c = tri.transpose(1, 0, 2)
    n = np.cross(b - a, c - a)
    areas = np.linalg.norm(n, axis=1)
    require(areas.min() > 0, f"{key} has zero-area triangles")
    require(np.all((n * rec["normal"]).sum(axis=1) > .99 * areas), f"{key} normals")
    require(np.sum(n * a) / 6 > 0, f"{key} has non-positive volume")
    vertices, ids = np.unique(tri.reshape(-1, 3), axis=0, return_inverse=True)
    facets = ids.reshape(-1, 3)
    edges = np.vstack([facets[:, [i, (i + 1) % 3]] for i in range(3)])
    counts = np.unique(np.sort(edges, axis=1), axis=0, return_counts=True)[1]
    require((counts == 2).all(), f"{key} is not a closed two-face edge mesh")
    require(len(np.unique(edges, axis=0)) == len(edges), f"{key} inconsistent winding")
    dims = np.array([float(record["print_" + s + "_mm"]) for s in "XYZ"])
    require(np.allclose(vertices.min(axis=0), 0, atol=.001), f"{key} origin")
    require(np.allclose(np.ptp(vertices, axis=0), dims, atol=.001), f"{key} size")
    require(np.all(dims <= [220, 220, 250]), f"{key} exceeds print volume")
    return tri


def check_plate(plate, parts):
    """Compare ordered facets after the plate's rigid Z rotation and translation."""
    with ZipFile(ROOT / plate["file"]) as archive:
        require(archive.testzip() is None, plate["plate"])
        model = ElementTree.fromstring(archive.read("3D/3dmodel.model"))
    require(model.get("unit") == "millimeter", plate["plate"])
    objects = model.findall(".//{*}object")
    items = model.findall(".//{*}item")
    require([i.get("objectid") for i in items] == [o.get("id") for o in objects], plate["plate"])
    require(all(i.get("transform") is None for i in items), "Unexpected extra transform")
    keys = plate["part_ids"].split()
    require([o.get("name").split()[0] for o in objects] == keys, plate["plate"])
    brim = float(plate["brim_mm"])
    hulls = []
    for key, obj in zip(keys, objects):
        v = np.array([[float(p.get(a)) for a in "xyz"] for p in obj.findall(".//{*}vertex")])
        f = np.array([[int(p.get(a)) for a in ("v1", "v2", "v3")] for p in obj.findall(".//{*}triangle")])
        require(f.min() >= 0 and f.max() < len(v), key)
        require(v[:, :2].min() >= brim and v[:, :2].max() <= 220 - brim, f"{key} brim")
        require(abs(v[:, 2].min()) < .001 and v[:, 2].max() <= 250, f"{key} height")
        hulls.append(MultiPoint(v[:, :2]).convex_hull)
        a = parts[key].reshape(-1, 3)
        b = v[f].reshape(-1, 3)
        require(a.shape == b.shape and np.allclose(a[:, 2], b[:, 2], atol=1e-5), f"{key} z match")
        u = a[:, :2] - a[:, :2].mean(axis=0)
        w = b[:, :2] - b[:, :2].mean(axis=0)
        left, _, right = np.linalg.svd(u.T @ w)
        rot = left @ right
        require(np.linalg.det(rot) > .999 and abs(u @ rot - w).max() < .0001, f"{key} plate geometry")
    for a, b in combinations(hulls, 2):
        require(a.distance(b) > 2 * brim - .001, f"{plate['plate']} spacing")


def verify():
    count = check_manifest()
    parts = {p["id"]: triangles(p) for p in rows("data/parts.csv")}
    plates = rows("data/plates.csv")
    require(len(parts) == 54 and len(plates) == 12, "Unexpected release inventory")
    for rec in plates:
        check_plate(rec, parts)
    profiles = configparser.ConfigParser(interpolation=None)
    profiles.read(ROOT / "print/Veyrwren-78-PrusaSlicer.ini", encoding="utf-8")
    require(len(profiles.sections()) == 18, "Unexpected preset count")
    for name in profiles.sections():
        require(name.startswith("print:"), "Non-print preset found")
        require(not ({"start_gcode", "end_gcode"} & set(profiles[name])), name)
    for job in rows("data/slicing.csv"):
        require(job["input_sha256"] == digest(ROOT / job["file"]), job["job"])
    print(f"Verified {count} checksums, {len(parts)} meshes, {len(plates)} plates and 18 presets.")


if __name__ == "__main__":
    verify()
