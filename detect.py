import cv2, numpy as np, sys, glob, os
for f in sorted(sys.argv[1:]):
    img = cv2.imread(f); h,w = img.shape[:2]
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    dark = ((hsv[:,:,2] < 150)).astype(np.uint8)
    n, lab, stats, cent = cv2.connectedComponentsWithStats(dark, 8)
    print(os.path.basename(f), f"{w}x{h}")
    comps = sorted(range(1,n), key=lambda i:-stats[i,4])
    for i in comps[:14]:
        x,y,ww,hh,a = stats[i]
        print(f"  box x={x} y={y} w={ww} h={hh} area={a} cx={int(cent[i][0])} cy={int(cent[i][1])}")
