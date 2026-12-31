#!/bin/bash
# Reconstruit l'image DailyTrend à partir du dépôt et remplace le conteneur.
# Échec de build ou de contrôle => l'ancien conteneur reste en service.
set -u
REPO=/home/FullDev/PROJETS/dailytrend
PORT=3013
log() { echo "[$(date '+%F %T')] $*"; }
cd "$REPO" || { log "dépôt inaccessible"; exit 1; }
TAG="dailytrend:$(date +%Y%m%d-%H%M%S)"
# Variantes d'images manquantes (nouvelles images du jour). Échec = avertissement, pas bloquant.
python3 scripts/optimize-images.py >/tmp/dt-images.log 2>&1 || { log "⚠️ variantes d'images: voir /tmp/dt-images.log"; tail -3 /tmp/dt-images.log; }
docker build -q -t "$TAG" "$REPO" > /tmp/dt-docker-build.log 2>&1 || { log "build échoué"; tail -5 /tmp/dt-docker-build.log; exit 1; }
docker run -d --name dailytrend-web-new --restart unless-stopped -p 127.0.0.1:3014:3000 "$TAG" >/dev/null || { log "démarrage échoué"; exit 1; }
sleep 4
if ! curl -sf -m 15 -o /dev/null http://127.0.0.1:3014/ || ! curl -sf -m 15 -o /dev/null http://127.0.0.1:3014/api/articles; then
  log "contrôle échoué : ancien conteneur conservé"; docker rm -f dailytrend-web-new >/dev/null; exit 1
fi
docker rm -f dailytrend-web >/dev/null 2>&1
docker rm -f dailytrend-web-old >/dev/null 2>&1
docker tag dailytrend:latest dailytrend:previous 2>/dev/null
docker stop dailytrend-web-new >/dev/null && docker rm dailytrend-web-new >/dev/null
docker run -d --name dailytrend-web --restart unless-stopped -p 127.0.0.1:$PORT:3000 "$TAG" >/dev/null || { log "bascule échouée"; exit 1; }
docker tag "$TAG" dailytrend:latest; sleep 3
n=$(curl -s -m 15 http://127.0.0.1:$PORT/api/articles | python3 -c "import json,sys; print(len(json.load(sys.stdin)))" 2>/dev/null)
log "en service : $n articles ($TAG)"
docker image prune -af --filter "label!=keep" >/dev/null 2>&1
