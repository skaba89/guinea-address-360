# Limite RLS
Table expérimentale séparée. Le contexte commune doit être fixé localement dans une transaction par le serveur après authentification. Ne jamais donner accès SQL aux clients. Le rôle applicatif doit être non propriétaire, non superutilisateur et NOBYPASSRLS. Aucun isolement global revendiqué avant intégration.
