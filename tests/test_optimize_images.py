"""Tests de scripts/optimize-images.py. Lancement:
    cd ~/PROJETS/dailytrend && python3 -m unittest discover -s tests -v
"""
import importlib.util
import io
import json
import os
import shutil
import tempfile
import unittest
from unittest import mock

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("oi", os.path.join(ROOT, "scripts", "optimize-images.py"))
oi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(oi)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.imgs = os.path.join(self.tmp, "images")
        os.makedirs(os.path.join(self.imgs, "articles"))
        for p in (mock.patch.object(oi, "PUBLIC_IMAGES", self.imgs), mock.patch.object(oi, "MANIFEST", os.path.join(self.imgs, "manifest.json"))):
            p.start(); self.addCleanup(p.stop)

    def make(self, name, size, fmt="JPEG"):
        p = os.path.join(self.imgs, name)
        im = Image.new("RGB", size, (200, 80, 30))
        if fmt == "PNG":
            im = im.convert("RGBA")
        im.save(p, fmt)
        return p

    def manifest(self):
        with open(oi.MANIFEST) as f:
            return json.load(f)


class Variantes(Base):
    def test_grande_image_a_les_trois_tailles(self):
        src = self.make("articles/a.jpg", (1200, 630))
        v = oi.variants(src)
        self.assertIn(os.path.join(self.imgs, "articles/a-480.webp"), v)
        self.assertIn(os.path.join(self.imgs, "articles/a-1200.webp"), v)
        self.assertEqual(len(v), 3 + (3 if oi.AVIF else 0))

    def test_image_etroite_n_est_jamais_agrandie(self):
        v = oi.variants(self.make("articles/s.jpg", (600, 400)))
        widths = sorted(int(x.rsplit("-", 1)[1].split(".")[0]) for x in v if x.endswith(".webp"))
        self.assertEqual(widths, [480])

    def test_optimize_ecrit_les_variantes_et_garde_l_original(self):
        src = self.make("articles/a.jpg", (1200, 630))
        before = os.path.getsize(src)
        _, written, removed, err = oi.optimize(src)
        self.assertIsNone(err)
        self.assertEqual(removed, [])
        self.assertEqual(os.path.getsize(src), before)
        for f in written:
            with Image.open(f) as im:
                self.assertLessEqual(im.size[0], 1200)

    def test_rien_n_est_recalcule_si_l_original_n_a_pas_change(self):
        src = self.make("articles/a.jpg", (1200, 630))
        oi.optimize(src)
        _, written, _, _ = oi.optimize(src)
        self.assertEqual(written, [])

    def test_original_modifie_les_variantes_sont_regenerees(self):
        src = self.make("articles/a.jpg", (1200, 630))
        oi.optimize(src)
        os.utime(src, (2_000_000_000, 2_000_000_000))
        _, written, _, _ = oi.optimize(src)
        self.assertTrue(written)

    def test_variante_orpheline_est_supprimee(self):
        src = self.make("articles/a.jpg", (1200, 630))
        orphan = os.path.join(self.imgs, "articles/a-999.webp")
        open(orphan, "wb").close()
        _, _, removed, _ = oi.optimize(src)
        self.assertIn(orphan, removed)

    def test_fichier_qui_n_est_pas_une_image_est_signale_sans_tout_arreter(self):
        good = self.make("articles/good.jpg", (1200, 630))
        bad = self.make("articles/bad.jpg", (10, 10))
        with open(bad, "wb") as f:
            f.write(b'{"error":"Too Many Requests"}')
        self.assertIsNone(oi.optimize(good)[3])
        self.assertIn("identify", oi.optimize(bad)[3])

    def test_manifeste_ne_liste_que_les_fichiers_present(self):
        self.make("articles/a.jpg", (1200, 630))
        self.assertEqual(oi.main([]), 0)
        m = self.manifest()
        self.assertEqual(list(m), ["/images/articles/a.jpg"])
        self.assertEqual(m["/images/articles/a.jpg"]["webp"], [480, 800, 1200])
        for w in m["/images/articles/a.jpg"]["webp"]:
            self.assertTrue(os.path.exists(os.path.join(self.imgs, f"articles/a-{w}.webp")))

    def test_passage_partiel_fusionne_avec_le_manifeste_existant(self):
        self.make("articles/a.jpg", (1200, 630))
        oi.main([])
        self.make("articles/b.jpg", (600, 400))
        oi.main([os.path.join(self.imgs, "articles/b.jpg")])
        self.assertEqual(sorted(self.manifest()), ["/images/articles/a.jpg", "/images/articles/b.jpg"])

    def test_check_signale_les_manquantes_et_les_illisibles(self):
        self.make("articles/a.jpg", (1200, 630))
        bad = self.make("articles/bad.jpg", (10, 10))
        with open(bad, "wb") as f:
            f.write(b"nope")
        out = io.StringIO()
        with mock.patch("sys.stdout", out):
            code = oi.main(["--check"])
        self.assertEqual(code, 1)
        self.assertIn("ILLISIBLE " + bad, out.getvalue())
        self.assertIn(os.path.join(self.imgs, "articles/a.jpg"), out.getvalue())

    def test_check_passe_quand_tout_est_genere(self):
        self.make("articles/a.jpg", (1200, 630))
        oi.main([])
        with mock.patch("sys.stdout", io.StringIO()):
            self.assertEqual(oi.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
