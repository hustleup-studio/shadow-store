#!/usr/bin/env python3
"""Remove 777 digit bands: mask solid band rects minus protect zones, fill by per-row interpolation."""
import cv2, numpy as np, json, os

JOBS = json.load(open("/tmp/shadow-store/specs2.json"))
os.makedirs("/tmp/cleaned", exist_ok=True)

def fill(img, mask):
    out = img.copy()
    H, W = mask.shape
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)[:, :, 2].astype(np.int16)
    for y in range(H):
        row = mask[y]
        if not row.any():
            continue
        xs = np.where(row > 0)[0]
        s = xs[0]; prev = xs[0]; runs = []
        for x in xs[1:]:
            if x == prev + 1:
                prev = x
            else:
                runs.append((s, prev)); s = x; prev = x
        runs.append((s, prev))
        for a, b in runs:
            li = a - 1
            while li >= 0 and mask[y, li] > 0: li -= 1
            ri = b + 1
            while ri < W and mask[y, ri] > 0: ri += 1
            lc = img[y, li].astype(np.float32) if li >= 0 and hsv[y, li] > 175 else None
            rc = img[y, ri].astype(np.float32) if ri < W and hsv[y, ri] > 175 else None
            n = b - a + 1
            if lc is not None and rc is not None:
                for i, x in enumerate(range(a, b + 1)):
                    t = (i + 1) / (n + 1)
                    out[y, x] = (lc * (1 - t) + rc * t).astype(np.uint8)
            elif lc is not None:
                out[y, a:b+1] = lc.astype(np.uint8)
            elif rc is not None:
                out[y, a:b+1] = rc.astype(np.uint8)
    return out

for job in JOBS:
    img = cv2.imread(job["src"]); assert img is not None, job["src"]
    H, W = img.shape[:2]
    dw, dh = job["disp"]
    sx, sy = W / dw, H / dh
    def S(pts): return [[round(x * sx), round(y * sy)] for x, y in pts]
    mask = np.zeros((H, W), np.uint8)
    for band in job["bands"]:
        cv2.fillPoly(mask, [np.array(S(band), np.int32)], 255)
    for prot in job.get("protect", []):
        pm = np.zeros((H, W), np.uint8)
        cv2.fillPoly(pm, [np.array(S(prot), np.int32)], 255)
        mask = cv2.bitwise_and(mask, cv2.bitwise_not(pm))
    mask = cv2.erode(mask, np.ones((3, 3), np.uint8))  # stay clear of panel borders
    out = fill(img, mask)
    dst = "/tmp/cleaned/" + os.path.basename(job["src"])
    cv2.imwrite(dst, out, [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(os.path.basename(job["src"]), "masked", int((mask > 0).sum()))
