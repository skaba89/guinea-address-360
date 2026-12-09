# REC local — démonstration uniquement
Lancer `docker compose -f compose.rec.yml up --build -d`.
Vérifier `docker compose -f compose.rec.yml ps` et http://127.0.0.1:8086/healthz.
Arrêter avec `docker compose -f compose.rec.yml down`.
Le port est lié à localhost : aucun accès public ni données réelles. Ce lot ne déploie rien sur un VPS. L'intégration des fichiers statiques et de PostGIS reste nécessaire.
