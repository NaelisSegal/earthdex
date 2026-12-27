"""Mali ring: size, shape and rarity from the Copernicus GLO-30 elevation model.
Needs numpy, scipy, rasterio and internet access. Run: python analyze.py
Writes results.json, profile.csv and scan.csv beside this file.

Scan rule, fixed before the scan was run (the ring itself was already known):
  score = second lowest, over 12 directions, of
          (highest ground at 0.9, 1.0, 1.1 R) - (higher of the ground at 0.6 R and 1.4 R)
  for R = 1.0, 1.25, 1.5, 1.75, 2.0 km, on heights averaged to 3 arcseconds (about 90 m).
"""
import json, os, csv
import numpy as np, rasterio
from concurrent.futures import ThreadPoolExecutor
from scipy.ndimage import map_coordinates, maximum_filter
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
LAT, LON = 20.8388, -4.7995          # starting centre, refined below
KNOWN = {"Tenoumer (crater)": (22.918, -10.405), "Talemzane (crater)": (33.315, 4.035),
         "Ouarkziz (crater)": (29.010, -7.551), "BP (crater)": (25.320, 24.340)}
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", AWS_NO_SIGN_REQUEST="YES")

def tile(la, lo):
    n = f"Copernicus_DSM_COG_10_{'N' if la>=0 else 'S'}{abs(la):02d}_00_{'E' if lo>=0 else 'W'}{abs(lo):03d}_00_DEM"
    d = os.environ.get("DEM_DIR")                                  # optional folder of tiles already downloaded
    src = f"{d}/{n}.tif" if d else f"/vsicurl/https://copernicus-dem-30m.s3.amazonaws.com/{n}/{n}.tif"
    for _ in range(3):
        try:
            with rasterio.open(src) as s: return s.read(1).astype("f4")
        except Exception as e: err = e
    raise RuntimeError(f"{n}: {err}")

def scan(z, la0):
    """Best-scoring rings in a one-degree tile whose south edge is la0."""
    z = z[:3600, :3600].reshape(1200, 3, 1200, 3).mean((1, 3))
    ky, kx = 110.7/1200, 111.32*np.cos(np.radians(la0+.5))/1200     # km per cell
    best, rad = np.full(z.shape, -99., "f4"), np.zeros(z.shape, "f4")
    def at(r, t): return np.roll(z, (round(r*np.cos(t)/ky), -round(r*np.sin(t)/kx)), (0, 1))
    for R in (1., 1.25, 1.5, 1.75, 2.):
        s = [np.maximum.reduce([at(f*R, t) for f in (.9, 1., 1.1)]) - np.maximum(at(.6*R, t), at(1.4*R, t)) for t in np.arange(12)*np.pi/6]
        q = np.partition(np.array(s), 1, 0)[1]; k = q > best; best[k] = q[k]; rad[k] = R
    e = 40; best[:e] = best[-e:] = -99; best[:, :e] = best[:, -e:] = -99
    pk = np.argwhere((best == maximum_filter(best, 31)) & (best > 1))
    return sorted(((float(best[r, c]), la0+1-(r+.5)/1200, (c+.5)/1200, float(rad[r, c])) for r, c in pk), reverse=True)

def shape(z):
    kx, ky = 111320*np.cos(np.radians(LAT)), 110700
    def samp(x, y): return map_coordinates(z, [(21-LAT-y/ky)*3600-.5, (LON+5+x/kx)*3600-.5], order=1)
    th = np.radians(np.arange(0, 360, 5)); R = np.arange(0, 4001, 25.); cx = cy = 0.
    for _ in range(5):                                             # refine the centre on the crest
        P = np.array([samp(cx+R*np.sin(t), cy+R*np.cos(t)) for t in th]); k = (R >= 1000) & (R <= 1900)
        cr = R[k][P[:, k].argmax(1)]; X, Y = cx+cr*np.sin(th), cy+cr*np.cos(th)
        f = least_squares(lambda p: np.hypot(X-p[0], Y-p[1])-p[2], [cx, cy, 1500], loss="soft_l1", f_scale=100); cx, cy, r0 = f.x
    res = np.hypot(X-cx, Y-cy)-r0
    P = np.array([samp(cx+R*np.sin(t), cy+R*np.cos(t)) for t in th])
    floor = np.median(P[:, (R >= 500) & (R <= 1000)], 1); out = np.median(P[:, (R >= 2200) & (R <= 3000)], 1); crest = P[:, k].max(1)
    s = lambda v: v.reshape(12, 6).mean(1)
    g = np.arange(-600, 601, 20.); GX, GY = np.meshgrid(g, g); H = samp(cx+GX, cy+GY); fl = float(np.median(floor)); hill = H > fl+.5*(H.max()-fl)
    hx, hy = GX[hill].mean(), GY[hill].mean()
    return dict(centre_lat=round(LAT+cy/ky, 4), centre_lon=round(LON+cx/kx, 4), crest_diameter_km=round(2*r0/1000, 2),
                crest_scatter_m=round(float(np.std(res))), crest_radius_16_84_m=[round(float(v)) for v in np.percentile(np.hypot(X-cx, Y-cy), (16, 84))],
                crest_above_floor_m=[round(float(v), 1) for v in (s(crest-floor).min(), np.median(crest-floor), s(crest-floor).max())],
                crest_above_outside_m=[round(float(v), 1) for v in (s(crest-out).min(), np.median(crest-out), s(crest-out).max())],
                floor_minus_outside_m=round(float(np.median(floor)-np.median(out)), 1),
                hill_above_floor_m=round(float(H.max()-fl), 1), hill_width_half_height_m=round(2*float(np.sqrt(hill.sum()*400/np.pi))),
                hill_offset_m=round(float(np.hypot(hx, hy)))), R, P

if __name__ == "__main__":
    around = [(a, b) for a in (19, 20, 21) for b in (-6, -5, -4)]
    kt = {n: (int(np.floor(a)), int(np.floor(b))) for n, (a, b) in KNOWN.items()}
    todo = sorted(set(around) | set(kt.values()))
    def job(t): z = tile(*t); return t, scan(z, t[0]), (z if t == (20, -5) else None)
    rows, big = {}, None
    with ThreadPoolExecutor(3) as ex:
        for t, r, z in ex.map(job, todo): rows[t] = r; big = z if z is not None else big
    out, R, P = shape(big)
    near = sorted(((s, a, t[1]+b, r) for t in around for s, a, b, r in rows[t]), reverse=True)
    dk = lambda a, b, c, d: 111.2*np.hypot(a-c, (b-d)*np.cos(np.radians(a)))
    me = [i for i, q in enumerate(near) if dk(q[1], q[2], LAT, LON) < 1]
    out["scan"] = dict(tiles=9, area_km2=round(sum((110.7*.933)*(111.32*np.cos(np.radians(a+.5))*.933) for a, _ in around), -2), ring_rank=me[0]+1 if me else None,
                       ring_score_m=round(near[me[0]][0], 1) if me else None, next_best_m=[round(q[0], 1) for i, q in enumerate(near) if i not in me[:1]][:5], n_peaks_over_1m=len(near))
    out["known_craters"] = {}
    for n, (a, b) in KNOWN.items():
        t = kt[n]; h = [(i+1, round(s, 1), r) for i, (s, x, y, r) in enumerate(rows[t]) if dk(x, t[1]+y, a, b) < 1.5]
        out["known_craters"][n] = dict(rank=h[0][0], score_m=h[0][1], R_km=h[0][2], best_other_m=round(rows[t][0 if h[0][0] > 1 else 1][0], 1)) if h else "not found"
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1); print(json.dumps(out, indent=1))
    with open(os.path.join(HERE, "profile.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["radius_km", "median_height_m", "p16_m", "p84_m"])
        for i in range(0, len(R), 4): w.writerow([R[i]/1000, *[round(float(v), 2) for v in (np.median(P[:, i]), *np.percentile(P[:, i], (16, 84)))]])
    with open(os.path.join(HERE, "scan.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["rank", "score_m", "lat", "lon", "radius_km"])
        for i, q in enumerate(near[:50]): w.writerow([i+1, round(q[0], 2), round(q[1], 4), round(q[2], 4), q[3]])
