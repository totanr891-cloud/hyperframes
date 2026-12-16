"""Build Web-Mercator Sentinel-2 L2A true-colour mosaics from the public AWS COG bucket.
usage: python3 s2mosaic.py NAME lon0 lat0 lon1 lat1 res_m [months...]
"""
import json, os, subprocess, sys, re
import numpy as np
import mgrs, rasterio
from rasterio.warp import reproject, Resampling, transform_bounds
from rasterio.transform import from_origin
from rasterio.enums import Resampling as RS

os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
os.environ.setdefault("CPL_VSIL_CURL_ALLOWED_EXTENSIONS", ".tif")
os.environ.setdefault("CURL_CA_BUNDLE", "/root/.ccr/ca-bundle.crt")
os.environ.setdefault("GDAL_HTTP_MULTIRANGE", "YES")
os.environ.setdefault("GDAL_HTTP_MERGE_CONSECUTIVE_RANGES", "YES")
B = "https://sentinel-cogs.s3.us-west-2.amazonaws.com"
OUT = "/home/user/hyperframes/fact_tr_pyramid/dl/s2"
os.makedirs(OUT, exist_ok=True)
CACHE = OUT + "/scene_cache.json"
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


def curl(url):
    return subprocess.run(["curl", "-sS", "--max-time", "60", url], capture_output=True, text=True).stdout


def tiles_for(lon0, lat0, lon1, lat1):
    m = mgrs.MGRS()
    s = set()
    for lat in np.arange(lat0, lat1 + 0.01, 0.2):
        for lon in np.arange(lon0, lon1 + 0.01, 0.2):
            t = m.toMGRS(lat, lon, MGRSPrecision=0)
            s.add(t[:5])
    return sorted(s)


def best_scenes(tile, months):
    key = tile + "|" + ",".join(months)
    if key in cache:
        return cache[key]
    z, band, sq = tile[:2], tile[2], tile[3:5]
    cands = []
    for ym in months:
        y, mo = ym.split("-")
        x = curl(f"{B}/?list-type=2&prefix=sentinel-s2-l2a-cogs/{int(z)}/{band}/{sq}/{y}/{int(mo)}/&delimiter=/")
        for p in re.findall(r"<Prefix>([^<]+_L2A/)</Prefix>", x):
            sid = p.rstrip("/").split("/")[-1]
            try:
                j = json.loads(curl(f"{B}/{p}{sid}.json"))
                pr = j["properties"]
                cc = pr.get("eo:cloud_cover", 100)
                cov = pr.get("sentinel:data_coverage", pr.get("s2:nodata_pixel_percentage", None))
                if "s2:nodata_pixel_percentage" in pr:
                    cov = 100 - pr["s2:nodata_pixel_percentage"]
                cands.append((cc, -(cov or 0), p + "TCI.tif"))
            except Exception as e:
                print("  skip", sid, e)
    # prefer full coverage scenes with low cloud; keep a few for gap filling
                if cc < 1.5 and (cov or 0) > 97 and len(cands) >= 2:
                    break
            except Exception as e:
                print("  skip", sid, e)
        if any(c[0] < 1.5 and -c[1] > 97 for c in cands):
            break
    cands.sort(key=lambda c: (c[0] > 2, -c[1] < 95, c[0], c[1]))
    res = [c[2] for c in cands[:3]]
    cache[key] = res
    return res


def main():
    name = sys.argv[1]
    lon0, lat0, lon1, lat1, res = map(float, sys.argv[2:7])
    months = sys.argv[7:] or ["2023-10", "2023-11"]
    l, b, r, t = transform_bounds("EPSG:4326", "EPSG:3857", lon0, lat0, lon1, lat1)
    W = int((r - l) / res); H = int((t - b) / res)
    dst_t = from_origin(l, t, res, res)
    dst = np.zeros((3, H, W), np.uint8)
    print(name, W, H, flush=True)
    from concurrent.futures import ThreadPoolExecutor
    tl = tiles_for(lon0, lat0, lon1, lat1)
    print(len(tl), "tiles", flush=True)
    with ThreadPoolExecutor(12) as ex:
        sc = list(ex.map(lambda t: best_scenes(t, months), tl))
    json.dump(cache, open(CACHE, "w"), indent=1)
    def load(url):
            try:
                with rasterio.open(B + "/" + url) as src:
                    # factor so that source pixel ~ dest pixel/1.5
                    f = max(1, int(res / 10 / 1.5))
                    ovs = [1] + src.overviews(1)
                    f = max([o for o in ovs if o <= f] or [1])
                    data = src.read(out_shape=(3, src.height // f, src.width // f), resampling=RS.average)
                    st = src.transform * src.transform.scale(src.width / data.shape[2], src.height / data.shape[1])
                    bl, bb, br, bt = transform_bounds(src.crs, "EPSG:3857", *src.bounds)
                    c0 = max(0, int((bl - l) / res) - 2); c1 = min(W, int((br - l) / res) + 2)
                    r0 = max(0, int((t - bt) / res) - 2); r1 = min(H, int((t - bb) / res) + 2)
                    if c1 <= c0 or r1 <= r0: return None
                    tmp = np.zeros((3, r1 - r0, c1 - c0), np.uint8)
                    wt = from_origin(l + c0 * res, t - r0 * res, res, res)
                    reproject(data, tmp, src_transform=st, src_crs=src.crs, dst_transform=wt, dst_crs="EPSG:3857",
                              resampling=Resampling.cubic, src_nodata=0, dst_nodata=0)
                    return (r0, c0, tmp)
            except Exception as e:
                print("  err", url, e, flush=True)
                return None
    # first pass: best scene of each tile; second pass: fill holes with alternates
    for rank in range(3):
        urls = [s[rank] for s in sc if len(s) > rank]
        with ThreadPoolExecutor(8) as ex:
            for tmp in ex.map(load, urls):
                if tmp is None: continue
                r0, c0, tmp = tmp
                sub = dst[:, r0:r0 + tmp.shape[1], c0:c0 + tmp.shape[2]]
                hole = (sub.sum(0) == 0) & (tmp.sum(0) > 0)
                sub[:, hole] = tmp[:, hole]
        print("rank", rank, "empty", (dst.sum(0) == 0).mean(), flush=True)
    from PIL import Image
    Image.fromarray(dst.transpose(1, 2, 0)).save(f"{OUT}/{name}.png")
    json.dump({"bounds_3857": [l, b, r, t], "bbox": [lon0, lat0, lon1, lat1], "res": res, "W": W, "H": H},
              open(f"{OUT}/{name}.json", "w"))
    print("done", (dst.sum(0) == 0).mean(), "empty frac")


main()
