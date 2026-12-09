# Contrat SIG V04

- Projection d'échange EPSG:4326, ordre longitude/latitude.
- Couches: limites, axes de voies, emprises de bâtiments, entrées.
- GeoJSON FeatureCollection, identifiants UUID stables; propriétés publiques limitées à la catégorie et au statut de validation.
- Données synthétiques clairement signalées; aucune identité d'habitant.
- MapLibre côté client; fournisseur de tuiles autorisé, attribution obligatoire. Pas de téléchargement massif des tuiles publiques OSM.
- Mode terrain: paquet de carte autorisé et versionné, stockage local, synchronisation explicite.
- Critères de recette: affichage des quatre couches, sélection, zoom, absence de données privées, attribution et contrôle des géométries.
