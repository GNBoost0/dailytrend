#!/usr/bin/env python3
"""Images responsives de DailyTrend.

Pour chaque image de public/images/, génère à côté de l'original :
  <nom>-<largeur>.webp   (une par largeur utile, sans agrandir jamais)
  <nom>-<largeur>.avif   (idem, si l'encodeur AVIF est disponible)

Il écrit aussi public/images/manifest.json : pour chaque original, les variantes
réellement présentes. Le composant <Picture> le lit pour ne promettre au
navigateur que des fichiers qui existent.

L'original n'est jamais modifié ni supprimé : il reste la source et le repli
pour les navigateurs sans WebP. Un fichier est régénéré seulement si l'original
est plus récent que la variante. Les variantes orphelines (original disparu)
sont supprimées.

Usage:
  optimize-images.py            tout public/images
  optimize-images.py FICHIER    seulement ces fichiers (nouveaux articles)
  optimize-images.py --check    sortie: liste des images sans variantes (code 1 s'il en manque)
"""
import sys
import os
import re
import concurrent.futures as cf

from PIL import Image, features

PUBLIC_IMAGES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public", "images")
EXTS = (".jpg", ".jpeg", ".png")
WIDTHS = (480, 800, 1200)
AVIF = features.check("avif")  # Pillow >= 11.2 avec libavif
VARIANT_RE = re.compile(r"-(\d+)\.(webp|avif)$")
MANIFEST = os.path.join(PUBLIC_IMAGES, "manifest.json")
WORKERS = max(1, min(8, (os.cpu_count() or 2) - 2))


def originals(roots):
    for root in roots:
        if os.path.isfile(root):
            yield root
            continue
        for d, _, files in os.walk(root):
            for f in sorted(files):
                if f.lower().endswith(EXTS) and not VARIANT_RE.search(f):
                    yield os.path.join(d, f)


def width_of(src):
    """Largeur de l'original. Lève une exception si le fichier n'est pas une image."""
    with Image.open(src) as im:
        return im.size[0]


def variants(src):
    """Chemins des variantes attendues pour une image."""
    base, ext = os.path.splitext(src)
    w = width_of(src)
    ws = [n for n in WIDTHS if n <= w] or [w]   # image < 480 px: une seule variante
    out = [f"{base}-{n}.webp" for n in ws]
    if AVIF:
        out += [f"{base}-{n}.avif" for n in ws]
    return out


def optimize(src):
    """Retourne (src, [fichiers écrits], [fichiers supprimés], erreur ou None)."""
    try:
        written, removed = [], []
        expected = set(variants(src))
        base = os.path.splitext(src)[0]
        folder = os.path.dirname(src)
        for f in os.listdir(folder):
            p = os.path.join(folder, f)
            if f.startswith(os.path.basename(base)) and VARIANT_RE.search(f) and p not in expected:
                os.remove(p)
                removed.append(p)
        src_mtime = os.path.getmtime(src)
        with Image.open(src) as im0:
            for dst in sorted(expected):
                if os.path.exists(dst) and os.path.getmtime(dst) >= src_mtime:
                    continue
                im = im0.convert("RGBA" if "A" in im0.getbands() else "RGB")
                m = re.search(r"-(\d+)\.(webp|avif)$", dst)
                ext, w = m.group(2), int(m.group(1))
                im = im.resize((w, round(im.size[1] * w / im.size[0])), Image.LANCZOS) if w < im.size[0] else im
                if ext == "avif":
                    im.save(dst, "AVIF", quality=45, speed=6)
                else:
                    im.save(dst, "WEBP", quality=78, method=6)
                written.append(dst)
        return src, written, removed, None
    except Exception as e:  # une image illisible ne doit pas arrêter les autres
        return src, [], [], f"{e}"


def write_manifest(srcs):
    """{"/images/x.jpg": {"webp": [480, 800], "avif": [480]}, ...} — que des fichiers présents."""
    import json
    m = {}
    for s in srcs:
        rel = "/" + os.path.relpath(s, os.path.dirname(PUBLIC_IMAGES)).replace(os.sep, "/")
        webp = sorted(int(v.rsplit("-", 1)[1].split(".")[0]) for v in variants(s) if v.endswith(".webp") and os.path.exists(v))
        avif = sorted(int(v.rsplit("-", 1)[1].split(".")[0]) for v in variants(s) if v.endswith(".avif") and os.path.exists(v))
        if webp:
            m[rel] = {"webp": webp, "avif": avif}
    tmp = MANIFEST + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(m, f, separators=(",", ":"), sort_keys=True)
    os.replace(tmp, MANIFEST)


def main(argv):
    if "--check" in argv:
        missing, unreadable = [], []
        for s in originals([PUBLIC_IMAGES]):
            try:
                vs = variants(s)
            except Exception:
                unreadable.append(s)
                continue
            if any(not os.path.exists(v) for v in vs):
                missing.append(s)
        for m in missing + unreadable:
            print(("ILLISIBLE " if m in unreadable else "") + m)
        return 1 if (missing or unreadable) else 0
    roots = [a for a in argv if not a.startswith("--")] or [PUBLIC_IMAGES]
    full = roots == [PUBLIC_IMAGES]
    srcs = list(originals(roots))
    n_w = n_d = 0
    errors = []
    with cf.ThreadPoolExecutor(WORKERS) as ex:
        for src, written, removed, err in ex.map(optimize, srcs):
            n_w += len(written)
            n_d += len(removed)
            if err:
                errors.append((src, err))
    if full:   # manifeste global seulement sur un passage complet
        write_manifest([s for s in srcs if s not in {e[0] for e in errors}])
    else:      # passage partiel: fusionner avec le manifeste existant
        import json
        old = json.load(open(MANIFEST)) if os.path.exists(MANIFEST) else {}
        keep = {k: v for k, v in old.items() if os.path.exists(PUBLIC_IMAGES.rsplit("/images", 1)[0] + k)}
        write_manifest([s for s in srcs if s not in {e[0] for e in errors}] +
                       [os.path.join(PUBLIC_IMAGES, k[len("/images/"):]) for k in keep])
    print(f"{len(srcs)} images · {n_w} variantes écrites · {n_d} supprimées · AVIF {'oui' if AVIF else 'non'}")
    for src, err in errors[:10]:
        print(f"  ⚠️ {os.path.relpath(src, PUBLIC_IMAGES)}: {err}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
