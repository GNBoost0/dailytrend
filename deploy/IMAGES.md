# Images responsives de DailyTrend

## Ce qui est servi
Chaque image de `public/images/` a, à côté de l'original (jamais modifié) :
- `<nom>-480.webp`, `-800.webp`, `-1200.webp`
- `<nom>-480.avif`, `-800.avif`, `-1200.avif`

Une variante n'existe que si l'original est assez large (une image de 600 px n'a que 480).
`public/images/manifest.json` liste, pour chaque original, les tailles présentes.
Le composant `src/components/Picture.tsx` lit ce manifeste : il ne promet au navigateur
que des fichiers qui existent, et retombe sur l'original sinon.

## Quand elles sont générées
- À la génération d'un article (`dailytrend-generator.py` appelle le script pour la nouvelle image).
- À chaque reconstruction du site (`deploy/rebuild.sh`), pour rattraper toute image manquante.
- À la main : `python3 scripts/optimize-images.py` (tout, ~70 s pour 1000 images) ou
  `python3 scripts/optimize-images.py public/images/x.jpg`.

## Vérifier
```bash
cd ~/PROJETS/dailytrend
python3 scripts/optimize-images.py --check          # code 1 s'il manque une variante
python3 -m unittest discover -s tests -p "test_*.py"
node --test tests/test_picture.test.mjs
```

## Ajouter une image dans le site
Toujours par `<Picture src=... alt=... sizes=... />`, jamais par `<img>` (sauf logos).
`sizes` est obligatoire : sans lui le navigateur prend la plus grande variante.

## Limites connues
- Une image est illisible depuis mai 2026 (`cyber/fuite-donnees-ants-12-millions.jpg` :
  le fichier contient un message d'erreur JSON au lieu d'une image). Elle est servie telle quelle.
- Le dossier images pèse 235 Mo au lieu de 105 Mo (variantes comprises).
