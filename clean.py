#!/usr/bin/env python3
"""Remove 777 backdrop digits from Shadow Store product photos.
Usage: python3 clean.py SPEC.json
SPEC: {"src": "...", "dst": "...", "polys": [{"pts": [[x,y],...], "mode": "dark"|"solid",
       "thresh": 110, "dilate": 2, "protect": [[[x,y],...]]}]}
- mode dark: mask only dark pixels (V<thresh) inside polygon, then dilate.
- mode solid: mask the whole polygon.
- protect: list of polygons whose pixels are un-masked at the end (e.g. head/hood).
"""
import cv2, numpy as np, json, sys

spec = json.load(open(sys.argv[1]))
img = cv2.imread(spec["src"])
assert img is not None, spec["src"]
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = np.zeros(img.shape[:2], np.uint8)
for p in spec["polys"]:
    pts = np.array(p["pts"], np.int32)
    pm = np.zeros(img.shape[:2], np.uint8)
    cv2.fillPoly(pm, [pts], 255)
    if p.get("mode") == "solid":
        m = pm
    else:
        dark = (hsv[:, :, 2] < p.get("thresh", 110)).astype(np.uint8) * 255
        m = cv2.bitwise_and(pm, dark)
        d = p.get("dilate", 2)
        if d:
            m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=d)
    mask = cv2.bitwise_or(mask, m)
for prot in spec.get("protect", []):
    pm = np.zeros(img.shape[:2], np.uint8)
    cv2.fillPoly(pm, [np.array(prot, np.int32)], 255)
    mask = cv2.bitwise_and(mask, cv2.bitwise_not(pm))
out = cv2.inpaint(img, mask, spec.get("radius", 5), cv2.INPAINT_TELEA)
cv2.imwrite(spec["dst"], out, [cv2.IMWRITE_JPEG_QUALITY, 92])
# report how much was masked
print("masked px:", int((mask > 0).sum()), "->", spec["dst"])
