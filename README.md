# NovaCart

Projet de conteneurisation de la plateforme e-commerce NovaCart avec Docker. L'objectif est de pouvoir la relancer à l'identique, en une commande, sur n'importe quelle machine.

Quatre services : un proxy Nginx, une application Flask, une base PostgreSQL et un cache Redis.

```
Navigateur → proxy (Nginx) → app (Flask) → db (PostgreSQL)
                                         → cache (Redis)

Réseau public : proxy, app
Réseau privé  : app, db, cache
```

## Prérequis

Docker 24+, Docker Compose v2+, Git, et Git Bash (ou un terminal Linux) pour `test.sh`.

## Utilisation

```bash
git clone https://github.com/yarn78/NovaCart.git
cd NovaCart
cp .env.example .env     # remplir DB_NAME, DB_USER, DB_PASSWORD
docker compose up -d --build
docker compose ps
```

Le site est sur http://localhost/visits.

Production (créer d'abord le secret, avec le même mot de passe que dans `.env`) :

```bash
mkdir -p secrets
echo "mon_mot_de_passe" > secrets/db_password.txt
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build
```

Test et arrêt :

```bash
./test.sh
docker compose down       # garde les données
docker compose down -v    # supprime les données
```

![Résultat du test](docs/resultat-test.png)

## Choix techniques

- **Images** : versions précises et légères (`slim`, `alpine`). Build en deux étapes et utilisateur non root pour l'application.
- **Réseaux** : seul le proxy est exposé. La base et le cache restent sur le réseau privé.
- **Persistance** : volume `db_data` pour la base. Le cache n'est pas persistant.
- **Secrets** : `.env` et `secrets/` sont ignorés par Git. En production, la base lit son mot de passe dans un secret Docker.
- **Production** : redémarrage automatique et limites de ressources.
- **Supervision** : healthchecks et `docker compose logs -f`, suffisant pour quatre services.

## Difficultés

- `ports must be a array` : liste YAML mal écrite, syntaxe corrigée.
- `requirements.txt: not found` : fichier mal placé, déplacé dans `app/src/`.

## Sources

- [Documentation Docker](https://docs.docker.com)
- [Documentation Nginx](https://nginx.org/en/docs/)
- nos notes du cours
