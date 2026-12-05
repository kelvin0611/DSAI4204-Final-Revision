"""All screenshots collapsed, 2-4 points each, files exist, no duplicates within a page."""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent
SL = root.parent.parent.parent / "_revision" / "slides_jpg"
ok = True
for name in sys.argv[1:] or [p.name for p in (root / "parts").glob("*.html")]:
    s = (root / "parts" / name).read_text()
    if re.search(r'<details[^>]*\sopen', s): print(name, "has <details open>"); ok = False
    imgs = re.findall(r'<img[^>]*src="([^"]+)"', s)
    dup = {x for x in imgs if imgs.count(x) > 1}
    if dup: print(name, "duplicate:", sorted(dup)); ok = False
    for x in imgs:
        k, p = re.match(r'img/(\w+)/(p\d+)\.jpg', x).groups()
        if not (SL / k / (p + '.jpg')).exists(): print(name, "missing:", x); ok = False
    blocks = re.findall(r'<details class="shot[^"]*">(.*?)</details>', s, re.S)
    if sum(len(re.findall(r'<img', b)) for b in blocks) != len(imgs): print(name, "img outside details.shot"); ok = False
    for b in blocks:
        n = len(re.findall(r'<li', b))
        if not 2 <= n <= 4: print(name, "points =", n, re.search(r'src="([^"]+)"', b).group(1)); ok = False
    print(f"{name}: {len(imgs)} screenshots")
print("ALL OK" if ok else "PROBLEMS FOUND")
