"""Standard-library checks of recorded geometry. Run with Python 3.10+."""

from pathlib import Path
import csv, json, math as m, sys
from math import fsum

root = Path(__file__).resolve().parent


def read(key):
    return json.loads((root / "inputs" / f"{key}.json").read_text(encoding="utf8"))


plan = read("plan110")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def same(actual, target, field="area_abs", rel=plan["rel"]):
    require(
        m.isfinite(actual)
        and m.isfinite(target)
        and m.isclose(actual, target, abs_tol=plan[field], rel_tol=rel),
        f"{field}: {actual} versus {target}",
    )


def fan(regions):
    """Quadratic three-point quadrature on oriented triangles with a common pole."""
    points = []
    lengths = [[], []]
    for poly in regions:
        require(len(poly) > 0, "missing exterior")
        for i, loop in enumerate(poly):
            require(loop[0] == loop[-1] and len(loop) > 3, "open or too short")
            weights = []
            for (x, y), (u, v) in zip(loop, loop[1:]):
                require(all(map(m.isfinite, [x, y, u, v])), "bad vertex")
                lengths[int(i > 0)].append(m.hypot(x - u, y - v))
                w = (x * v - y * u) / 6
                weights.append(w)
                points.extend(
                    [
                        (x / 2, y / 2, w),
                        (u / 2, v / 2, w),
                        ((x + u) / 2, (y + v) / 2, w),
                    ]
                )
            require(fsum(weights) * (1 if i == 0 else -1) > 0, "ring direction")
    A = fsum(w for x, y, w in points)
    require(A > 0, "nonpositive area")
    gx = fsum(w * x for x, y, w in points) / A
    gy = fsum(w * y for x, y, w in points) / A
    Ix = fsum(w * (y - gy) ** 2 for x, y, w in points)
    Iy = fsum(w * (x - gx) ** 2 for x, y, w in points)
    P = fsum(w * (x - gx) * (y - gy) for x, y, w in points)
    mid = (Ix + Iy) / 2
    dif = m.hypot((Ix - Iy) / 2, P)
    return dict(
        area=A,
        gx=gx,
        gy=gy,
        ix=Ix,
        iy=Iy,
        xy=P,
        i1=mid + dif,
        i2=mid - dif,
        outer=fsum(lengths[0]),
        inner=fsum(lengths[1]),
        holes=sum(len(z) - 1 for z in regions),
        regions=len(regions),
    )


def checked_area(record, regions):
    a = fan(regions)
    require(
        a["holes"] == record["holes"] == 9 and a["regions"] == record["regions"] == 1,
        "ring count",
    )
    same(a["area"], record["area"])
    return a


def compare(a, b):
    for k, v in b.items():
        if k in ("holes", "regions"):
            require(a[k] == v, "topology")
        else:
            same(
                a[k],
                v,
                "moment_abs"
                if k in ("ix", "iy", "xy", "i1", "i2")
                else "area_abs"
                if k == "area"
                else "length_abs",
            )


def controls(obs):
    compare(
        obs["rect"],
        dict(area=96, gx=2, gy=2, ix=12 * 8**3 / 12, iy=8 * 12**3 / 12, xy=0),
    )
    I = (21**4 - 19**4) / 12
    compare(obs["box"], dict(area=80, gx=0, gy=0, ix=I, iy=I, xy=0))
    require(obs["box"]["theta"] is None, "square has no unique axis")
    R, r = plan["annulus_radii"]
    err = []
    for n, a in zip(plan["annulus_n"], obs["annuli"], strict=True):
        b = m.tau / n
        A = n * m.sin(b) * (R * R - r * r) / 2
        I = n * m.sin(b) * (2 + m.cos(b)) * (R**4 - r**4) / 24
        compare(a, dict(area=A, ix=I, iy=I, xy=0, gx=0, gy=0))
        require(a["theta"] is None, "annulus direction")
        gaps = [
            1 - a["area"] / (m.pi * (R**2 - r**2)),
            1 - a["ix"] / (m.pi * (R**4 - r**4) / 4),
        ]
        require(
            all(0 < q < prev for q, prev in zip(gaps, err[-1][1:] if err else [1, 1])),
            "annulus convergence",
        )
        err.append([n, *gaps])
    return err


def windows(obs):
    for a in obs["windows"]:
        same(a, 39)
    require(len(obs["windows"]) == len(plan["domain_origins"]), "origin count")
    same(obs["square_period"][0], 39)
    same(obs["square_period"][1], 400)
    out = []
    for n, v in zip(plan["square_counts"], obs["patch"], strict=True):
        B = (20 * n + 1) ** 2
        A = B - 361 * n * n
        x, y, X, Y = v["box"]
        same((X - x) * (Y - y), B)
        same(v["area"], A)
        require(v["holes"] == n * n, "square holes")
        out.append([n, A, B, A / B])
    return out


def rigid(ref, obs):
    result = []
    for (deg, dx, dy), v in zip(plan["moves"], obs["transformed"], strict=True):
        t = m.radians(deg)
        c, s = m.cos(t), m.sin(t)
        ix, iy, p = ref["ix"], ref["iy"], ref["xy"]
        u = dict(
            ref,
            gx=c * ref["gx"] - s * ref["gy"] + dx,
            gy=s * ref["gx"] + c * ref["gy"] + dy,
            ix=c * c * ix + s * s * iy + 2 * c * s * p,
            iy=s * s * ix + c * c * iy - 2 * c * s * p,
            xy=c * s * (iy - ix) + (c * c - s * s) * p,
        )
        compare(v, u)
        # Check the larger principal value by evaluating the moment about the reported axis.
        q = m.radians(v["theta"])
        same(
            u["ix"] * m.cos(q) ** 2 + u["iy"] * m.sin(q) ** 2 - u["xy"] * m.sin(2 * q),
            ref["i1"],
            "moment_abs",
        )
        result.append(
            dict(
                deg=deg,
                area=abs(v["area"] - ref["area"]),
                centroid=m.hypot(v["gx"] - u["gx"], v["gy"] - u["gy"]),
                moment=max(abs(v[k] - u[k]) for k in ["ix", "iy", "xy", "i1", "i2"]),
            )
        )
    return result


def matrix(data):
    require(len(data) == 120, "record count")
    counts = {}
    pairs = {}
    for row in data:
        i, k, scope = row["id"], row["preset"], row["scope"]
        key = i, k
        dim = 2 if int(i) <= 32 else 3
        require(row["status"] == "OK" and int(row["dim"]) == dim, "flags")
        require(
            scope in ("unit", "array") and scope not in counts.setdefault(key, {}),
            "scope",
        )
        fields = json.loads(row["parameters_mm_deg_count"])
        require(
            fields and json.loads(row["settings"])["cut"] == row["cut"], "parameters"
        )
        size = "1" if scope == "unit" else ("2x2x1" if dim == 2 else "2x2x2")
        require(row["size"] == size, "array dimensions")
        pair = (fields, json.loads(row["settings"]))
        require(pair == pairs.setdefault(key, pair), "paired settings")
        for field in ("area_mm2", "Ix_mm4", "Iy_mm4", "OBB_mm2"):
            require(row[field] == "N/A" if dim == 3 else float(row[field]) > 0,
                    "dimension-specific measurement")
        num, den = map(float, [row["material_raw"], row["domain_raw"]])
        require(0 < num <= den and m.isfinite(den), "fraction")
        same(100 * num / den, float(row["fill_%"]), "printed_abs", plan["printed_rel"])
        same(den, float(row["domain_mm2_or_mm3"]), "printed_abs", plan["printed_rel"])
        if scope == "array":
            require(
                row["reference"] == "finite" and row["basis"] == "AABB", "finite domain"
            )
            same(
                num,
                float(row["area_mm2" if dim == 2 else "volume_mm3"]),
                "printed_abs",
                plan["printed_rel"],
            )
        else:
            require(
                row["reference"] == "periodic" and row["basis"] == "primitive",
                "periodic domain",
            )
        if i == "002":
            same(num / den, 39 / 400 if scope == "unit" else 237 / 1681, "fraction_abs")
        counts[key][scope] = num / den
    require(
        len(counts) == 60 and {int(k[0]) for k in counts} == set(range(1, 39)),
        "coverage",
    )
    delta = [v["array"] - v["unit"] for v in counts.values()]
    return dict(
        pairs=len(delta),
        larger=sum(v > plan["fraction_abs"] for v in delta),
        smaller=sum(v < -plan["fraction_abs"] for v in delta),
        unchanged=sum(abs(v) <= plan["fraction_abs"] for v in delta),
    )


def exchange(a, obs, ex, series):
    same(obs["depth"], 10)
    same(obs["thickness"], 1.2)
    P = a["outer"] + a["inner"]
    S = 2 * a["area"] + P * obs["depth"]
    V = a["area"] * obs["depth"]
    results = {}
    for tag, ref in [("006", dict(surface=S, volume=V)), ("033", obs["033"])]:
        for fmt in ["stl", "step"]:
            v = ex[tag][fmt]
            require(
                v["triangles"] > 0 if fmt == "stl" else v["solids"] == 1,
                "exchange shape",
            )
            for field in ("surface", "volume"):
                q = v[field] / ref[field] - 1
                require(m.isfinite(q) and q > -1, "exchange measurement")
                results[tag + "_" + fmt + "_" + field] = q
                if (tag, fmt) != ("033", "step"):
                    require(
                        abs(q) <= plan[fmt.upper() + "_relative"], "exchange residual"
                    )
    for k in ("surface", "volume"):
        same(series[1][k], obs["033"][k])
        ref = ex["033"]["step"][k]
        errors = [abs(q[k] / ref - 1) for q in series]
        require(
            [q["q"] for q in series] == [12, 24, 48, 96]
            and all(x > y for x, y in zip(errors, errors[1:])),
            "mesh trend",
        )
    return dict(P=P, S=S, V=V, relative=results)


def mesh_check(mesh, readback):
    """Directed edge balance and integration by projected heights over the XY plane."""
    from collections import Counter

    points = mesh["points"]
    faces = mesh["faces"]
    require(len(faces) == readback["triangles"], "triangle count")
    edges = Counter()
    v = []
    s = []
    for i, j, k in faces:
        require(0 <= min(i, j, k) and max(i, j, k) < len(points), "face indices")
        edges.update([(i, j), (j, k), (k, i)])
        a, b, c = points[i], points[j], points[k]
        x, y, z = [u - w for u, w in zip(b, a)]
        X, Y, Z = [u - w for u, w in zip(c, a)]
        nx, ny, nz = y * Z - z * Y, z * X - x * Z, x * Y - y * X
        s.append(m.hypot(nx, ny, nz) / 2)
        v.append(nz * (a[2] + b[2] + c[2]) / 6)
    require(
        min(s) > 0 and all(n == 1 and edges[b, a] == 1 for (a, b), n in edges.items()),
        "triangle orientation or connectivity",
    )
    same(fsum(s), readback["surface"])
    same(fsum(v), readback["volume"])
    return dict(faces=len(faces), vertices=len(points), volume=fsum(v), surface=fsum(s))


def verify():
    obs = read("measurements")
    a = checked_area(read("observations")["section"], read("section006"))
    compare(obs["editor"], a)
    h = fan(read("chiral012"))
    compare(obs["012_3x3"], h)
    with (root / "inputs/matrix.csv").open(encoding="utf8") as f:
        mat = matrix(list(csv.DictReader(f)))
    return dict(
        V7_006=a,
        V7_012=h,
        annulus_relative_deficit=controls(obs),
        V8=windows(obs),
        V9=rigid(a, obs),
        V10=exchange(a, obs, read("exchanges"), read("refine033")),
        matrix=mat,
        mesh033=mesh_check(read("cubic033"), read("exchanges")["033"]["stl"]),
    )


if __name__ == "__main__":
    s = json.dumps(verify(), indent=2, allow_nan=False) + "\n"
    print(s, end="")
    if "--save" in sys.argv:
        (root / "results" / "extension.json").write_text(s, encoding="utf8")
